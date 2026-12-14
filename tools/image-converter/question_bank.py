"""Bulk question upload that is not tied to a course.

One Excel workbook carries the questions: a ``MCQs`` sheet and/or a ``Coding`` sheet, laid out
exactly like the course workbook so the same columns work in both places. Subject, topic and
sub-topic are checked against the ByteXL taxonomy before anything is written.
"""
import io
import calendar
import json
import posixpath
import re
import zipfile
from pathlib import PurePosixPath
import threading
import time
from collections import Counter
from queue import Queue

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from fastapi.responses import StreamingResponse
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

import course_workbook
import studio

SHEETS = (("MCQs", "multipleChoice", "mcq"), ("Coding", "coding", "coding"))
MAX_BYTES = 100_000_000
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
IMAGE_REF = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)(\))")
router = APIRouter(prefix="/studio/api/qbank")
_api = {"m": None}


def configure(module):
    """server.py hands over itself so this file can use its ByteXL helpers without a circular import."""
    _api["m"] = module


_tree = {"at": 0.0, "data": None}
_tree_lock = threading.Lock()


def taxonomy_tree(force=False):
    """The platform's own subject > topic > sub-topic list, as {subject: {topic: [subtopic, ...]}} (titles are the slugs)."""
    with _tree_lock:
        if _tree["data"] and not force and time.time() - _tree["at"] < 600:
            return _tree["data"]
        raw = _api["m"].bytexl_get("/api/metadata?curriculumScope=nonCurriculum")
        if not isinstance(raw, dict):
            raise ValueError("ByteXL did not return its taxonomy.")
        tree = {s["title"]: {} for s in raw.get("subjects", [])}
        topic_ids = {}
        for topic in raw.get("topics", []):
            owner = (topic.get("properties", {}).get("subject") or {}).get("title")
            if owner in tree:
                tree[owner].setdefault(topic["title"], [])
                topic_ids[topic["_id"]] = (owner, topic["title"])
        for sub in raw.get("subTopics", []):
            props = sub.get("properties", {})
            found = topic_ids.get((props.get("topic") or {}).get("_id"))
            if found and sub["title"] not in tree[found[0]][found[1]]:
                tree[found[0]][found[1]].append(sub["title"])
        _tree.update(at=time.time(), data=tree)
        return tree


def check_taxonomy(q, tree):
    """Problems with a question's subjects / topics / subTopics against the platform list."""
    problems = []
    subjects = q["subjects"]
    for s in subjects:
        if s not in tree:
            problems.append(f"Subject '{s}' is not on ByteXL.")
    known = [s for s in subjects if s in tree]
    for t in q["topics"]:
        if known and not any(t in tree[s] for s in known):
            problems.append(f"Topic '{t}' is not under {', '.join(known)} on ByteXL.")
    topics = [(s, t) for s in known for t in q["topics"] if t in tree[s]]
    for sub in q["subTopics"]:
        if topics and not any(sub in tree[s][t] for s, t in topics):
            problems.append(f"Sub-topic '{sub}' is not under {', '.join(sorted({t for _, t in topics}))} on ByteXL.")
    return problems


def sheet_rows(book, name):
    sheet = book[name]
    iterator = sheet.iter_rows(values_only=True)
    headers = [course_workbook.text(v) for v in next(iterator, ())]
    named = [h for h in headers if h]
    if len(named) != len(set(named)):
        raise ValueError(f"The {name} sheet has duplicate column names.")
    required = ["title", "description", "subjects", "topics", "subTopics"] + (["answer"] if name == "MCQs" else [])
    missing = [h for h in required if h not in headers]
    if missing:
        raise ValueError(f"The {name} sheet is missing columns: {', '.join(missing)}. Start from the template.")
    for number, cells in enumerate(iterator, 2):
        if any(v is not None and str(v).strip() for v in cells):
            yield number, {k: v for k, v in zip(headers, cells) if k}


def unpack(raw):
    """A plain .xlsx, or a ZIP holding one .xlsx plus the pictures it refers to. Returns (xlsx bytes, {path: bytes})."""
    if len(raw) > MAX_BYTES:
        raise ValueError("That file is larger than 100 MB.")
    try:
        archive = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile as exc:
        raise ValueError("That file cannot be opened. Upload an .xlsx workbook or a ZIP with one.") from exc
    names = archive.namelist()
    if "[Content_Types].xml" in names:
        return raw, {}
    files = [i for i in archive.infolist() if not i.is_dir() and not i.filename.startswith("__MACOSX/")
             and not PurePosixPath(i.filename).name.startswith(("._", "~$"))]
    if sum(i.file_size for i in archive.infolist()) > 300_000_000:
        raise ValueError("The ZIP expands to more than 300 MB.")
    books = [i for i in files if i.filename.lower().endswith(".xlsx")]
    if len(books) != 1:
        raise ValueError("The ZIP needs exactly one .xlsx workbook." if books else "No .xlsx workbook found in the ZIP.")
    images = {i.filename: archive.read(i) for i in files if PurePosixPath(i.filename).suffix.lower() in IMAGE_TYPES}
    return archive.read(books[0]), images


def find_image(name, images):
    """Match a Markdown image path to a file in the ZIP: exact, then ending with it, then by file name."""
    target = posixpath.normpath(name.strip().split("?")[0]).lstrip("./").lower()
    for key in images:
        if key.lower() == target:
            return key
    for key in images:
        if key.lower().endswith("/" + target):
            return key
    hits = [k for k in images if PurePosixPath(k).name.lower() == PurePosixPath(target).name]
    return hits[0] if len(hits) == 1 else None


def texts(q):
    out = [q.get("description", ""), q.get("explanation", "")]
    out += (q.get("multipleChoiceOptions") or {}).get("options", [])
    return out


def attach_images(questions, url_for):
    def swap(text):
        return IMAGE_REF.sub(lambda m: m.group(0) if re.match(r"https?://", m.group(2)) else m.group(1) + url_for(m.group(2)) + m.group(3), text or "")
    for q in questions:
        q["description"], q["explanation"] = swap(q.get("description")), swap(q.get("explanation"))
        if q.get("multipleChoiceOptions"):
            q["multipleChoiceOptions"]["options"] = [swap(o) for o in q["multipleChoiceOptions"]["options"]]


def parse_workbook(raw, tree):
    """(questions, report, images the questions use). Nothing here touches ByteXL."""
    raw, images = unpack(raw)
    needed = {}
    try:
        book = load_workbook(io.BytesIO(raw), read_only=True, data_only=False)
    except Exception as exc:
        raise ValueError("That file cannot be opened. Upload an .xlsx workbook.") from exc
    questions, report, seen = [], [], {}
    found = [s for s in SHEETS if s[0] in book.sheetnames]
    if not found:
        raise ValueError("The workbook needs a sheet named MCQs or Coding. Start from the template.")
    for name, kind, label in found:
        for number, row in sheet_rows(book, name):
            item = dict(file=name, row=number, folder=name, title=course_workbook.text(row.get("title")) or f"Row {number}",
                        kind=label, difficulty=course_workbook.text(row.get("difficulty")).lower(), problems=[])
            try:
                if any(isinstance(v, str) and v.startswith("=") for v in row.values()):
                    raise ValueError("Enter values, not formulas")
                q = course_workbook.question(row, kind)
                item["problems"] += check_taxonomy(q, tree)
                if q["title"] in seen:
                    item["problems"].append(f"The title is already used in {seen[q['title']]}.")
                seen.setdefault(q["title"], f"{name} row {number}")
                for text in texts(q):
                    for _, ref, _ in IMAGE_REF.findall(text or ""):
                        if re.match(r"https?://", ref):
                            continue
                        found = find_image(ref, images)
                        if found:
                            needed[found] = images[found]
                        else:
                            item["problems"].append(f"Image not found in the ZIP: {ref}")
                if not item["problems"]:
                    questions.append(q)
            except (ValueError, TypeError) as exc:
                item["problems"].append(str(exc))
            report.append(item)
    return questions, report, needed


def summarise(questions, report, existing):
    wanted = {q["title"] for q in questions}
    on = {t for t in wanted if t in existing}
    return dict(files=len(report), valid=len(questions), invalid=len([r for r in report if r["problems"]]),
                newQuestions=len(wanted - on), existing=len(on),
                mcq=len([r for r in report if r["kind"] == "mcq"]), coding=len([r for r in report if r["kind"] == "coding"]),
                items=[dict(r, status="error" if r["problems"] else ("exists" if r["title"] in on else "new")) for r in report])


def existing_titles(questions):
    return {q.get("title") for q in _api["m"].published_questions_named({q["title"] for q in questions})}


def template(kind, tree):
    """The course workbook's own MCQs or Coding sheet, with the platform taxonomy as drop-down lists."""
    import zipfile
    from pathlib import Path
    with zipfile.ZipFile(Path(__file__).parent / "packages" / "questions.zip") as z:
        book = load_workbook(io.BytesIO(z.read("course.xlsx")))
    keep = "MCQs" if kind == "mcq" else "Coding"
    for name in list(book.sheetnames):
        if name != keep:
            del book[name]
    sheet = book[keep]
    headers = [c.value for c in sheet[1]]
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            if headers[cell.column - 1] in ("subjects", "topics", "subTopics"):
                cell.value = None
    ref = book.create_sheet("Platform taxonomy")
    subjects = sorted(tree)
    topics = sorted({t for s in tree.values() for t in s})
    subs = sorted({x for s in tree.values() for t in s.values() for x in t})
    ref.append(["subject", "topic", "subtopic", "", "subject list", "topic list", "subtopic list"])
    tuples = [(s, t, x) for s in subjects for t in sorted(tree[s]) for x in (tree[s][t] or [""])]
    for i in range(max(len(tuples), len(topics), len(subs), len(subjects))):
        ref.append(list(tuples[i] if i < len(tuples) else ("", "", "")) + [""] +
                   [subjects[i] if i < len(subjects) else "", topics[i] if i < len(topics) else "", subs[i] if i < len(subs) else ""])
    ends = {"subjects": ("E", len(subjects)), "topics": ("F", len(topics)), "subTopics": ("G", len(subs))}
    for key, (col, n) in ends.items():
        if key in headers and n:
            letter = sheet.cell(1, headers.index(key) + 1).column_letter
            check = DataValidation(type="list", formula1=f"='Platform taxonomy'!${col}$2:${col}${n + 1}", allow_blank=True, showErrorMessage=False)
            sheet.add_data_validation(check)
            check.add(f"{letter}2:{letter}2000")
    sheet.freeze_panes = "A2"
    out = io.BytesIO()
    book.save(out)
    return out.getvalue()


def month_key(raw):
    return str(raw or "")[:7]


def analytics_summary(snapshot):
    """Question-bank numbers only, reduced from the cached fact table."""
    d, c = snapshot["dims"], snapshot["cols"]
    live = [i for i, st in enumerate(c["st"]) if st == 0]
    types = Counter(d["types"][c["ty"][i]] for i in live)
    diff = Counter(d["difficulties"][c["df"][i]] for i in live)
    subj = Counter(d["subjects"][c["su"][i]] for i in live)
    months = Counter(d["months"][c["cm"][i]] for i in live)
    explained = sum(c["ex"][i] for i in live)
    recent = sorted(months)[-12:]
    return dict(total=len(live), archived=snapshot.get("counts", {}).get("archived", 0),
                mcq=types.get("multipleChoice", 0), coding=types.get("coding", 0), descriptive=types.get("descriptive", 0),
                difficulty=[dict(label=k, value=diff.get(k, 0)) for k in ("easy", "medium", "hard", "unspecified")],
                subjects=[dict(label=k, value=v) for k, v in subj.most_common(12)], subjectCount=len(subj),
                months=[dict(label=m, value=months[m]) for m in recent],
                explained=explained, generatedAt=snapshot.get("generatedAt"), cached=snapshot.get("cached"), ageSeconds=snapshot.get("ageSeconds", 0))


@router.get("/taxonomy")
def taxonomy(user=Depends(studio.who)):
    tree = taxonomy_tree()
    return dict(subjects=[dict(title=s, topics=[dict(title=t, subTopics=sorted(subs)) for t, subs in sorted(topics.items())])
                          for s, topics in sorted(tree.items())])


@router.get("/template/{kind}")
def get_template(kind: str, user=Depends(studio.who)):
    if kind not in ("mcq", "coding"):
        raise HTTPException(404, "Unknown template")
    try:
        data = template(kind, taxonomy_tree())
    except ValueError as exc:
        raise HTTPException(502, str(exc))
    return Response(data, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="{kind}-questions-template.xlsx"'})


_stat = {"summary": None, "at": 0.0, "running": False, "started": 0.0, "error": ""}
_stat_lock = threading.Lock()
STALE = 3600
SAVED = "cache/qbank-summary.json"


def _save(summary):
    """Keep the finished numbers in the review store so a restart or deploy does not lose them (the full read takes minutes)."""
    try:
        import review_store
        review_store.store().put(SAVED, json.dumps(summary, separators=(",", ":")).encode(), "Question bank numbers")
    except Exception:
        pass


def _saved():
    try:
        import review_store
        raw = review_store.store().get(SAVED)
        summary = json.loads(raw) if raw else None
        if summary and "total" in summary:
            try:
                at = float(calendar.timegm(time.strptime(summary["generatedAt"], "%Y-%m-%dT%H:%M:%SZ")))
            except (KeyError, TypeError, ValueError):
                at = 0.0
            return summary, at
    except Exception:
        pass
    return None, 0.0


def _build():
    import analytics as engine
    try:
        snap = engine.load_snapshot(_api["m"].bytexl_stream_large, force=True)
        summary = analytics_summary(snap)
        with _stat_lock:
            _stat.update(summary=summary, at=time.time(), error="")
        _save(summary)
    except Exception as exc:
        with _stat_lock:
            _stat["error"] = "Could not read the question bank from ByteXL. " + str(getattr(exc, "detail", exc))
    finally:
        with _stat_lock:
            _stat["running"] = False


def _from_disk():
    import analytics as engine
    try:
        snap = json.loads(engine.SNAPSHOT_PATH.read_text(encoding="utf-8"))
        if snap.get("schemaVersion") == engine.SNAPSHOT_SCHEMA_VERSION:
            return analytics_summary(snap), engine.SNAPSHOT_PATH.stat().st_mtime
    except (OSError, ValueError, KeyError):
        pass
    return None, 0.0


@router.get("/analytics")
def analytics(refresh: bool = False, user=Depends(studio.who)):
    """Answers at once from the last numbers and refreshes them in the background (the full read takes minutes)."""
    with _stat_lock:
        if _stat["summary"] is None and not _stat["running"]:
            summary, at = _from_disk()
            if not summary:
                summary, at = _saved()
            if summary:
                _stat.update(summary=summary, at=at)
        if not _stat["running"] and (refresh or _stat["summary"] is None or time.time() - _stat["at"] > STALE):
            _stat.update(running=True, started=time.time(), error="")
            threading.Thread(target=_build, daemon=True).start()
        out = dict(_stat["summary"] or {}, building=_stat["running"], elapsed=int(time.time() - _stat["started"]) if _stat["running"] else 0,
                   ready=_stat["summary"] is not None, error=_stat["error"])
        if _stat["summary"]:
            out["ageSeconds"] = int(time.time() - _stat["at"])
        return out


@router.post("/check")
def check(file: UploadFile = File(...), user=Depends(studio.who)):
    raw = file.file.read()
    try:
        questions, report, _ = parse_workbook(raw, taxonomy_tree())
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    try:
        existing = existing_titles(questions) if questions else set()
        note = ""
    except Exception as exc:
        existing, note = set(), "Could not compare with ByteXL yet: " + str(getattr(exc, "detail", exc))
    return dict(summarise(questions, report, existing), note=note)


@router.post("/upload")
async def upload(file: UploadFile = File(...), update: bool = Form(False), user=Depends(studio.who)):
    raw = await file.read()
    events = Queue()
    api = _api["m"]

    def work():
        put = events.put
        try:
            put(dict(kind="stage", id="read", state="active"))
            tree = taxonomy_tree()
            put(dict(kind="stage", id="read", state="done"))
            put(dict(kind="stage", id="taxonomy", state="active"))
            questions, report, images = parse_workbook(raw, tree)
            bad = [r for r in report if r["problems"]]
            if bad:
                put(dict(kind="error", reason=f"{len(bad)} question(s) have problems. Fix them and check the workbook again."))
                return
            if not questions:
                put(dict(kind="error", reason="There are no questions to upload."))
                return
            put(dict(kind="stage", id="taxonomy", state="done"))
            put(dict(kind="stage", id="compare", state="active"))
            existing = existing_titles(questions)
            todo = [q for q in questions if update or q["title"] not in existing]
            skipped = len(questions) - len(todo)
            put(dict(kind="stage", id="compare", state="done"))
            put(dict(kind="stage", id="upload", state="active"))
            if images:
                import course_package
                from pathlib import PurePosixPath as P
                put(dict(kind="tally", resource="images", total=len(images)))
                lookup = {}

                def send(item):
                    path, data = item
                    name = P(path).name
                    if name.lower().endswith(".svg"):
                        png = api.svg_to_png(data)
                        if png:
                            data, name = png, name[:-4] + "-svg.png"
                    put(dict(kind="step", message=name))
                    url = api.upload_to_s3(name, data, "question-bank")
                    put(dict(kind="tick", resource="images", label=name, state="done"))
                    return path, url

                lookup.update(course_package.pmap(send, list(images.items())))
                attach_images(questions, lambda ref: lookup[find_image(ref, lookup)])
                todo = [q for q in questions if update or q["title"] not in existing]
            put(dict(kind="tally", resource="questions", total=len(questions)))
            for q in questions:
                if q not in todo:
                    put(dict(kind="tick", resource="questions", label=q["title"], state="done"))
            created = updated = failed = 0
            problems = []
            for start in range(0, len(todo), 25):
                batch = todo[start:start + 25]
                saved = api.upsert_assessment_questions(batch)
                for index, q in enumerate(batch):
                    result = saved[index] if index < len(saved) else {}
                    if isinstance(result, dict) and result.get("_id"):
                        if q["title"] in existing:
                            updated += 1
                        else:
                            created += 1
                        put(dict(kind="tick", resource="questions", label=q["title"], state="done"))
                    else:
                        failed += 1
                        message = (result.get("message") or result.get("error") or str(result.get("errors") or "ByteXL rejected it")) if isinstance(result, dict) else "ByteXL rejected it"
                        problems.append(dict(title=q["title"], reason=str(message)[:300]))
                        put(dict(kind="tick", resource="questions", label=q["title"], state="fail"))
            put(dict(kind="stage", id="upload", state="done" if not failed else "fail"))
            api.clear_list_cache()
            put(dict(kind="result", created=created, updated=updated, skipped=skipped, failed=failed, problems=problems))
        except Exception as exc:
            put(dict(kind="error", reason=str(getattr(exc, "detail", exc))))
        finally:
            events.put(None)

    threading.Thread(target=work, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})
