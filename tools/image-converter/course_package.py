"""Course packages: one workbook + readings, published as a sync.

Every run compares the ZIP with what ByteXL already holds (and with what the last run sent):
new items are created, changed items are updated, unchanged items are skipped. Every decision
is reported item by item so a content lead can see exactly what happened.
"""
import asyncio
import contextvars
from concurrent.futures import ThreadPoolExecutor
from contextvars import ContextVar
import hashlib
import os
import io
import json
import posixpath
import re
import urllib.parse
import zipfile
from pathlib import PurePosixPath

import sync_ledger
from sync_ledger import digest

STAGES = ("reading", "questions", "tests", "course")

# A publish request owns its reporters, including nested calls from the reading importer.
reporter = ContextVar("package_reporter", default=None)
item_reporter = ContextVar("package_item_reporter", default=None)
tick_reporter = ContextVar("package_tick_reporter", default=None)
# Bump when the published form of a lesson changes (for example the code editor embed), so existing lessons are refreshed once.
EDITOR_FORMAT = 3
WORKERS = max(1, int(os.environ.get("SYNC_WORKERS", "6")))   # each worker may hold a picture in memory; the small host has little to spare

IMAGE_REF = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)|<img[^>]+src=[\"']([^\"']+)", re.I)


def release_memory():
    """Hand freed memory back to the system. Python keeps what a big upload or a 125k-question stream used unless asked,
    and the host restarts the service when it stays over its limit."""
    import gc
    gc.collect()
    try:
        import ctypes
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except Exception:
        pass


def activity(message, *, advance=0, total=None):
    callback = reporter.get()
    if callback:
        callback(message, advance, total)


def tally(resource, total):
    """Announce how many items of a kind are about to be processed (images, editors, readings...)."""
    callback = tick_reporter.get()
    if callback:
        callback(dict(kind="tally", resource=resource, total=total))


def tick(resource, label, state="done"):
    """One item changed state: start, done or fail. The page turns these into the live lane."""
    callback = tick_reporter.get()
    if callback:
        callback(dict(kind="tick", resource=resource, label=label, state=state))


def pmap(function, items, workers=None):
    """Run function over items in parallel threads and return results in order. The first failure stops the rest."""
    items = list(items)
    workers = workers or WORKERS
    if len(items) <= 1 or workers <= 1:
        return [function(item) for item in items]
    context = contextvars.copy_context()
    with ThreadPoolExecutor(max_workers=min(workers, len(items))) as pool:
        futures = [pool.submit(context.copy().run, function, item) for item in items]
        try:
            return [future.result() for future in futures]
        except BaseException:
            for future in futures:
                future.cancel()
            raise


def require(condition, message):
    if not condition:
        raise ValueError(message)


def lesson_digest(archive, names, path, markdown):
    """Fingerprint a lesson from its location, text and every local image it shows."""
    base = PurePosixPath(path).parent
    images = []
    for match in IMAGE_REF.finditer(markdown):
        ref = (match.group(1) or match.group(2) or "").split("#")[0].split("?")[0]
        if not ref or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
            continue
        name = posixpath.normpath(str(base / urllib.parse.unquote(ref)))
        if name in names:
            images.append((name, hashlib.sha256(archive.read(name)).hexdigest()))
    return digest([path, markdown, images, EDITOR_FORMAT])


def load(raw, selected=None, only=None):
    from course_workbook import unpack
    raw = unpack(raw, selected)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names = set(archive.namelist())
        require(sum(i.file_size for i in archive.infolist()) <= 100_000_000, "Expanded ZIP exceeds 100 MB")
        require(len(archive.namelist()) == len(names), "Duplicate ZIP paths")
        require("course.json" in names, "Missing course.xlsx at the ZIP root. Download the template and place it beside the reading folder, then ZIP those files together.")
        manifest = json.loads(archive.read("course.json"))
        stages = manifest["stages"]
        require(stages and stages == [s for s in STAGES if s in stages], "Invalid stage order")
        if selected is not None:
            stages = [s for s in stages if s in selected]
            require(stages, "No selected stages are present in this ZIP")
            manifest["stages"] = stages
        def data(name):
            return json.loads(archive.read(name))
        sections = manifest.get("sections", [])
        files, pending = [], []
        if "reading" in stages:
            for section in sections:
                for lesson in section["lessons"]:
                    path = lesson["path"]
                    if path and path in names:
                        markdown = archive.read(path).decode()
                        files.append({"path": path, "markdown": markdown, "hash": lesson_digest(archive, names, path, markdown)})
                    elif path or "course" not in stages:
                        pending.append({"title": lesson["title"], "path": path})
                    # no file named and the course page is being built: the lesson is expected to be on ByteXL already; the course step checks that
            require(len({f["path"] for f in files}) == len(files), "A reading file is listed twice in the Course outline sheet")
        if only is not None:  # a partial push: just these lessons, the rest of the series stays as it is
            files = [f for f in files if f["path"] in only]
            pending = []
        manifest["pendingLessons"] = pending
        taxonomy = data("taxonomy.json") if "questions" in stages else []
        questions = data("questions.json") if "questions" in stages else []
        paths = {(r["subject"], r["topic"], r["subtopic"]) for r in taxonomy}
        require("questions" not in stages or questions, "MCQs / Coding sheets: add at least one question.")
        for q in questions:
            require(any(s in q["subjects"] and t in q["topics"] and u in q["subTopics"] for s,t,u in paths), "Missing taxonomy for " + q["title"])
        names_of_questions = {q["title"] for q in questions}
        require(len(names_of_questions) == len(questions), "Duplicate question names")
        tests = data("tests.json") if "tests" in stages else []
        require("tests" not in stages or tests, "Tests sheet: add at least one test and its questionTitle rows.")
        for t in tests:
            require(t["set"] in (1,2) and t["questions"] and t["title"].strip(), "Invalid test")
            if questions:
                require(set(t["questions"]) <= names_of_questions, "Test references an unknown question")
        if "course" in stages:
            require(sections and manifest["title"].strip(), "Course outline is missing")
        return manifest, files, taxonomy, questions, tests, raw


def parse(raw, selected=None):
    return load(raw, selected)[:5]


MD_IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg")


def lesson_image_refs(markdown):
    """Every local picture a lesson shows, as written. A name with a space in it (images/a b.png) counts, as does one with a title after it."""
    refs = []
    for match in MD_IMAGE.finditer(markdown):
        target = match.group(1).strip()
        if target.startswith("<") and ">" in target:
            target = target[1:target.index(">")]
        else:
            target = re.sub(r"""\s+(?:"[^"]*"|'[^']*')\s*$""", "", target)
        refs.append(target)
    for match in IMAGE_REF.finditer(markdown):
        if match.group(2):                      # <img src="..."> (the ![](...) form is read above, which allows spaces)
            refs.append(match.group(2))
    return [r.split("#")[0].split("?")[0] for r in refs if r and not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", r)]


def image_path_for(names, lesson, ref):
    """The file in the ZIP that a lesson's picture points to: the path next to the lesson, else the one file with that name."""
    name = posixpath.normpath(str(PurePosixPath(lesson).parent / urllib.parse.unquote(ref)))
    if name in names:
        return name
    base = PurePosixPath(urllib.parse.unquote(ref)).name
    same = [n for n in names if PurePosixPath(n).name == base and n.lower().endswith(IMAGE_EXT)]
    return same[0] if len(same) == 1 else None


def missing_images(names, lesson, markdown):
    return sorted({r for r in lesson_image_refs(markdown) if not image_path_for(names, lesson, r)})


def reduced_zip(unpacked, keep):
    """The ZIP without markdown that does not need publishing, so unchanged lessons are not converted again."""
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(unpacked)) as source, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target:
        names = set(source.namelist())
        used = set()
        for path in keep:
            markdown = source.read(path).decode()
            for ref in lesson_image_refs(markdown):
                found = image_path_for(names, path, ref)
                if found:
                    used.add(found)
        for info in source.infolist():
            name = info.filename
            if name in ("course.json", "taxonomy.json", "questions.json", "tests.json") or name.endswith("/"):
                continue
            if name.lower().endswith((".md", ".markdown")):
                if name not in keep:
                    continue
            elif name not in used:
                continue  # an image no changed lesson shows: not uploaded again
            target.writestr(name, source.read(name))
    return out.getvalue()


def question_images(question, archive_bytes, upload):
    """A copy of the question whose local pictures (![alt](images/x.png) in the description or explanation) are on ByteXL.
    Paths are relative to the ZIP root. Anything already a web address is left alone."""
    texts = {k: question.get(k) or "" for k in ("description", "explanation")}
    if not any(IMAGE_REF.search(t) for t in texts.values()):
        return question
    out = dict(question)
    tally("images", sum(len(IMAGE_REF.findall(t)) for t in texts.values()))
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as z:
        names = set(z.namelist())
        for key, text in texts.items():
            def swap(match):
                ref = match.group(2)
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
                    return match.group(0)
                path = posixpath.normpath(urllib.parse.unquote(ref.split("#")[0].split("?")[0]).lstrip("/"))
                require(path in names, f"{question['title']}: the picture {ref!r} is not in the ZIP")
                name = PurePosixPath(path).name
                tick("images", name, "start")
                try:
                    url = upload(name, z.read(path), "question-images")
                except Exception:
                    tick("images", name, "fail")
                    raise
                tick("images", name, "done")
                return match.group(1) + url + match.group(3)
            if text:
                out[key] = re.sub(r"(!\[[^\]]*\]\(\s*<?)([^)\s>]+)(>?[^)]*\))", swap, text)
    return out


CODE_BLOCK = re.compile(r"(?m)^\x60{3}(python|java|javascript|cpp|c|sql)\s*\n([\s\S]*?)^\x60{3}[ \t]*$")
NO_EDITOR = {"sql"}   # languages that stay plain code; there is no editor to make for them
EDITOR_FILES = {"python": "main.py", "java": "Main.java", "javascript": "index.js", "cpp": "main.cpp", "c": "main.c", "sql": "main.sql"}


def editor_frame(url):
    """A full-width editor tall enough for code and its console. Without a size the browser squeezes it to a sliver."""
    return ('<iframe\n frameBorder="0"\n height="520"\n src="' + url + '"\n title="Code editor"\n'
            ' allow="clipboard-read; clipboard-write; fullscreen"\n width="100%"\n></iframe>')


def listing(response):
    if isinstance(response, list):
        return [x for x in response if isinstance(x, dict)]
    if isinstance(response, dict):
        return [x for x in (response.get("items") or response.get("data") or []) if isinstance(x, dict)]
    return []


def creator_of(item):
    creator = (item or {}).get("createdBy") or {}
    return creator.get("_id") if isinstance(creator, dict) else creator


def title_key(value):
    """Titles compared by their words only, so 'Raw HTTP: the SDK' and a file named 'Raw HTTP- the SDK' are the same lesson."""
    return " ".join(re.sub(r"[^0-9a-z]+", " ", str(value or "").casefold()).split())


def same_title(a, b):
    return " ".join(str(a or "").split()).casefold() == " ".join(str(b or "").split()).casefold()


async def editorize(api, files):
    """Turn the runnable code blocks of these lessons ({path, markdown}) into OneCompiler editors, in place.
    A block the sandbox cannot run stays plain code. Returns how many editors were made and how many blocks were kept plain."""
    names = {"python": "main.py", "java": "Main.java", "javascript": "index.js", "cpp": "main.cpp", "c": "main.c", "sql": "main.sql"}
    jobs, plain = [], 0
    for file in files:
        for match in re.finditer(r"(?m)^\x60{3}(python|java|javascript|cpp|c|sql)\s*\n([\s\S]*?)^\x60{3}[ \t]*$", file["markdown"]):
            lang, code = match.groups()
            # A block the sandbox cannot run (a package it lacks, a name nothing defines) stays plain code instead of stopping the push.
            # So does a language with no editor of its own: a bare SQL block has no database or dialect to run in.
            try:
                gone = getattr(api, "missing_sandbox_packages", lambda *a: [])(lang, code, []) or getattr(api, "undefined_top_level_names", lambda *a: [])(lang, code)
            except Exception:
                gone = []   # the screen itself failing must not stop a push; the editor call has its own guard
            if not gone and lang in NO_EDITOR:
                gone = [lang + " has no editor"]
            if gone:
                plain += 1
                activity(f"Kept as plain code ({', '.join(gone)}) · {PurePosixPath(file['path']).stem}")
                continue
            jobs.append(dict(file=file, start=match.start(), end=match.end(), lang=lang,
                             label=f"{PurePosixPath(file['path']).stem} · line {file['markdown'].count(chr(10), 0, match.start()) + 1}",
                             payload={"language": lang, "code": code, "filename": names[lang]}))
    if jobs:
        tally("editors", len(jobs))

        def make_editor(job):
            tick("editors", job["label"], "start")
            try:
                result = asyncio.run(api.create_onecompiler_workspace(job["payload"]))
            except BaseException as exc:
                if getattr(exc, "status_code", 0) == 400:    # the editor service refuses this block: it stays plain code
                    tick("editors", job["label"], "fail")
                    return None
                tick("editors", job["label"], "fail")
                raise
            tick("editors", job["label"], "done")
            return result["embedUrl"]

        activity(f"Creating {len(jobs)} code editors")
        urls = await asyncio.get_running_loop().run_in_executor(None, contextvars.copy_context().run, lambda: pmap(make_editor, jobs))
        made = 0
        for job, url in sorted(zip(jobs, urls), key=lambda pair: -pair[0]["start"]):
            if not url:
                plain += 1
                continue
            made += 1
            md = job["file"]["markdown"]
            job["file"]["markdown"] = md[:job["start"]] + editor_frame(url) + md[job["end"]:]
        return made, plain
    return 0, plain


async def run(api, raw, reading_id, progress, selected=None, owner=None, *, dry=False, force=False, report=None, actor="", editors=True, only=None, overwrite_unrecorded=False, author_id="", kinds=None):
    """Sync the ZIP to ByteXL. With dry=True nothing is written and `report` lists what would happen.
    editors=False leaves code blocks as plain code instead of turning them into OneCompiler editors."""
    manifest, files, taxonomy, questions, tests, unpacked = load(raw, selected, only)
    if kinds is not None:  # only MCQs, or only coding questions, of the questions stage
        wanted = {"mcq": "multipleChoice", "coding": "coding"}
        questions = [q for q in questions if q.get("type") in {wanted[k] for k in kinds}]
    if not editors:
        for f in files:  # a different fingerprint, so switching the option re-syncs the lessons
            f["hash"] += "|plain"
    mine = {owner["_id"]} | ({author_id} if author_id else set()) if owner else set()   # who may already own a series or course of this name
    stages = manifest["stages"]
    sections = manifest.get("sections", [])
    title = manifest["title"]
    report = report if report is not None else []
    ledger = sync_ledger.load(title)
    verb = {"created": "will create", "updated": "will update"} if dry else {}

    def note(stage, name, action, reason="", advance=1):
        item = dict(stage=stage, title=name, action=action, reason=reason)
        report.append(item)
        callback = item_reporter.get()
        if callback:
            callback(item)
        activity(f"{stage.capitalize()} · {name} · {verb.get(action, action)}", advance=advance)

    if not dry and hasattr(api, "clear_list_cache"):
        api.clear_list_cache()               # a real sync starts from what ByteXL holds now, not from a saved copy
    total = len(files) + len(questions) + len(tests) + int("questions" in stages)
    if "course" in stages:
        total += len(sections) + 1
    activity("ZIP checked", total=total)
    if "course" in stages and sections and files and "reading" in stages:
        have = {title_key(r["topicTitle"]) for r in api.markdown_records([{"path": f["path"], "markdown": ""} for f in files])}
        missing = [l["title"] for s in sections for l in s["lessons"] if title_key(l["title"]) not in have]
        for name in missing:
            note("course", name, "failed", "The course outline lists this lesson, but no reading file in the ZIP has this title. Check the title or the file name.", advance=0)
        require(dry or not missing, f"{len(missing)} lesson(s) in the course outline have no reading file, for example: {missing[0] if missing else ''}")
    if hasattr(api, "published_tests_cached") and ("questions" in stages or tests or "course" in stages):
        # The three big ByteXL lists download side by side instead of one after another.
        titles = {q["title"] for q in questions} | {n for t in tests for n in t["questions"]}
        loaders = []
        if "questions" in stages or tests:
            loaders.append(("questions", lambda: api.published_questions_named(titles)))
        if tests or "course" in stages:
            loaders.append(("tests", lambda: api.published_tests_cached()))
        if "course" in stages:
            loaders.append(("courses", lambda: api.courses_cached()))
        activity("Reading your questions, tests and courses from ByteXL at the same time")

        def warm(loader):
            name, load_it = loader
            tick("check", name, "start")
            try:
                load_it()
            except Exception:
                pass  # the real step below reports the error with context
            tick("check", name, "done")
        await asyncio.get_running_loop().run_in_executor(None, contextvars.copy_context().run, lambda: pmap(warm, loaders, len(loaders)))
    tick("check", "compare", "start")
    for lesson in manifest.get("pendingLessons", []):
        note("reading", lesson["title"], "pending", (f"No file at {lesson['path']!r} in the ZIP yet. Add it (check the path for typos) and it will be picked up." if lesson["path"] else "No markdownPath given yet."), advance=0)

    try:
        # ------------------------------------------------------------ reading series
        product = {"_id": reading_id, "contentSections": []}
        if "reading" in stages or "course" in stages:
            if reading_id and ledger.get("readingId") and ledger["readingId"] != reading_id:
                ledger["lessons"] = {}   # this ZIP was last sent to another series; what that run recorded says nothing about this one
            reading_id = reading_id or ledger.get("readingId")
            if reading_id:
                try:
                    product = api.fetch_content(reading_id)
                except Exception:
                    reading_id = ""
            if not reading_id:
                activity("Looking for this course's reading series on ByteXL")
                found = [x for x in (api.series_listing() if hasattr(api, "series_listing") else listing(api.bytexl_get("/api/content/v2/list?pageSize=10000"))) if same_title(x.get("title"), title)]
                if found and owner and creator_of(found[0]) not in mine:
                    raise ValueError(f"A reading series called {title!r} already exists and belongs to someone else. Change courseTitle in the Setup sheet.")
                if found:
                    reading_id = found[0]["_id"]
                    product = api.fetch_content(reading_id)
            if not reading_id and "reading" in stages:
                require(owner, "Select the reading series")
                if dry:
                    product = {"contentSections": []}
                else:
                    activity("Creating reading series · " + title)
                    reading_id = api.get_bytexl_id()
                    api.save_content({"_id": reading_id, "title": title, "description": "", "reportSkip": True, "contentSections": [], **({"createdBy": {"_id": author_id}, "authors": [{"_id": author_id}]} if author_id else {})})
                    created = api.fetch_content(reading_id)
                    require(creator_of(created) in mine, "Reading series ownership could not be verified. Upload stopped.")
                    product = created
                    progress.append("Reading series created: " + reading_id)
            if "course" in stages:
                require(reading_id or dry, "Select the reading series")

        # ------------------------------------------------------------ readings
        if "reading" in stages and files:
            records = api.markdown_records([{"path": f["path"], "markdown": f["markdown"]} for f in files])
            plan = {i["path"]: i for i in api.build_upload_plan(product, records, True)["items"]}
            ledger_lessons = ledger.get("lessons", {})
            todo, decisions = [], {}
            for f in files:
                on_platform = f["path"] in plan and plan[f["path"]]["pageAction"] == "update"
                if not on_platform:
                    decisions[f["path"]] = ("created", "New reading")
                elif force:
                    decisions[f["path"]] = ("updated", "Re-uploaded on request")
                elif overwrite_unrecorded and only is not None:
                    decisions[f["path"]] = ("updated", "Pushed from the review, so ByteXL now matches the approved text")
                elif f["path"] not in ledger_lessons and overwrite_unrecorded:
                    decisions[f["path"]] = ("updated", "Pushed from the review, so ByteXL now matches the approved text")
                elif f["path"] not in ledger_lessons:
                    decisions[f["path"]] = ("skipped", "Already on ByteXL. Future edits will be detected from now on.")
                elif ledger_lessons[f["path"]] != f["hash"]:
                    decisions[f["path"]] = ("updated", "Text, images or position changed since the last upload")
                else:
                    decisions[f["path"]] = ("skipped", "No changes since the last upload")
                if decisions[f["path"]][0] != "skipped":
                    todo.append(f)
            absent_paths = set()
            if todo:
                zip_names = set(zipfile.ZipFile(io.BytesIO(unpacked)).namelist())
                absent = []
                for f in todo:
                    lost = missing_images(zip_names, f["path"], f["markdown"])
                    if lost:
                        absent.append((f, lost))
                        absent_paths.add(f["path"])
                        note("reading", PurePosixPath(f["path"]).stem, "failed", "Picture not found in the ZIP: " + ", ".join(lost[:3]) + (" and more" if len(lost) > 3 else "") + ". Add the file or fix the name.", advance=0)
                if absent and not dry:
                    raise ValueError(f"{len(absent)} lesson(s) show a picture that is not in the ZIP, for example {PurePosixPath(absent[0][0]['path']).stem}: {absent[0][1][0]}")
            if todo and not dry:
                from starlette.datastructures import UploadFile
                activity("Preparing lesson images")
                converted = await api.convert(UploadFile(io.BytesIO(reduced_zip(unpacked, {f["path"] for f in todo})), filename="course.zip"))
                require('failed=0,missing=0' in converted.headers["X-Stats"], "Reading images could not be resolved")
                converted_bytes = b''.join([chunk async for chunk in converted.body_iterator])
                with zipfile.ZipFile(io.BytesIO(converted_bytes)) as archive:
                    for file in todo:
                        file["markdown"] = archive.read(file["path"]).decode()
                if editors:
                    await editorize(api, todo)
                activity("Matching lessons to the reading series")
                # Unchanged lessons ride along only so the series keeps its full lesson order.
                payload = [{"path": f["path"], "markdown": f["markdown"]} for f in todo] + \
                          [{"path": f["path"], "markdown": "", "keep": True} for f in files if decisions[f["path"]][0] == "skipped"]
                tally("readings", len(todo))
                await api.upload_to_product({"confirm": True, "readingId": reading_id, "files": payload})
                progress.append("Reading material uploaded")
            for f in files:
                if f["path"] in absent_paths:
                    continue                      # already listed above as failed, with the missing picture named
                action, reason = decisions[f["path"]]
                note("reading", PurePosixPath(f["path"]).stem, action, reason)
                if not dry:
                    ledger_lessons[f["path"]] = f["hash"]
            if not dry:
                ledger["readingId"] = reading_id
                sync_ledger.save(title, ledger)

        # ------------------------------------------------------------ taxonomy and questions
        known = {}
        wanted_titles = {q["title"] for q in questions} | {n for t in tests for n in t["questions"]}
        if "questions" in stages:
            activity("Looking up your questions on ByteXL")
            for q in api.published_questions_named(wanted_titles):
                name = q.get("title")
                known[name] = None if name in known else q
            ledger_questions = ledger.get("questions", {})
            todo, decisions = [], {}
            for q in questions:
                h = digest(q)
                on_platform = known.get(q["title"]) is not None
                if not on_platform:
                    decisions[q["title"]] = ("created", "New question")
                elif force:
                    decisions[q["title"]] = ("updated", "Re-uploaded on request")
                elif q["title"] not in ledger_questions:
                    decisions[q["title"]] = ("skipped", "Already on ByteXL. Future edits will be detected from now on.")
                elif ledger_questions[q["title"]] != h:
                    decisions[q["title"]] = ("updated", "Question text, options or answer changed")
                else:
                    decisions[q["title"]] = ("skipped", "No changes since the last upload")
                if decisions[q["title"]][0] != "skipped":
                    todo.append(q)
            tax_hash = digest(taxonomy)
            if taxonomy and (todo or force or tax_hash != ledger.get("taxonomy")):
                if not dry:
                    activity(f"Registering {len(taxonomy)} taxonomy paths")
                    api.bytexl_post("/api/metadata/bulk?curriculumScope=nonCurriculum", {"rows": taxonomy})
                    progress.append("Taxonomy uploaded")
                note("taxonomy", f"{len(taxonomy)} taxonomy " + ("path" if len(taxonomy) == 1 else "paths"), "updated" if ledger.get("taxonomy") else "created", "Taxonomy registered")
            else:
                note("taxonomy", f"{len(taxonomy)} taxonomy " + ("path" if len(taxonomy) == 1 else "paths"), "skipped", "No changes since the last upload")
            if not dry:
                ledger["taxonomy"] = tax_hash
                if todo:
                    tally("questions", len(todo))
                batches = [todo[start:start+25] for start in range(0, len(todo), 25)]
                def save_batch(batch):
                    activity("Uploading questions " + ", ".join(q["title"] for q in batch))
                    ready = [question_images(q, unpacked, api.upload_to_s3) for q in batch]
                    saved = api.upsert_assessment_questions(ready)
                    for index, question in enumerate(batch):
                        if index < len(saved) and saved[index].get("_id"):
                            tick("questions", question["title"])
                    return saved
                for batch, saved in zip(batches, pmap(save_batch, batches, min(WORKERS, 4))):
                    for index, question in enumerate(batch):
                        result = saved[index] if index < len(saved) else {}
                        require(result.get("_id"), f"{question['title']} — {result.get('message') or result.get('error') or 'ByteXL did not return a question ID'}")
                        known[question["title"]] = {**question, "_id": result["_id"]}
                        ledger_questions[question["title"]] = digest(question)
                if todo:
                    progress.append(f"{len(todo)} questions uploaded")
            for q in questions:
                action, reason = decisions[q["title"]]
                note("questions", q["title"], action, reason)
                if not dry and action == "skipped":
                    ledger_questions[q["title"]] = digest(q)
            if not dry:
                sync_ledger.save(title, ledger)

        # ------------------------------------------------------------ tests
        links = {}
        existing = []
        if tests and not known and not dry:
            activity("Finding published questions for your tests")
            for q in api.published_questions_named(wanted_titles):
                name = q.get("title")
                known[name] = None if name in known else q
        if tests or "course" in stages:
            activity("Loading published tests")
            existing = api.published_tests_cached()
        ledger_tests = ledger.get("tests", {})
        prefix = str(manifest.get("testPrefix") or manifest["title"]).strip()
        qtype = {**{k: v.get("type") for k, v in known.items() if v}, **{q["title"]: q["type"] for q in questions}}
        if tests and not dry:
            tally("tests", len(tests))
        def build_test(t):          # each test is independent, so they are built several at a time
            pool = [known.get(name) for name in t["questions"]]
            if t["set"] == 1:
                types = {qtype.get(name) for name in t["questions"]}
                if None not in types:
                    require(types in ({"multipleChoice"}, {"coding"}), "Create separate Quiz and Lab tests for Set 1.")
                    kind = "Lab" if "coding" in types else "Quiz"
                    require(str(t.get("topic") or "").strip() and prefix, "Enter the course prefix and test topic")
                    t["title"] = f"{prefix} - {kind} - {str(t.get('topic') or '').strip()}"
                    t["intent"] = kind.lower()
                elif not dry:
                    raise ValueError("Missing, ambiguous or incorrectly tagged questions for " + t["title"])
            if not dry:
                require(all(q and api.is_set_question(q, t["set"]) for q in pool), "Missing, ambiguous or incorrectly tagged questions for " + t["title"])
            h = digest([t["title"], t["set"], t.get("minutes"), t["questions"]])
            matches = [x for x in existing if x.get("title") == t["title"]]
            ids = [q["_id"] for q in pool if q and q.get("_id")] if not dry else []
            action, reason, test_id = "created", "New test", None
            if matches:
                require(len(matches) == 1, "Two tests on ByteXL share the title " + t["title"])
                test_id = matches[0]["_id"]
                if dry:
                    action, reason = ("updated", "Re-uploaded on request") if force else (("skipped", "Already on ByteXL") if t["title"] not in ledger_tests else (("skipped", "No changes since the last upload") if ledger_tests[t["title"]] == h else ("updated", "Question list changed")))
                elif set(api.fetch_test_question_ids(test_id)) == set(ids) and not force:
                    action, reason = "skipped", "Already matches ByteXL"
                elif ledger_tests.get(t["title"]) == h and not force:
                    action, reason = "skipped", "Edited on ByteXL after the last upload. Left as it is (use re-upload to overwrite)."
                else:
                    action, reason = "updated", "Question list changed" if not force else "Re-uploaded on request"
            if not dry and action != "skipped":
                activity("Building test · " + t["title"])
                payload = api.build_standardized_assessment_payload(t["title"], t.get("minutes", 30), "published", False, ids, test_intent=t.get("intent", "standardizedAssessment"), lab_mode=t["set"] == 1)
                if test_id:
                    detail = api.bytexl_get(f"/api/tests/{test_id}")
                    current = detail.get("data") if isinstance(detail, dict) and isinstance(detail.get("data"), dict) else (detail if isinstance(detail, dict) else {})
                    payload = {**current, **payload, "_id": test_id}
                result = api.bytexl_post("/api/tests", payload)
                test_id = (result.get("data", result) if isinstance(result, dict) else {}).get("_id") or test_id
            if not dry:
                tick("tests", t["title"])  # built or skipped, either way this test is finished
                ledger_tests[t["title"]] = h
                if t["set"] == 1:
                    links[t["title"]] = test_id
                progress.append("Test ready: " + t["title"])
            note("tests", t["title"], action, reason)
        pmap(build_test, tests, max(WORKERS, 6))
        if tests and not dry:
            sync_ledger.save(title, ledger)

        # ------------------------------------------------------------ course page
        if "course" in stages:
            spare_ids = []

            def next_id():
                if not spare_ids:          # new ids are asked for in groups, side by side, instead of one request per lesson
                    spare_ids.extend(pmap(lambda _: api.get_bytexl_id(), range(24), 8))
                return spare_ids.pop(0)

            def node(name, **fields):
                return {"_id": next_id(), "title": name, **fields}
            course_hash = digest([title, sections])
            activity("Looking up your course on ByteXL")
            courses = api.courses_cached()
            courses = courses if isinstance(courses, list) else listing(courses)
            current_course = None
            if ledger.get("courseId"):
                current_course = next((c for c in courses if c.get("_id") == ledger["courseId"]), None)
            if not current_course:
                same = [c for c in courses if same_title(c.get("title"), title)]
                if same and owner and creator_of(same[0]) not in mine:
                    raise ValueError(f"A course called {title!r} already exists and belongs to someone else. Change courseTitle in the Setup sheet.")
                current_course = same[0] if same else None
            if current_course and not force and ledger.get("courseId") == current_course.get("_id") and ledger.get("course") == course_hash:
                activity("Course page", advance=len(sections) + 1)
                note("course", title, "skipped", "No changes since the last upload", advance=0)
            elif current_course and not force and not ledger.get("courseId"):
                note("course", title, "skipped", "Already on ByteXL. Future edits will be detected from now on.", advance=len(sections) + 1)
                if not dry:
                    ledger.update(courseId=current_course["_id"], course=course_hash)
            elif dry:
                note("course", title, "updated" if current_course else "created", "Chapters, lessons or tests changed" if current_course else "New course page", advance=len(sections) + 1)
            else:
                product = api.fetch_content(reading_id)
                old = api.bytexl_courses_get(current_course["_id"]) if current_course else {}
                old_ids = {}
                for module in old.get("modules", []):
                    old_ids[(module.get("title"),)] = module.get("_id")
                    for topic in module.get("topics", []):
                        old_ids[(module.get("title"), topic.get("title"))] = topic.get("_id")
                        for sub in topic.get("subTopics", []):
                            old_ids[(module.get("title"), topic.get("title"), sub.get("title"))] = sub.get("_id")
                def keep(*path, **fields):
                    node_ = node(path[-1], **fields)
                    node_["_id"] = old_ids.get(path) or node_["_id"]
                    return node_
                modules = {}
                published_questions = None
                for section in sections:
                    activity("Assembling chapter · " + section["chapter"])
                    items = []
                    for lesson in section["lessons"]:
                        activity("Linking reading · " + lesson["title"])
                        hits = [(s,p) for s in product["contentSections"] if title_key(s["title"])==title_key(section["readingSection"]) for p in s["contentPages"] if title_key(p["title"])==title_key(lesson["title"])]
                        require(len(hits)==1, "Reading is not on ByteXL yet: "+lesson["title"])
                        s,p = hits[0]
                        url = api.coursebuilder.reading_material_url(reading_id,product["title"],p["_id"],s["title"],p["title"])
                        items.append(keep(section["unit"], section["chapter"], p["title"], topicType="readingMaterial", data=url, time=0))
                    for name in section.get("set1Tests",[]):
                        activity("Linking test · " + name)
                        label = re.fullmatch(r".+? - (Quiz|Lab) - (.+)", name)
                        require(label, "Course tests must use Course prefix - Quiz or Lab - Topic")
                        if name not in links:
                            matches = [x for x in existing if x.get("title")==name]
                            require(len(matches)==1,"Cannot resolve existing test: "+name)
                            ids = api.fetch_test_question_ids(matches[0]["_id"])
                            question_type = "coding" if label[1] == "Lab" else "multipleChoice"
                            found_q = api.published_questions_by_id(ids) if hasattr(api, "published_questions_by_id") else [q for q in api.published_question_items() if q.get("_id") in ids]
                            available = {q["_id"] for q in found_q if api.is_set_question(q,1) and q.get("type") == question_type}
                            require(ids and ids <= available,"Course tests require Set 1 questions")
                            links[name] = matches[0]["_id"]
                        items.append(keep(section["unit"], section["chapter"], f"{label[1]} - {label[2]}", topicType="challenge", data=links[name], time=0))
                    modules.setdefault(section["unit"],[]).append(keep(section["unit"], section["chapter"], subTopics=items))
                    activity("Chapter prepared · " + section["chapter"], advance=1)
                activity("Saving course · " + title)
                body = {**old, "title": title, "description": old.get("description", ""), "courseType": old.get("courseType", "pbl"), "viewStyle": "v2", "status": "published", "programLevel": old.get("programLevel", "undergraduate"), "department": old.get("department", "computing"),
                        "modules": [keep(name, topics=topics) for name, topics in modules.items()]}
                if current_course:
                    body["_id"] = current_course["_id"]
                course = api.bytexl_courses_save(body)
                activity("Verifying the saved course")
                saved = api.bytexl_courses_get(course["_id"])
                require(len(saved["modules"])==len(modules),"Course readback mismatch")
                if owner and not current_course:
                    require(creator_of(saved) in mine, "Course ownership readback mismatch")
                activity("Course verified", advance=1)
                ledger.update(courseId=course["_id"], course=course_hash)
                note("course", title, "updated" if current_course else "created", "Chapters, lessons or tests changed" if current_course else "New course page", advance=0)
                progress.append("Course created: "+course["_id"])
    finally:
        if not dry:
            counts = {}
            for item in report:
                counts[item["action"]] = counts.get(item["action"], 0) + 1
            sync_ledger.save(title, ledger, counts, by=actor)
            if hasattr(api, "clear_list_cache"):
                api.clear_list_cache()  # what was just written must be visible to the next check
    return report
