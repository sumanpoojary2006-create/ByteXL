"""Review a package (course ZIP or question workbook) before anything is published to ByteXL.

A content lead sends a package. The manager reads it here, comments on individual lessons or questions, and
either requests changes or approves a specific version. Only then can the lead publish exactly that version.
Packages and records are kept in review_store (a private GitHub repository, or a local folder when testing).
"""
import asyncio
import hashlib
import io
import json
import posixpath
import re
import threading
import time
import urllib.parse
import uuid
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import PurePosixPath

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from pydantic import BaseModel, Field

from typing import Optional

import review_auth
import review_notify
import review_store
import studio

router = APIRouter(prefix="/studio/api/packages")
MAX_BYTES = 50_000_000
DRAFT, OPEN, CHANGES, APPROVED, PUBLISHED = "Open", "Under Review", "Changes Requested", "Approved", "Published"
WAITING = {DRAFT: "lead", OPEN: "manager", CHANGES: "lead", APPROVED: "lead", PUBLISHED: ""}
_records = {"data": None}
_api = {"m": None}
_pushing = set()
_lock = threading.RLock()
_items_cache = {}


def configure(module):
    """server.py hands over itself so a push can use its ByteXL helpers without a circular import."""
    _api["m"] = module
    _series_cache["at"] = 0


def now():
    return datetime.now(timezone.utc).isoformat()


def records():
    with _lock:
        if _records["data"] is None:
            found = {}
            for path in review_store.store().list("meta/"):
                raw = review_store.store().get(path)
                if raw:
                    r = json.loads(raw)
                    found[r["id"]] = r
            _records["data"] = found
        return _records["data"]


def save(r, message):
    review_store.store().put(f"meta/{r['id']}.json", json.dumps(r, indent=1).encode(), message)
    records()[r["id"]] = r


def is_manager(user):
    return user["role"] == "reviewer"


def get(review_id, user):
    r = records().get(review_id)
    if not r or (not is_manager(user) and r["ownerEmail"] != user["email"]) or (is_manager(user) and r["status"] == DRAFT):
        raise HTTPException(404, "Package not found.")
    return r


STATUS_ACTIONS = {"Created", "Sent for review", "Requested changes", "Approved", "Published to ByteXL"}


def row(r):
    open_count = len([c for c in r["comments"] if not c.get("parent") and not c["done"] and c["version"] == r["version"]])
    return dict(id=r["id"], title=r["title"], kind=r["kind"], status=r["status"], version=r["version"], owner=r["ownerName"],
                ownerEmail=r["ownerEmail"], updated=r["updated"], summary=r["versions"][-1]["summary"], openComments=open_count,
                approvedVersion=r.get("approvedVersion"), due=r.get("due", ""), waitingOn=WAITING[r["status"]],
                since=next((h["at"] for h in reversed(r["history"]) if h["action"] in STATUS_ACTIONS), r["updated"]))


# ----------------------------------------------------------------------------- reading a package

def detect(raw):
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            names = z.namelist()
    except zipfile.BadZipFile:
        raise HTTPException(400, "That file cannot be opened. Send the Template ZIP.")
    if "course.xlsx" in names:
        return "course"
    raise HTTPException(400, "Use the Template ZIP: course.xlsx at the top of the ZIP, next to the reading folder. Download it from the Course sync page or the Reviews page.")


def md_assets(markdown, base):
    """Relative image links become asset:<path> so the page can fetch them from the package."""
    def swap(m):
        ref = (m.group(2) or "").strip()
        if not ref or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
            return m.group(0)
        path = posixpath.normpath(str(PurePosixPath(base) / ref.split("#")[0].split("?")[0]))
        return m.group(1) + "asset:" + urllib.parse.quote(path) + m.group(3)   # spaces in folder names must not end the link
    return re.sub(r"(!\[[^\]]*\]\()([^)\s]+)(\))", swap, markdown)


def build_items(kind, raw):
    """(summary, items) for a package. Items are what the manager reads and comments on."""
    items = []
    if kind == "course":
        import course_package
        manifest, files, tax, questions, tests, _raw = course_package.load(raw)
        by_path = {f["path"]: f for f in files}
        for s in manifest.get("sections", []):
            group = s.get("chapter") or "Readings"
            for lesson in s["lessons"]:
                f = by_path.get(lesson["path"])
                items.append(dict(key="reading:" + lesson["path"], path=lesson["path"], digest=f["hash"] if f else "", group=group or "Readings", unit=s.get("unit") or "", title=lesson["title"], type="reading",
                                  markdown=md_assets(f["markdown"], str(PurePosixPath(lesson["path"]).parent)) if f else "", missing=f is None))
        for q in questions:
            m = re.search(r"(\d+)\.(\d+)\.\d+$", q["title"])
            items.append(question_item(q, f"Questions: Unit {m.group(1)}, Set {m.group(2)}" if m else "Questions"))
        for t in tests:
            items.append(dict(key="test:" + t["title"], group="Tests", title=t["title"], type="test", questions=t["questions"], minutes=t.get("minutes"), destination="Course" if t.get("set") == 1 else "Assessment"))
        for subject, topic in dict.fromkeys((r["subject"], r["topic"]) for r in tax):
            rows = []
            for sub in dict.fromkeys(r["subtopic"] for r in tax if r["subject"] == subject and r["topic"] == topic):
                mine = [q for q in questions if subject in q["subjects"] and topic in q["topics"] and sub in q["subTopics"]]
                rows.append(dict(subtopic=sub, count=len(mine), **{d: len([q for q in mine if q["difficulty"] == d]) for d in ("easy", "medium", "hard")}))
            items.append(dict(key=f"taxonomy:{subject}/{topic}", group=subject, title=topic, type="taxonomy", path=f"{subject} › {topic}", rows=rows))
        summary = dict(taxonomy=len(tax), readings=len(files), questions=len(questions), tests=len(tests), title=manifest.get("title", ""))
    else:
        questions, report = _loose_questions(raw)
        for q in questions:
            items.append(question_item(q, "MCQs" if q["type"] == "multipleChoice" else "Coding"))
        summary = dict(questions=len(questions), mcq=len([q for q in questions if q["type"] == "multipleChoice"]),
                       coding=len([q for q in questions if q["type"] == "coding"]), problems=len([r for r in report if r["problems"]]))
    return summary, items


def _loose_questions(raw):
    """Parsed without the ByteXL taxonomy: reviewing needs no connection to ByteXL. The upload step checks the taxonomy."""
    import course_workbook, question_bank
    from openpyxl import load_workbook
    raw, _ = question_bank.unpack(raw)
    book = load_workbook(io.BytesIO(raw), read_only=True)
    out, report = [], []
    for name, kind, _label in question_bank.SHEETS:
        if name in book.sheetnames:
            for n, rowv in question_bank.sheet_rows(book, name):
                try:
                    out.append(course_workbook.question(rowv, kind))
                    report.append(dict(problems=[]))
                except (ValueError, TypeError) as exc:
                    report.append(dict(problems=[str(exc)]))
    return out, report


def question_item(q, group):
    base = dict(key="question:" + q["title"], group=group, title=q["title"], difficulty=q.get("difficulty"), score=q.get("score"),
                markdown=md_assets(q.get("description", ""), ""), explanation=q.get("explanation", ""),
                taxonomy=" › ".join([", ".join(q.get("subjects", [])), ", ".join(q.get("topics", [])), ", ".join(q.get("subTopics", []))]))
    if q["type"] == "multipleChoice":
        o = q["multipleChoiceOptions"]
        return dict(base, type="mcq", options=o["options"], answer=o["answer"][0])
    c = q["codeOptions"]
    return dict(base, type="coding", languages=c["supportedLanguages"],
                cases=[dict(input=t["input"], output=t["output"], visibility=t["visibility"]) for t in c["testCases"]],
                solutions={k: v for k, v in c["codeSolutions"].items() if v})


def items_for(r, version):
    key = (r["id"], version)
    if key not in _items_cache:
        raw = review_store.store().get(file_path(r, version))
        if raw is None:
            raise HTTPException(404, "That version's file is missing from the store.")
        try:
            _items_cache[key] = build_items(r["kind"], raw)
        except (ValueError, KeyError) as exc:
            raise HTTPException(400, f"The package could not be read: {exc}")
    return _items_cache[key]


def file_path(r, version):
    v = next((v for v in r["versions"] if v["number"] == version), None)
    if not v:
        raise HTTPException(404, "No such version.")
    return f"files/{r['id']}/v{version}/{v['filename']}"


def add_version(r, user, raw, filename):
    version = len(r["versions"]) + 1
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", filename or "package")[:80] or "package"
    kind = detect(raw)
    if r["kind"] and kind != r["kind"]:
        raise HTTPException(400, f"This review is for a {r['kind']} package; the new file looks like a {kind} package.")
    try:
        summary, _ = build_items(kind, raw)
    except (ValueError, KeyError, zipfile.BadZipFile) as exc:
        raise HTTPException(400, f"The package could not be read: {exc}")
    entry = dict(number=version, at=now(), filename=safe, size=len(raw), sha256=hashlib.sha256(raw).hexdigest(), summary=summary, by=user["name"])
    review_store.store().put(f"files/{r['id']}/v{version}/{safe}", raw, f"{r['title']}: version {version}")
    r["versions"].append(entry)
    r["version"] = version
    r["kind"] = kind
    r["updated"] = entry["at"]
    return entry


def clean_due(value):
    value = (value or "").strip()
    if value and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise HTTPException(400, "Use a date like 2026-12-31.")
    return value


def history(r, user, action, text=""):
    r["history"].append(dict(at=now(), by=user["name"], role=user["role"], action=action, text=text))


# ----------------------------------------------------------------------------- endpoints

@router.get("")
def listing(user=Depends(studio.who)):
    with _lock:
        rows = [row(r) for r in records().values() if (is_manager(user) and r["status"] != DRAFT) or r["ownerEmail"] == user["email"]]
    return sorted(rows, key=lambda x: x["updated"], reverse=True)


_QUIET = {"Created", "Due date", "New version", "Chose where it goes on ByteXL"}   # a draft's own housekeeping: nobody else needs to hear about it


@router.get("/notifications")
def notifications(user=Depends(studio.who)):
    """What happened to the packages this person can see, caused by someone else. The page polls this to light the bell."""
    me, manager = user["name"], is_manager(user)
    cutoff = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    out = []
    with _lock:
        for r in records().values():
            if manager and r["status"] == DRAFT or not manager and r["ownerEmail"] != user["email"]:
                continue
            titles = {}
            for h in r["history"]:
                # a lead hears from the manager; the manager hears from the lead and from any other manager
                heard = (h["by"] != me) if manager else (h["role"] == "reviewer")
                if heard and h["action"] not in _QUIET and h["at"] >= cutoff:
                    out.append(dict(id=f"{r['id']}|{h['at']}|{h['action']}", package=r["id"], title=r["title"], at=h["at"], by=h["by"],
                                    text=h["action"] + (" - " + h["text"][:120] if h.get("text") else "")))
            for c in r["comments"]:
                if c["by"] != me and (c["role"] == "author") == manager and c["at"] >= cutoff:
                    out.append(dict(id=f"{r['id']}|{c['at']}|comment", package=r["id"], title=r["title"], at=c["at"], by=c["by"],
                                    text=("Replied: " if c.get("parent") else "Commented: ") + c["text"][:120]))
    seen, unique = set(), []
    for x in sorted(out, key=lambda x: x["at"], reverse=True):
        key = (x["package"], x["by"], x["text"], x["at"][:16])   # the same words from the same person within a minute are one event
        if key not in seen:
            seen.add(key)
            unique.append(x)
    return unique[:40]


@router.post("", status_code=201)
async def submit(file: UploadFile = File(...), title: str = Form(""), due: str = Form(""), send: bool = Form(False), user=Depends(studio.who)):
    if is_manager(user):
        raise HTTPException(403, "Only content leads send packages for review.")
    raw = await file.read()
    if len(raw) > MAX_BYTES:
        raise HTTPException(400, f"This ZIP is {len(raw) // 1_000_000} MB and reviews accept up to 50 MB. Shrink the pictures and upload again.")
    with _lock:
        r = dict(id=uuid.uuid4().hex[:12], title="", kind="", status=OPEN if send else DRAFT, due=clean_due(due), version=0, versions=[], comments=[], history=[],
                 ownerEmail=user["email"], ownerName=user["name"], updated=now())
        entry = add_version(r, user, raw, file.filename)
        r["title"] = (title.strip() or entry["summary"].get("title") or re.sub(r"\.(zip|xlsx)$", "", file.filename or "Package", flags=re.I))[:140]
        history(r, user, "Created", f"Version 1 · {r['kind']}")
        if send:
            history(r, user, "Sent for review", "Version 1")
        save(r, f"New review: {r['title']}")
        if send:
            review_notify.notify("sent", r, user)
    return row(r)


@router.get("/{review_id}")
def detail(review_id: str, user=Depends(studio.who)):
    r = get(review_id, user)
    return dict(r, row=row(r))


_editor_locks = {}


def _blocks(markdown):
    """The runnable code blocks of a lesson, in order: (language, code, sha1 of both)."""
    import course_package
    return [(m.group(1), m.group(2), hashlib.sha1((m.group(1) + "\n" + m.group(2)).encode()).hexdigest()) for m in course_package.CODE_BLOCK.finditer(markdown)]


def _editor_list(r, markdown):
    """What the page needs to show a lesson's code runnable: one entry per block, with the web address once it exists."""
    known = r.get("editors", {})
    out = [dict(url=known.get(h) or "", code=code.strip()[:40], pending=h not in known) for _, code, h in _blocks(markdown)]
    return out if any(x["url"] or x["pending"] for x in out) else []


def _ensure_editors(r, markdown):
    """Make a OneCompiler editor for every code block of this lesson that has none yet, so reviewers can run the code.
    A block the sandbox cannot run is remembered as plain code."""
    import course_package
    m = _api["m"]
    maker = getattr(m, "create_onecompiler_workspace", None)
    if maker is None:
        return
    lock = _editor_locks.setdefault(r["id"], threading.Lock())
    with lock:
        todo = {}
        for lang, code, h in _blocks(markdown):
            if h not in r.get("editors", {}):
                todo[h] = (lang, code)
        if not todo:
            return

        def make(item):
            h, (lang, code) = item
            try:
                result = asyncio.run(maker({"language": lang, "code": code, "filename": course_package.EDITOR_FILES[lang], "title": r["title"][:100]}))
                return h, result["embedUrl"]
            except HTTPException as exc:
                return h, "" if exc.status_code == 400 else None      # unrunnable here: stay plain code; anything else: try again next time
            except Exception:
                return None, None

        for h, url in course_package.pmap(make, list(todo.items()), 6):
            if h is not None and url is not None:
                r.setdefault("editors", {})[h] = url
        with _lock:
            save(r, f"{r['title']}: runnable code editors")


@router.get("/{review_id}/items")
def items(review_id: str, version: int = 0, user=Depends(studio.who)):
    r = get(review_id, user)
    summary, found = items_for(r, version or r["version"])
    state = r.get("lessons", {})
    out = []
    for it in found:
        if it["type"] == "reading" and it.get("digest"):
            st = state.get(it["path"], {})
            it = dict(it, approved=st.get("approvedHash") == it["digest"], pushed=st.get("pushedHash") == it["digest"])
        if it["type"] == "reading":
            it = dict(it, editors=_editor_list(r, it.get("markdown", "")))
        out.append(it)
    return dict(summary=summary, items=out)


@router.post("/{review_id}/editors")
def editors(review_id: str, key: str, version: int = 0, user=Depends(studio.who)):
    """Turn the code blocks of the lesson being read into OneCompiler editors (once; later views reuse them)."""
    with _lock:
        r = get(review_id, user)
    summary, found = items_for(r, version or r["version"])
    it = next((x for x in found if x["key"] == key and x["type"] == "reading"), None)
    if not it:
        raise HTTPException(404, "Lesson not found.")
    _ensure_editors(r, it.get("markdown", ""))
    return dict(editors=_editor_list(r, it.get("markdown", "")))


@router.get("/{review_id}/asset")
def asset(review_id: str, path: str, version: int = 0, user=Depends(studio.who)):
    r = get(review_id, user)
    raw = review_store.store().get(file_path(r, version or r["version"]))
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            names = z.namelist()
            hit = path if path in names else next((n for n in names if n.lower().endswith("/" + path.lower())), None)
            data = z.read(hit)
    except (KeyError, zipfile.BadZipFile):
        raise HTTPException(404, "Image not found.")
    kind = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "gif": "image/gif", "webp": "image/webp", "svg": "image/svg+xml"}.get(path.rsplit(".", 1)[-1].lower())
    if not kind:
        raise HTTPException(415, "Only picture files are served.")
    return Response(data, media_type=kind, headers={"Cache-Control": "private, max-age=300", "Content-Security-Policy": "default-src 'none'"})


@router.get("/{review_id}/file")
def download(review_id: str, version: int = 0, publish: bool = False, user=Depends(studio.who)):
    r = get(review_id, user)
    number = version or r["version"]
    if publish:
        if r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who sent this can publish it.")
        if r["status"] not in (APPROVED, PUBLISHED) or number != r.get("approvedVersion"):
            raise HTTPException(409, "Only the version the manager approved can be published.")
    raw = review_store.store().get(file_path(r, number))
    if raw is None:
        raise HTTPException(404, "File missing from the store.")
    v = next(v for v in r["versions"] if v["number"] == number)
    if hashlib.sha256(raw).hexdigest() != v["sha256"]:
        raise HTTPException(409, "The stored file does not match what was sent. Send it again.")
    return Response(raw, media_type="application/octet-stream", headers={"Content-Disposition": f'attachment; filename="{v["filename"]}"'})


@router.post("/{review_id}/versions")
async def new_version(review_id: str, file: UploadFile = File(...), note: str = Form(""), user=Depends(studio.who)):
    raw = await file.read()
    if len(raw) > MAX_BYTES:
        raise HTTPException(400, f"This ZIP is {len(raw) // 1_000_000} MB and reviews accept up to 50 MB. Shrink the pictures and upload again.")
    with _lock:
        r = get(review_id, user)
        if not is_manager(user) and r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who sent this, or the manager, can send a new version.")
        if r["status"] == PUBLISHED:
            raise HTTPException(409, "This package is already published.")
        if is_manager(user):
            return manager_version(r, user, raw, file.filename, note)
        return lead_version(r, user, raw, file.filename, note)


def lead_version(r, user, raw, filename, note):
    """The lead's new version: a draft stays a draft; anything already sent goes back under review."""
    add_version(r, user, raw, filename)
    was_draft = r["status"] == DRAFT
    r["status"] = DRAFT if was_draft else OPEN
    r.pop("approvedVersion", None)
    r.pop("approvedSha256", None)
    history(r, user, "New version" if was_draft else "Sent for review", f"Version {r['version']}" + (": " + note.strip() if note.strip() else ""))
    save(r, f"{r['title']}: version {r['version']} sent for review")
    if not was_draft:
        review_notify.notify("sent", r, user)
    return row(r)


def manager_version(r, user, raw, filename, note):
    """The manager's own edit of the package. It goes back under review, so it must be accepted like any other version."""
    add_version(r, user, raw, filename)
    r["status"] = OPEN
    r.pop("approvedVersion", None)
    r.pop("approvedSha256", None)
    history(r, user, "Manager uploaded a new version", f"Version {r['version']}" + (": " + note.strip() if note.strip() else ""))
    save(r, f"{r['title']}: manager version {r['version']}")
    review_notify.notify("edited", r, user)
    return row(r)


def _entry(names, path):
    return path if path in names else next((n for n in names if n.lower().endswith("/" + path.lower()) or n.lower() == path.lower()), None)


@router.get("/{review_id}/reading")
def reading_source(review_id: str, key: str, user=Depends(studio.who)):
    """The lesson exactly as written in the ZIP, for the manager or the owning lead to edit."""
    r = get(review_id, user)
    raw = review_store.store().get(file_path(r, r["version"]))
    if raw is None or not key.startswith("reading:"):
        raise HTTPException(404, "Lesson not found.")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        hit = _entry(z.namelist(), key[8:])
        if not hit:
            raise HTTPException(404, "This lesson has no file in the ZIP.")
        return {"key": key, "path": hit, "markdown": z.read(hit).decode("utf-8", "replace")}


class Edit(BaseModel):
    key: str
    markdown: str = Field(max_length=2_000_000)
    note: str = Field(default="", max_length=400)


@router.post("/{review_id}/reading")
def edit_reading(review_id: str, payload: Edit, user=Depends(studio.who)):
    """The manager or the owning lead changes one lesson. The ZIP is rewritten with that file replaced and stored as the next version."""
    with _lock:
        r = get(review_id, user)
        if r["status"] == PUBLISHED:
            raise HTTPException(409, "This package is already published.")
        if not payload.key.startswith("reading:"):
            raise HTTPException(400, "Only reading lessons can be edited here.")
        raw = review_store.store().get(file_path(r, r["version"]))
        if raw is None:
            raise HTTPException(404, "File missing from the store.")
        out, hit = io.BytesIO(), None
        with zipfile.ZipFile(io.BytesIO(raw)) as src, zipfile.ZipFile(out, "w") as dst:
            hit = _entry(src.namelist(), payload.key[8:])
            if not hit:
                raise HTTPException(404, "This lesson has no file in the ZIP.")
            for info in src.infolist():
                data = payload.markdown.encode("utf-8") if info.filename == hit else src.read(info)
                dst.writestr(info, data, compress_type=info.compress_type)
        name = r["versions"][-1]["filename"]
        note = f"Edited {hit.rsplit('/', 1)[-1]}" + (": " + payload.note.strip() if payload.note.strip() else "")
        return (manager_version if is_manager(user) else lead_version)(r, user, out.getvalue(), name, note)


@router.post("/{review_id}/send")
def send(review_id: str, user=Depends(studio.who)):
    """Open -> Under Review. The manager cannot see a package until the lead sends it."""
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who created this can send it.")
        if r["status"] not in (DRAFT, CHANGES):
            raise HTTPException(409, "This package is not waiting to be sent.")
        r["status"] = OPEN
        r["updated"] = now()
        history(r, user, "Sent for review", f"Version {r['version']}")
        save(r, f"{r['title']}: sent for review")
        review_notify.notify("sent", r, user)
    return row(r)


class Due(BaseModel):
    due: str = ""


@router.post("/{review_id}/due")
def set_due(review_id: str, payload: Due, user=Depends(studio.who)):
    with _lock:
        r = get(review_id, user)
        if r["status"] == PUBLISHED:
            raise HTTPException(409, "This package is already published.")
        r["due"] = clean_due(payload.due)
        history(r, user, "Due date", r["due"] or "cleared")
        save(r, f"{r['title']}: due date")
    return row(r)


class NewComment(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    item: str = Field(default="", max_length=400)
    version: int = 0
    parent: str = ""
    quote: str = Field(default="", max_length=600)


@router.delete("/{review_id}")
def delete_package(review_id: str, user=Depends(studio.who)):
    """The content lead who sent a package, or the manager, can remove it at any point, with its versions and comments.
    This removes the review only; whatever was pushed to ByteXL stays on the platform."""
    with _lock:
        r = get(review_id, user)
        if review_id in _pushing:
            raise HTTPException(409, "A push to the platform is running for this package. Delete it when the push has finished.")
        st = review_store.store()
        for path in st.list(f"files/{review_id}/"):
            st.delete(path)
        st.delete(f"meta/{review_id}.json")
        records().pop(review_id, None)
        for key in [k for k in _items_cache if k[0] == review_id]:
            _items_cache.pop(key, None)
    return {"deleted": review_id}


@router.post("/{review_id}/comments", status_code=201)
def comment(review_id: str, payload: NewComment, user=Depends(studio.who)):
    with _lock:
        r = get(review_id, user)
        if r["status"] == PUBLISHED:
            raise HTTPException(409, "This package is already published.")
        parent = next((c for c in r["comments"] if c["id"] == payload.parent), None) if payload.parent else None
        if payload.parent and not parent:
            raise HTTPException(404, "That comment no longer exists.")
        c = dict(id=uuid.uuid4().hex[:10], item=parent["item"] if parent else payload.item, version=parent["version"] if parent else (payload.version or r["version"]),
                 parent=payload.parent, by=user["name"], email=user["email"], role=user["role"], text=payload.text.strip(), quote=payload.quote.strip(),
                 at=now(), done=False)
        r["comments"].append(c)
        save(r, f"{r['title']}: comment")
    return c


class Done(BaseModel):
    done: bool = True


@router.post("/{review_id}/comments/{comment_id}/done")
def mark_done(review_id: str, comment_id: str, payload: Done, user=Depends(studio.who)):
    """The lead marks a requested change done; the manager resolves it. Either way the thread closes."""
    with _lock:
        r = get(review_id, user)
        c = next((c for c in r["comments"] if c["id"] == comment_id and not c.get("parent")), None)
        if not c:
            raise HTTPException(404, "Comment not found.")
        c["done"] = payload.done
        c["doneBy"] = user["name"] if payload.done else ""
        save(r, f"{r['title']}: comment {'closed' if payload.done else 'reopened'}")
    return c


@router.delete("/{review_id}/comments/{comment_id}")
def delete_comment(review_id: str, comment_id: str, user=Depends(studio.who)):
    """Whoever wrote a comment can take it back, with the replies under it."""
    with _lock:
        r = get(review_id, user)
        c = next((c for c in r["comments"] if c["id"] == comment_id), None)
        if not c:
            raise HTTPException(404, "Comment not found.")
        if c.get("email") != user["email"]:
            raise HTTPException(403, "You can only delete your own comments.")
        if r["status"] == PUBLISHED:
            raise HTTPException(409, "This package is already published.")
        r["comments"] = [x for x in r["comments"] if x["id"] != comment_id and x.get("parent") != comment_id]
        r["updated"] = now()
        save(r, f"{r['title']}: comment deleted")
    return row(r)


class Decision(BaseModel):
    action: str = Field(pattern="^(approve|request_changes)$")
    text: str = Field(default="", max_length=4000)


@router.post("/{review_id}/decision")
def decide(review_id: str, payload: Decision, user=Depends(studio.who)):
    if not is_manager(user):
        raise HTTPException(403, "Only the manager can approve or request changes.")
    with _lock:
        r = get(review_id, user)
        if r["status"] not in (OPEN,):
            raise HTTPException(409, "This package is not waiting for a decision.")
        open_comments = [c for c in r["comments"] if not c.get("parent") and not c["done"] and c["version"] == r["version"]]
        if payload.action == "approve":
            if open_comments:
                raise HTTPException(409, f"{len(open_comments)} comment(s) are still open. Resolve them first.")
            r["status"], r["approvedVersion"] = APPROVED, r["version"]
            r["approvedSha256"] = r["versions"][-1]["sha256"]
            history(r, user, "Approved", payload.text.strip() or f"Version {r['version']}")
        else:
            if not open_comments and not payload.text.strip():
                raise HTTPException(400, "Add a comment or a note saying what needs to change.")
            r["status"] = CHANGES
            history(r, user, "Requested changes", payload.text.strip())
        r["updated"] = now()
        save(r, f"{r['title']}: {r['status']}")
        review_notify.notify("approved" if r["status"] == APPROVED else "changes", r, user)
    return row(r)


@router.post("/{review_id}/published")
def published(review_id: str, user=Depends(studio.who)):
    with _lock:
        r = get(review_id, user)
        if r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who sent this can publish it.")
        if r["status"] != APPROVED:
            raise HTTPException(409, "Only an approved package can be published.")
        r["status"] = PUBLISHED
        r["updated"] = now()
        history(r, user, "Published to ByteXL", f"Version {r['approvedVersion']}")
        save(r, f"{r['title']}: published")
        review_notify.notify("published", r, user)
    return row(r)


PART_LABELS = {"reading": "Reading material", "mcq": "MCQs", "coding": "Coding questions", "tests": "Tests", "course": "Course builder page"}


def push_options(raw):
    """What this ZIP holds that can be pushed, with counts. Only parts the workbook actually has are offered."""
    import course_package
    manifest, files, _taxonomy, questions, tests, _ = course_package.load(raw)
    stages, counts = manifest["stages"], {}
    if "reading" in stages:
        counts["reading"] = len(files) + len(manifest.get("pendingLessons", []))
    if "questions" in stages:
        for part, kind in (("mcq", "multipleChoice"), ("coding", "coding")):
            n = sum(1 for q in questions if q.get("type") == kind)
            if n:
                counts[part] = n
    if "tests" in stages:
        counts["tests"] = len(tests)
    if "course" in stages:
        counts["course"] = 1
    return counts


def part_args(parts):
    """The sync engine's stages and question kinds for the parts a lead ticked."""
    chosen = set(parts)
    selected = [s for s, group in (("reading", {"reading"}), ("questions", {"mcq", "coding"}), ("tests", {"tests"}), ("course", {"course"})) if group & chosen]
    kinds = {p for p in chosen if p in ("mcq", "coding")}
    return selected, (None if kinds in ({"mcq", "coding"}, set()) else kinds)


def start_push(r, user, paths=None, parts=None, available=None, editors=True):
    """Send the approved version to ByteXL on a background thread. Returns a queue of progress events (None marks the end).
    A success marks the package Published; a failure leaves it Approved and is written to its history."""
    import asyncio
    import threading as th
    from queue import Queue
    events = Queue()
    m = _api["m"]
    review_id = r["id"]

    def work():
        import course_package
        completed, report = [], []
        state = dict(done=0, total=0, current="Checking the ZIP")
        counter = th.Lock()

        def progress(message, advance=0, planned=None):
            with counter:
                state["current"] = message
                state["done"] += advance
                if planned is not None:
                    state["total"] = planned
                events.put(dict(kind="activity", message=message, done=state["done"], total=state["total"]))

        tokens = (course_package.reporter.set(progress), course_package.item_reporter.set(lambda item: events.put(dict(kind="item", **item))),
                  course_package.tick_reporter.set(lambda event: events.put(event)))
        try:
            progress(state["current"])
            number = r["version"] if paths else r["approvedVersion"]
            raw = review_store.store().get(file_path(r, number))
            v = next(v for v in r["versions"] if v["number"] == number)
            if raw is None or hashlib.sha256(raw).hexdigest() != v["sha256"]:
                raise RuntimeError("The stored file does not match what was approved. Upload it again.")
            owner = m.package_uploader()
            # The push is credited on ByteXL to the lead who owns the package, using the ByteXL id in the team list.
            try:
                lead = next((p for p in review_auth.team() if p["email"] == r["ownerEmail"]), {})
            except Exception:
                lead = {}
            author = str(lead.get("bytexlId") or "")
            if author and hasattr(m, "author_override"):
                m.author_override.set(author)
            if paths:
                asyncio.run(course_package.run(m, raw, r.get("readingId", ""), completed, ["reading"], owner, report=report, actor=r["ownerEmail"], only=set(paths), overwrite_unrecorded=True, author_id=author, editors=editors))
                digests = {i["path"]: i["digest"] for i in items_for(r, number)[1] if i["type"] == "reading"}
                with _lock:
                    for path in paths:
                        r.setdefault("lessons", {}).setdefault(path, {})["pushedHash"] = digests.get(path)
                    r["updated"] = now()
                    history(r, user, "Pushed lessons to ByteXL", f"{len(paths)} lesson{'s' if len(paths) != 1 else ''}: " + ", ".join(PurePosixPath(x).stem for x in paths[:4]) + (" …" if len(paths) > 4 else ""))
                    if r.get("source") == "platform" and r["status"] != PUBLISHED:
                        # every lesson that differs from the platform copy is now on the platform: nothing is left to upload
                        left = [p for p, d in _lesson_digests(r).items() if r.get("baseline", {}).get(p) != d and r.get("lessons", {}).get(p, {}).get("pushedHash") != d]
                        if not left:
                            r["status"] = PUBLISHED
                            history(r, user, "Published to ByteXL", "Every changed lesson is back in the series")
                    save(r, f"{r['title']}: {len(paths)} lessons pushed")
                review_notify.notify("lessons", r, user)
                events.put(dict(kind="success", completed=completed, report=report, summary=m.summarize(report)))
                return
            if parts is not None:
                selected, kinds = part_args(parts)
                asyncio.run(course_package.run(m, raw, r.get("readingId", ""), completed, selected, owner, report=report, actor=r["ownerEmail"], overwrite_unrecorded=True, author_id=author, kinds=kinds, editors=editors))
                names = ", ".join(PART_LABELS[x] for x in PART_LABELS if x in parts)
                with _lock:
                    done = r.setdefault("stagesPushed", {})
                    done.update({x: r["approvedVersion"] for x in parts})
                    finished = set(available or []) <= {x for x, v in done.items() if v == r["approvedVersion"]}
                    if finished:
                        r["status"] = PUBLISHED
                    r["updated"] = now()
                    history(r, user, "Published to ByteXL" if finished else "Pushed parts to ByteXL", (f"Version {r['approvedVersion']}: " if finished else "") + names)
                    save(r, f"{r['title']}: {names} pushed")
                review_notify.notify("pushed" if finished else "parts", r, user)
                events.put(dict(kind="success", completed=completed, report=report, summary=m.summarize(report)))
                return
            asyncio.run(course_package.run(m, raw, r.get("readingId", ""), completed, None, owner, report=report, actor=r["ownerEmail"], overwrite_unrecorded=True, author_id=author, editors=editors))
            with _lock:
                r["status"] = PUBLISHED
                r["updated"] = now()
                history(r, user, "Published to ByteXL", f"Version {r['approvedVersion']}, pushed by {user['name']}")
                save(r, f"{r['title']}: pushed to the platform")
            review_notify.notify("pushed", r, user)
            events.put(dict(kind="success", completed=completed, report=report, summary=m.summarize(report)))
        except Exception as exc:
            reason = str(getattr(exc, "detail", exc))
            with _lock:
                history(r, user, "Push failed", reason[:400])
                save(r, f"{r['title']}: push failed")
            events.put(dict(kind="error", message=state["current"], reason=reason, completed=completed, report=report))
        finally:
            course_package.reporter.reset(tokens[0])
            course_package.item_reporter.reset(tokens[1])
            course_package.tick_reporter.reset(tokens[2])
            _pushing.discard(review_id)
            course_package.release_memory()
            events.put(None)

    th.Thread(target=work, daemon=True).start()
    return events


_series_cache = {"at": 0, "items": [], "token": ""}


def _series_context(r, user):
    """The ByteXL reading series this lead may push into (their own, or ones made with the server's token), keyed by id."""
    import course_package
    m = _api["m"]
    if m is None:
        raise HTTPException(500, "The platform connection is not set up on this server.")
    now_s = time.time()
    if now_s - _series_cache["at"] > 30:   # the list is big and slow; a lead typing in the search box should not refetch it each time
        _series_cache.update(at=now_s, items=course_package.listing(m.bytexl_get("/api/content/v2/list?pageSize=10000")), token=m.package_uploader()["_id"])
    series = _series_cache["items"]
    try:
        lead = next((p for p in review_auth.team() if p["email"] == r["ownerEmail"]), {})
    except Exception:
        lead = {}
    allowed = {x for x in (str(lead.get("bytexlId") or ""), _series_cache["token"]) if x}
    return {x["_id"]: x for x in series if course_package.creator_of(x) in allowed}, series


def _series_row(x):
    creator = x.get("createdBy") or {}
    return dict(id=x["_id"], title=x.get("title") or "", owner=creator.get("name", "") if isinstance(creator, dict) else "")


def _current_target(r, user, title, chosen):
    """(the series this package goes into or None, the lead's series, every series). Chosen first, then the one the sync remembers, then the same name."""
    import course_package, sync_ledger
    mine, everything = _series_context(r, user)
    if chosen and chosen in mine:
        return dict(_series_row(mine[chosen]), source="chosen"), mine, everything
    remembered = sync_ledger.load(title).get("readingId")
    found = next((x for x in everything if x["_id"] == remembered), None) or next((x for x in everything if course_package.same_title(x.get("title"), title)), None)
    return (dict(_series_row(found), source="matched") if found else None), mine, everything


_STOP = {"the", "and", "for", "with", "using", "to", "of", "in", "a", "an", "course", "introduction", "intro"}


def _similar(title, mine):
    """The lead's series whose names look like this title, so a typo ('Developement') or a reworded name still gets suggested."""
    import course_package
    from difflib import SequenceMatcher
    want = [w for w in course_package.title_key(title).split() if w not in _STOP and len(w) > 1]
    if not want:
        return []
    scored = []
    for x in mine.values():
        have = [w for w in course_package.title_key(x.get("title")).split() if w not in _STOP and len(w) > 1]
        hit = sum(1 for w in want if any(SequenceMatcher(None, w, h).ratio() >= .82 for h in have))
        if hit / len(want) >= .5:
            scored.append((hit / len(want), x))
    return [_series_row(x) for _, x in sorted(scored, key=lambda t: -t[0])[:5]]


def _need_series(review_id, user, new_series):
    """A push with no series chosen, remembered or matching by name would quietly create a second course. Make the lead say so."""
    if new_series:
        return
    with _lock:
        r = get(review_id, user)
        if r.get("source") == "platform":
            return   # it was copied from a series on the platform: that series is the target
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            return
        title = ((r["versions"][-1].get("summary") or {}).get("title")) or r["title"]
        chosen = r.get("readingId", "")
    try:
        current, mine, _ = _current_target(r, user, title, chosen)
    except Exception:
        return   # the platform cannot be read right now: the push itself reports that
    if not current:
        raise HTTPException(409, "Choose which ByteXL series this goes into, or confirm that you want a new one.")


@router.get("/{review_id}/target")
def target(review_id: str, q: str = "", user=Depends(studio.who)):
    """Where a push goes on ByteXL: the series the lead chose, else the one this course already has, else a new one."""
    import course_package, sync_ledger
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who owns this package can choose where it goes.")
        title = ((r["versions"][-1].get("summary") or {}).get("title")) or r["title"]
        chosen = r.get("readingId", "")
    current, mine, everything = _current_target(r, user, title, chosen)
    words = course_package.title_key(q).split()
    results = [_series_row(x) for x in sorted(mine.values(), key=lambda x: (x.get("title") or "").casefold())
               if words and all(w in course_package.title_key(x.get("title")) for w in words)][:15]
    similar = [] if current else _similar(title, mine)
    return dict(current=current, newTitle=title, results=results, similar=similar)


class Target(BaseModel):
    readingId: str = Field(min_length=1, max_length=64)


@router.post("/{review_id}/target")
def choose_target(review_id: str, payload: Target, user=Depends(studio.who)):
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who owns this package can choose where it goes.")
    mine, _ = _series_context(r, user)
    if payload.readingId not in mine:
        raise HTTPException(400, "Pick one of your own reading series from the list.")
    with _lock:
        r["readingId"] = payload.readingId
        r["updated"] = now()
        history(r, user, "Chose where it goes on ByteXL", mine[payload.readingId].get("title") or payload.readingId)
        save(r, f"{r['title']}: target series chosen")
    return dict(_series_row(mine[payload.readingId]), source="chosen")


class Parts(BaseModel):
    newSeries: bool = False
    editors: bool = True
    parts: list[str] = Field(default_factory=list, max_length=10)


def _approved_raw(r):
    raw = review_store.store().get(file_path(r, r["approvedVersion"]))
    if raw is None:
        raise HTTPException(404, "The approved file is missing from the store.")
    return raw


@router.get("/{review_id}/push-options")
def push_choices(review_id: str, user=Depends(studio.who)):
    """What the lead can push from the approved version, and which parts are already on the platform at this version."""
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who owns this package can push it to the platform.")
        if r["status"] != APPROVED or not r.get("approvedVersion") or r["kind"] != "course":
            raise HTTPException(409, "Only an approved course can be pushed to the platform.")
        try:
            counts = push_options(_approved_raw(r))
        except (ValueError, KeyError, zipfile.BadZipFile) as exc:
            raise HTTPException(400, f"The package could not be read: {exc}")
        done = {x for x, v in r.get("stagesPushed", {}).items() if v == r["approvedVersion"]}
    return dict(version=r["approvedVersion"], parts=[dict(key=k, label=PART_LABELS[k], count=n, pushed=k in done) for k, n in counts.items()])


@router.post("/{review_id}/push")
def push(review_id: str, payload: Optional[Parts] = None, user=Depends(studio.who)):
    """The content lead who owns the package sends the approved version, or just the parts they ticked, to the platform, streaming what happens.
    A failure leaves it Approved so it can be tried again. Pushing every part publishes the package."""
    import json as _json
    from fastapi.responses import StreamingResponse
    _need_series(review_id, user, bool(payload and (payload.newSeries or (payload.parts and not {"reading", "course"} & set(payload.parts)))))
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who owns this package can push it to the platform.")
        if r["status"] != APPROVED or not r.get("approvedVersion"):
            raise HTTPException(409, "Only an approved package can be pushed to the platform.")
        if r["kind"] != "course":
            raise HTTPException(400, "Only a course package can be pushed from here. Question banks are published from the Question bank tab.")
        if review_id in _pushing:
            raise HTTPException(409, "This package is already being pushed.")
        if _api["m"] is None:
            raise HTTPException(500, "The platform connection is not set up on this server.")
        try:
            available = list(push_options(_approved_raw(r)))
        except (ValueError, KeyError, zipfile.BadZipFile) as exc:
            raise HTTPException(400, f"The package could not be read: {exc}")
        parts = list(dict.fromkeys(payload.parts)) if payload and payload.parts else list(available)
        unknown = [x for x in parts if x not in available]
        if unknown:
            raise HTTPException(400, f"This package has nothing to push for: {unknown[0]}")
        _pushing.add(review_id)
    events = start_push(r, user, parts=parts, available=available, editors=payload.editors if payload else True)

    def stream():
        while (event := events.get()) is not None:
            yield _json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})


class Lessons(BaseModel):
    newSeries: bool = False
    editors: bool = True
    paths: list[str] = Field(min_length=1, max_length=400)


def _lesson_digests(r):
    return {i["path"]: i["digest"] for i in items_for(r, r["version"])[1] if i["type"] == "reading" and i.get("digest")}


@router.post("/{review_id}/lessons/approve")
def approve_lessons(review_id: str, payload: Lessons, user=Depends(studio.who)):
    """The manager approves single lessons (a topic, or every lesson of a chapter) without approving the whole course."""
    if not is_manager(user):
        raise HTTPException(403, "Only the manager can approve lessons.")
    with _lock:
        r = get(review_id, user)
        if r["status"] == PUBLISHED or r["kind"] != "course":
            raise HTTPException(409, "Lessons can only be approved in a course that is still in review.")
        digests = _lesson_digests(r)
        unknown = [p for p in payload.paths if p not in digests]
        if unknown:
            raise HTTPException(400, f"Not a lesson of this version: {unknown[0]}")
        open_comments = {c["item"] for c in r["comments"] if not c.get("parent") and not c["done"] and c["version"] == r["version"]}
        blocked = [p for p in payload.paths if "reading:" + p in open_comments]
        if blocked:
            raise HTTPException(409, f"{PurePosixPath(blocked[0]).stem} still has an open comment. Resolve it first.")
        if all(r.get("lessons", {}).get(p, {}).get("approvedHash") == digests[p] for p in payload.paths):
            return row(r)   # already approved exactly as it stands: a second click changes nothing and says nothing
        for p in payload.paths:
            r.setdefault("lessons", {}).setdefault(p, {}).update(approvedHash=digests[p], approvedBy=user["name"], approvedAt=now())
        r["updated"] = now()
        history(r, user, "Approved lessons", f"{len(payload.paths)} lesson{'s' if len(payload.paths) != 1 else ''}: " + ", ".join(PurePosixPath(x).stem for x in payload.paths[:4]) + (" …" if len(payload.paths) > 4 else ""))
        save(r, f"{r['title']}: lessons approved")
    return row(r)


@router.post("/{review_id}/lessons/push")
def push_lessons(review_id: str, payload: Lessons, user=Depends(studio.who)):
    """Send approved lessons (one topic, a chapter, or any selection) to the platform. Only the content lead who owns the package can do this."""
    from fastapi.responses import StreamingResponse
    _need_series(review_id, user, payload.newSeries)
    with _lock:
        r = get(review_id, user)
        if is_manager(user) or r["ownerEmail"] != user["email"]:
            raise HTTPException(403, "Only the content lead who owns this package can push lessons.")
        if r["kind"] != "course" or r["status"] == PUBLISHED:
            raise HTTPException(409, "Only lessons of a course that is not yet fully published can be pushed.")
        digests, state = _lesson_digests(r), r.get("lessons", {})
        whole = r["status"] == APPROVED and r.get("approvedVersion") == r["version"]
        for p in payload.paths:
            if p not in digests:
                raise HTTPException(400, f"Not a lesson of this version: {p}")
            if not whole and state.get(p, {}).get("approvedHash") != digests[p]:
                raise HTTPException(409, f"{PurePosixPath(p).stem} is not approved in its current form. The manager approves it first.")
        if review_id in _pushing:
            raise HTTPException(409, "A push is already running for this package.")
        if _api["m"] is None:
            raise HTTPException(500, "The platform connection is not set up on this server.")
        _pushing.add(review_id)
    import json as _json
    events = start_push(r, user, list(dict.fromkeys(payload.paths)), editors=payload.editors)

    def stream():
        while (event := events.get()) is not None:
            yield _json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})
