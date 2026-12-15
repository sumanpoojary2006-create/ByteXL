"""Add lessons from local files to a course that is already on ByteXL: open it, name a unit, drop the readings, upload.

Pictures can go to ByteXL's storage and code blocks can become OneCompiler editors; each is a choice made per upload.
"""
import asyncio
import io
import json
import posixpath
import re
import threading
import zipfile
from pathlib import PurePosixPath
from queue import Queue
from urllib.parse import unquote

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from fastapi.responses import StreamingResponse

import course_package
import review_auth
import studio

router = APIRouter(prefix="/studio/api/add")
_api = {"m": None}
_busy = set()
_lock = threading.Lock()

IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
CODE = re.compile(r"(?m)^\x60{3}(python|java|javascript|cpp|c|sql)\s*\n([\s\S]*?)^\x60{3}[ \t]*$")
PICTURES = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg")


def configure(module):
    _api["m"] = module


def platform():
    if _api["m"] is None:
        raise HTTPException(500, "The platform connection is not set up on this server.")
    return _api["m"]


def lead_of(user):
    try:
        return next((p for p in review_auth.team() if p["email"] == user["email"]), {})
    except Exception:
        return {}


def is_mine(m, user, content):
    allowed = {x for x in (str(lead_of(user).get("bytexlId") or ""), m.package_uploader()["_id"]) if x}
    return course_package.creator_of(content) in allowed


def check_owner(m, user, content):
    """Managers review; they never write to ByteXL. Any content lead may add to a course on the platform."""
    if user["role"] == "reviewer":
        raise HTTPException(403, "Only a content lead can add lessons to a course.")


def tree(content):
    return [dict(id=s.get("_id"), title=s.get("title") or "", lessons=[dict(id=p.get("_id"), title=p.get("title") or "") for p in s.get("contentPages") or []])
            for s in content.get("contentSections") or []]


@router.get("/course/{reading_id}")
def open_course(reading_id: str, user=Depends(studio.who)):
    """The course as the platform shows it: units in order, each with its lessons."""
    m = platform()
    content = m.fetch_content(reading_id)
    try:
        check_owner(m, user, content)
        can, why = True, ""
    except HTTPException as exc:
        can, why = False, exc.detail
    made = content.get("createdBy") or {}
    return dict(id=reading_id, title=content.get("title") or "", sections=tree(content), canAdd=can, why=why,
                mine=is_mine(m, user, content), madeBy=made.get("name") if isinstance(made, dict) else "")


async def collect(files, paths):
    """Everything dropped, by relative path. A ZIP is opened and its files join the rest."""
    out = {}
    for upload, path in zip(files, paths):
        data = await upload.read()
        name = PurePosixPath(path or upload.filename or "").as_posix().lstrip("/")
        if name.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(io.BytesIO(data)) as archive:
                    for member in archive.namelist():
                        if not member.endswith("/"):
                            out[_clean(member)] = archive.read(member)
            except zipfile.BadZipFile:
                raise HTTPException(400, f"{name} is not a valid ZIP file.")
        else:
            out[_clean(name)] = data
    return {k: v for k, v in out.items() if k and not any(part.startswith(("__MACOSX", ".")) for part in k.split("/"))}


def _clean(path):
    return posixpath.normpath(str(path).replace("\\", "/")).lstrip("/")


def lesson_title(m, path, text):
    heading = re.search(r"(?m)^#\s+(.+?)\s*#*\s*$", text)
    return (heading.group(1).strip() if heading else "") or m.fallback_topic_title(path)


def analyse(m, entries, order, titles, editors):
    """What is in the dropped files: the lessons in order, and per lesson its pictures and code blocks."""
    paths = [p for p in entries if p.lower().endswith((".md", ".markdown")) and PurePosixPath(p).name.lower() != "readme.md"]
    paths.sort(key=m.natural_sort_key)
    if order:
        rank = {p: i for i, p in enumerate(order)}
        paths = [p for p in order if p in paths] + [p for p in paths if p not in rank]
    lessons = []
    for path in paths:
        text = entries[path].decode("utf-8", errors="replace")
        found, missing, remote = [], [], 0
        for target in IMAGE.findall(text):
            local, _ = m.split_markdown_target(target)
            if m.has_url_scheme(local):
                remote += 1
                continue
            resolved = m.normalize_zip_path(m.resolve_markdown_image_path(path, local))
            name = PurePosixPath(unquote(local)).name
            hit = resolved if resolved in entries else next((e for e in entries if PurePosixPath(e).name == name and e.lower().endswith(PICTURES)), None)
            (found if hit else missing).append(hit or unquote(local))
        blocks = runnable = 0
        for lang, code in CODE.findall(text):
            blocks += 1
            try:
                gone = getattr(m, "missing_sandbox_packages", lambda *a: [])(lang, code, []) or getattr(m, "undefined_top_level_names", lambda *a: [])(lang, code)
            except Exception:
                gone = []
            runnable += 0 if gone or lang in course_package.NO_EDITOR else 1
        lessons.append(dict(path=path, title=(titles.get(path) or "").strip() or lesson_title(m, path, text), words=len(text.split()),
                            images=dict(local=len(found), missing=sorted(set(missing)), remote=remote, files=sorted(set(found))),
                            code=dict(blocks=blocks, runnable=runnable, plain=blocks - runnable)))
    return lessons


def plan(m, content, lessons, unit):
    """Where the lessons will land, and anything that stops the upload."""
    problems = []
    sections = content.get("contentSections") or []
    keys = [course_package.title_key(x["title"]) for x in lessons]
    for key in {k for k in keys if keys.count(k) > 1}:
        problems.append("Two of the dropped lessons are both called " + next(x["title"] for x in lessons if course_package.title_key(x["title"]) == key) + ". Rename one.")
    if not lessons:
        problems.append("Drop at least one markdown file.")
    target = None
    if unit.get("sectionId"):
        target = next((s for s in sections if s.get("_id") == unit["sectionId"]), None)
        if not target:
            problems.append("The chosen unit is no longer in this course. Reopen the course.")
    else:
        name = (unit.get("title") or "").strip()
        if not name:
            problems.append("Give the new unit a name.")
        elif any(course_package.title_key(s.get("title")) == course_package.title_key(name) for s in sections):
            problems.append(f"This course already has a unit called {name}. Choose it from the list to add lessons to it.")
    have = {course_package.title_key(p.get("title")): p for p in (target or {}).get("contentPages") or []}
    rows = []
    for x in lessons:
        rows.append(dict(x, replaces=bool(target) and course_package.title_key(x["title"]) in have))
        if x["images"]["missing"]:
            problems.append(f"{x['title']} points to a picture that was not dropped: {x['images']['missing'][0]}")
    return rows, target, problems


async def read_form(files, paths, order, titles, skip):
    entries = await collect(files, json.loads(paths or "[]") or [u.filename for u in files])
    try:
        for gone in json.loads(skip or "[]"):
            entries.pop(gone, None)
        return entries, json.loads(order or "[]"), json.loads(titles or "{}")
    except ValueError:
        raise HTTPException(400, "The lesson list could not be read.")


@router.post("/preview")
async def preview(readingId: str = Form(...), unit: str = Form("{}"), order: str = Form("[]"), titles: str = Form("{}"), paths: str = Form("[]"), skip: str = Form("[]"),
                  images: bool = Form(True), editors: bool = Form(True), files: list[UploadFile] = File(default=[]), user=Depends(studio.who)):
    m = platform()
    content = m.fetch_content(readingId)
    check_owner(m, user, content)
    entries, order, titles = await read_form(files, paths, order, titles, skip)
    rows, target, problems = plan(m, content, analyse(m, entries, order, titles, editors), json.loads(unit or "{}"))
    return dict(lessons=rows, problems=problems, canUpload=not problems, unit=(target or {}).get("title") or "",
                totals=dict(lessons=len(rows), images=sum(r["images"]["local"] for r in rows), code=sum(r["code"]["runnable"] for r in rows),
                            plain=sum(r["code"]["plain"] for r in rows), replaces=sum(r["replaces"] for r in rows)))


def position(sections, after):
    """Index for a new unit: right after the chosen unit, or at the end."""
    if after:
        for i, s in enumerate(sections):
            if s.get("_id") == after:
                return i + 1
    return len(sections)


async def run(m, reading_id, entries, lessons, unit, images, editors):
    """The upload itself. Pictures first (so the markdown holds storage links), then editors, then the pages, then the course's unit list."""
    content = m.fetch_content(reading_id)
    rows, target, problems = plan(m, content, lessons, unit)
    course_package.require(not problems, problems[0] if problems else "")
    by_path = {r["path"]: dict(path=r["path"], markdown=entries[r["path"]].decode("utf-8", errors="replace"), title=r["title"]) for r in rows}
    stats = dict(images=0, editors=0, plain=0)
    if images:
        wanted = {f for r in rows for f in r["images"]["files"]}
        if wanted:
            course_package.activity("Uploading pictures")
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                for p, f in by_path.items():
                    z.writestr(p, f["markdown"])
                for p in wanted:
                    z.writestr(p, entries[p])
            buf.seek(0)
            converted = await m.convert(UploadFile(buf, filename="lessons.zip"))
            course_package.require("failed=0,missing=0" in converted.headers["X-Stats"], "Some lesson pictures could not be uploaded or found. Nothing was added.")
            body = b"".join([chunk async for chunk in converted.body_iterator])
            with zipfile.ZipFile(io.BytesIO(body)) as z:
                for p, f in by_path.items():
                    f["markdown"] = z.read(p).decode()
            stats["images"] = len(wanted)
    if editors:
        stats["editors"], stats["plain"] = await course_package.editorize(m, list(by_path.values()))
    existing = {course_package.title_key(p.get("title")): p for p in (target or {}).get("contentPages") or []}
    jobs = [(r, by_path[r["path"]], existing.get(course_package.title_key(r["title"]))) for r in rows]
    course_package.tally("readings", len(jobs))

    def save(job):
        row, file, page = job
        course_package.activity("Saving lesson · " + row["title"])
        course_package.tick("readings", row["title"], "start")
        if page:
            saved = m.save_content_page(dict(m.fetch_content_page(page["_id"]), title=row["title"], markdown=file["markdown"]))
        else:
            saved = m.save_content_page({"title": row["title"], "markdown": file["markdown"], "publishStatus": "published"})
        course_package.tick("readings", row["title"], "done")
        course_package.activity("Lesson saved · " + row["title"], advance=1)
        return saved

    saved = course_package.pmap(save, jobs)
    course_package.activity("Placing the lessons in the course")
    fresh = m.fetch_content(reading_id)           # the course may have changed while the pictures were uploading
    refs = [m.content_page_ref(page, job[0]["title"]) for page, job in zip(saved, jobs)]
    sections = fresh.setdefault("contentSections", [])
    if target:
        section = next((s for s in sections if s.get("_id") == target["_id"]), None)
        course_package.require(section, "The chosen unit was removed from the course while the lessons were saving.")
        known = {p.get("_id") for p in section.get("contentPages") or []}
        section.setdefault("contentPages", []).extend(ref for ref in refs if ref["_id"] not in known)
    else:
        sections.insert(position(sections, unit.get("after")), {"_id": m.get_bytexl_id(), "title": unit["title"].strip(), "contentPages": refs})
    m.save_content(fresh)
    # Read it back: ByteXL must now hold the lessons in the unit that was asked for, or the upload is reported as failed.
    back = m.fetch_content(reading_id)
    wanted = {r["_id"] for r in refs}
    landed = [s for s in back.get("contentSections") or [] if wanted & {p.get("_id") for p in s.get("contentPages") or []}]
    expected = (target or {}).get("title") or unit["title"].strip()
    course_package.require(len(landed) == 1 and course_package.title_key(landed[0].get("title")) == course_package.title_key(expected) and wanted <= {p.get("_id") for p in landed[0].get("contentPages") or []},
                           f"ByteXL did not keep the lessons in the unit {expected!r}. Open the course on the platform to see where they went.")
    return dict(stats, lessons=len(jobs), replaced=sum(1 for j in jobs if j[2]), unit=(target or {}).get("title") or unit["title"].strip(), course=fresh.get("title"))


@router.post("/upload")
async def upload(readingId: str = Form(...), unit: str = Form("{}"), order: str = Form("[]"), titles: str = Form("{}"), paths: str = Form("[]"), skip: str = Form("[]"),
                 images: bool = Form(True), editors: bool = Form(True), files: list[UploadFile] = File(default=[]), user=Depends(studio.who)):
    m = platform()
    content = m.fetch_content(readingId)
    check_owner(m, user, content)
    entries, order, titles = await read_form(files, paths, order, titles, skip)
    unit = json.loads(unit or "{}")
    lessons = analyse(m, entries, order, titles, editors)
    _, _, problems = plan(m, content, lessons, unit)
    if problems:
        raise HTTPException(400, problems[0])
    with _lock:
        if readingId in _busy:
            raise HTTPException(409, "Lessons are already being added to this course. Wait for that to finish.")
        _busy.add(readingId)
    events = Queue()
    author = str(lead_of(user).get("bytexlId") or "")

    def work():
        state = dict(done=0, total=len(lessons) * 2, current="Checking the lessons")
        counter = threading.Lock()

        def progress(message, advance=0, planned=None):
            with counter:
                state["current"] = message
                state["done"] += advance
                events.put(dict(kind="activity", message=message, done=state["done"], total=state["total"]))

        tokens = (course_package.reporter.set(progress), course_package.tick_reporter.set(lambda event: events.put(event)))
        try:
            if author and hasattr(m, "author_override"):
                m.author_override.set(author)
            progress(state["current"])
            result = asyncio.run(run(m, readingId, entries, lessons, unit, images, editors))
            events.put(dict(kind="success", **result))
        except Exception as exc:
            events.put(dict(kind="error", message=state["current"], reason=str(getattr(exc, "detail", exc))))
        finally:
            course_package.reporter.reset(tokens[0])
            course_package.tick_reporter.reset(tokens[1])
            with _lock:
                _busy.discard(readingId)
            course_package.release_memory()
            events.put(None)

    threading.Thread(target=work, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson", headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})
