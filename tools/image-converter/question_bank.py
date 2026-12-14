"""Bulk question upload that is not tied to a course.

Two kinds of ZIP are accepted:

* Coding questions: one Markdown file per question (title, pattern, difficulty, Description,
  Input Format, Output Format, Test Cases, Solution in Python and C). Folders become sub-topics.
* MCQs: a workbook (mcqs.xlsx, sheet "MCQs") plus any images the questions refer to.

Everything is parsed and validated here without touching ByteXL, so the page can show a full
plan before anything is written.
"""
import io
import json
import posixpath
import re
import zipfile
from pathlib import PurePosixPath

from openpyxl import Workbook, load_workbook

import course_workbook

MAX_ZIP = 100_000_000
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
MCQ_HEADERS = ["title", "description", "option1", "option2", "option3", "option4", "answer", "explanation",
               "difficulty", "subTopics", "tags", "bloomTaxonomy", "score", "companies"]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")[:60] or "general"


def clean_folder(name):
    """'12_Holes_and_External_Fragmentation' -> 'Holes and External Fragmentation'."""
    return re.sub(r"^\d+[\s._-]*", "", name).replace("_", " ").strip() or name


def safe_members(archive):
    names = [i for i in archive.infolist() if not i.is_dir() and not i.filename.startswith("__MACOSX/")
             and "/." not in "/" + i.filename and not PurePosixPath(i.filename).name.startswith("._")]
    if sum(i.file_size for i in archive.infolist()) > MAX_ZIP:
        raise ValueError("The ZIP expands to more than 100 MB.")
    return names


# ----------------------------------------------------------------------------- coding

def sections(text):
    """Split a Markdown file into {heading: body} on level-2 headings."""
    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.M)
    return {parts[i].strip(): parts[i + 1].strip("\n") for i in range(1, len(parts) - 1, 2)}


def fenced(block):
    match = re.search(r"```[^\n]*\n(.*?)\n?```", block, re.S)
    return match.group(1) if match else None


def parse_cases(block):
    cases = []
    for number, label, body in re.findall(r"^### Test Case (\d+)([^\n]*)\n(.*?)(?=^### Test Case |\Z)", block, re.S | re.M):
        parts = re.split(r"^\*\*(Input|Output|Explanation)\*\*\s*$", body, flags=re.M)
        found = {parts[i]: parts[i + 1].strip("\n") for i in range(1, len(parts) - 1, 2)}
        cases.append(dict(number=int(number), sample="sample" in label.lower(),
                          input=fenced(found.get("Input", "")), output=fenced(found.get("Output", "")),
                          explanation=found.get("Explanation", "").strip()))
    return cases


def parse_coding_file(path, text, subject, topic, allowed=None, chosen=""):
    """One Markdown file -> (question payload, problems)."""
    problems = []
    title_match = re.match(r"#\s+(.+)", text.strip())
    title = title_match.group(1).strip() if title_match else ""
    if not title:
        problems.append("The first line must be '# Question title'.")
    meta = dict(re.findall(r"^- (\w+):\s*(.+)$", text.split("\n## ", 1)[0], re.M))
    body = sections(text)
    for needed in ("Description", "Input Format", "Output Format", "Test Cases"):
        if needed not in body:
            problems.append(f"Missing the '## {needed}' section.")
    cases = parse_cases(body.get("Test Cases", ""))
    if not cases:
        problems.append("No '### Test Case N' blocks found.")
    for case in cases:
        if case["input"] is None or case["output"] is None:
            problems.append(f"Test case {case['number']} needs both an Input and an Output code block.")
    solution = body.get("Solution", "")
    code = {}
    for language, block in re.findall(r"^### (Python|C\+\+|C|Java|JavaScript)\s*\n(.*?)(?=^### |\Z)", solution, re.S | re.M):
        source = fenced(block)
        if source:
            code[{"Python": "python", "C": "c", "C++": "cpp", "Java": "java", "JavaScript": "javascript"}[language]] = source
    if not code:
        problems.append("No solution code found under '## Solution' (### Python, ### C ...).")
    difficulty = (meta.get("difficulty") or "medium").strip().lower()
    if difficulty not in ("easy", "medium", "hard"):
        problems.append(f"difficulty must be Easy, Medium or Hard, not '{meta.get('difficulty')}'.")
        difficulty = "medium"
    folder = PurePosixPath(path).parent.name
    subtopic = slug(clean_folder(folder)) if folder else ""
    if allowed is not None:
        # Sub-topics come from the platform: the folder name when it matches one, else the one picked on the page.
        if subtopic not in allowed:
            subtopic = chosen
            if not subtopic:
                problems.append(f"No sub-topic called '{slug(clean_folder(folder))}' under this topic on ByteXL. Pick a sub-topic on the page.")
    description = "\n\n".join(part for part in (
        body.get("Description", ""), "## Input Format\n\n" + body.get("Input Format", ""),
        "## Output Format\n\n" + body.get("Output Format", "")) if part.strip())
    preface = re.split(r"^### ", solution, maxsplit=1, flags=re.M)[0].strip()
    if problems:
        return dict(title=title, folder=clean_folder(folder), difficulty=difficulty, cases=len(cases), languages=list(code)), problems
    row = dict(title=title, description=description, explanation=preface, subjects=subject, topics=topic,
               subTopics=subtopic, tags=meta.get("pattern", ""), difficulty=difficulty, language="python")
    for number, case in enumerate(cases, 1):
        row[f"testcase{number}_input"] = case["input"]
        row[f"testcase{number}_output"] = case["output"]
        if case["explanation"]:
            row[f"testcase{number}_explanation"] = case["explanation"]
    question = course_workbook.question(row, "coding")
    languages = list(code)
    options = question["codeOptions"]
    options.update(supportedLanguages=languages, preloads={l: "" for l in languages}, codeSolutions=code)
    for index, case in enumerate(options["testCases"]):
        case["visibility"] = "public" if cases[index]["sample"] or (index == 0) else "private"
    if meta.get("pattern"):
        question["tags"] = [meta["pattern"].strip()]
    question["_meta"] = dict(folder=clean_folder(folder), subtopic=subtopic)
    return question, []


def parse_coding_zip(raw, subject, topic, allowed=None, chosen=""):
    """Return (questions, report). report has one row per file; questions only holds the valid ones."""
    subject, topic = slug(subject), slug(topic)
    questions, report, seen = [], [], {}
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        members = [m for m in safe_members(archive) if m.filename.lower().endswith(".md")]
        if not members:
            raise ValueError("No Markdown (.md) question files found in the ZIP.")
        for member in sorted(members, key=lambda m: m.filename):
            text = archive.read(member).decode("utf-8", "replace")
            result, problems = parse_coding_file(member.filename, text, subject, topic, allowed, chosen)
            if not problems and result["title"] in seen:
                problems = [f"Same title as {seen[result['title']]}."]
            if problems:
                report.append(dict(file=member.filename, title=result.get("title", ""), folder=result.get("folder", ""),
                                   difficulty=result.get("difficulty", ""), problems=problems))
                continue
            seen[result["title"]] = member.filename
            meta = result.pop("_meta")
            result["_file"] = member.filename
            questions.append(result)
            report.append(dict(file=member.filename, title=result["title"], folder=meta["folder"], difficulty=result["difficulty"],
                               cases=len(result["codeOptions"]["testCases"]), languages=result["codeOptions"]["supportedLanguages"], problems=[]))
    return questions, report


# ----------------------------------------------------------------------------- MCQs

def mcq_template():
    book = Workbook()
    sheet = book.active
    sheet.title = "MCQs"
    sheet.append(MCQ_HEADERS)
    sheet.append(["Which scheduler picks the shortest job first?", "Read the figure:\n\n![Gantt chart](images/gantt.png)",
                  "FCFS", "SJF", "Round Robin", "Priority", "SJF", "SJF always runs the shortest burst next.",
                  "easy", "", "operating-systems", "apply", 1, ""])
    notes = book.create_sheet("Read me")
    for line in ("Put this workbook and an images folder in one ZIP.",
                 "Refer to an image in description, options or explanation as ![alt](images/name.png).",
                 "answer is 1, 2, 3, 4 or the exact option text.",
                 "Subject and topic are chosen on the page from the ByteXL taxonomy. subTopics can be left empty to use the sub-topic picked on the page, or name a sub-topic that exists under that topic.",
                 "tags and companies take comma-separated values."):
        notes.append([line])
    out = io.BytesIO()
    book.save(out)
    return out.getvalue()


def find_image(name, images):
    """Match a Markdown image path to a member of the ZIP: exact, then normalised, then by file name."""
    target = posixpath.normpath(name.strip().split("?")[0]).lstrip("./").lower()
    for key in images:
        if key.lower() == target:
            return key
    for key in images:
        if key.lower().endswith("/" + target):
            return key
    base = PurePosixPath(target).name
    hits = [key for key in images if PurePosixPath(key).name.lower() == base]
    return hits[0] if len(hits) == 1 else None


IMAGE_REF = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)(\))")
TEXT_FIELDS = ("description", "explanation", "option1", "option2", "option3", "option4")


def parse_mcq_zip(raw, subject, topic, subtopic, allowed=None):
    """Return (questions, report, images_needed). Image paths in the text are left as they are; the
    caller uploads the files listed in images_needed and rewrites the text."""
    subject, topic, subtopic = slug(subject), slug(topic), slug(subtopic) if subtopic else ""
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        members = safe_members(archive)
        books = [m for m in members if m.filename.lower().endswith(".xlsx") and not PurePosixPath(m.filename).name.startswith("~$")]
        if not books:
            raise ValueError("No Excel workbook (.xlsx) found in the ZIP. Download the template and put it in the ZIP.")
        if len(books) > 1:
            raise ValueError("More than one .xlsx file in the ZIP. Keep exactly one.")
        images = {m.filename: m for m in members if PurePosixPath(m.filename).suffix.lower() in IMAGE_TYPES}
        book = load_workbook(io.BytesIO(archive.read(books[0])), read_only=True, data_only=True)
        if "MCQs" not in book.sheetnames:
            raise ValueError("The workbook needs a sheet named MCQs.")
        iterator = book["MCQs"].iter_rows(values_only=True)
        headers = [course_workbook.text(v) for v in next(iterator, ())]
        missing = [h for h in ("title", "description", "option1", "option2", "option3", "option4", "answer") if h not in headers]
        if missing:
            raise ValueError("MCQs sheet is missing columns: " + ", ".join(missing) + ". Copy the headers from the template.")
        questions, report, needed, titles = [], [], {}, {}
        for number, cells in enumerate(iterator, 2):
            if not any(v is not None and str(v).strip() for v in cells):
                continue
            row = {key: value for key, value in zip(headers, cells) if key}
            row.setdefault("difficulty", "easy")
            row["subjects"] = subject  # chosen on the page, from the platform taxonomy
            row["topics"] = topic
            row["subTopics"] = course_workbook.text(row.get("subTopics")) or subtopic
            problems = []
            if allowed is not None:
                wanted_subs = [slug(v) for v in course_workbook.values(row["subTopics"])]
                if not wanted_subs:
                    problems.append("No sub-topic: pick one on the page or fill the subTopics column.")
                problems += [f"Sub-topic '{v}' is not under this topic on ByteXL." for v in wanted_subs if v not in allowed]
            try:
                for key, value in row.items():
                    if isinstance(value, str) and value.startswith("="):
                        raise ValueError(f"{key}: enter a value, not a formula")
                question = course_workbook.question(row, "multipleChoice")
            except (ValueError, TypeError) as exc:
                report.append(dict(file=f"row {number}", title=course_workbook.text(row.get("title")), problems=[str(exc)]))
                continue
            if question["title"] in titles:
                problems.append(f"Same title as row {titles[question['title']]}.")
            wanted = []
            for field in TEXT_FIELDS:
                value = row.get(field)
                for _, path, _ in IMAGE_REF.findall(str(value or "")):
                    if re.match(r"https?://", path):
                        continue
                    found = find_image(path, images)
                    if not found:
                        problems.append(f"Image not found in the ZIP: {path}")
                    else:
                        wanted.append(found)
            if problems:
                report.append(dict(file=f"row {number}", title=question["title"], problems=problems))
                continue
            titles[question["title"]] = number
            for found in wanted:
                needed[found] = images[found]
            question["_row"] = number
            question["_images"] = sorted(set(wanted))
            questions.append(question)
            report.append(dict(file=f"row {number}", title=question["title"], difficulty=question["difficulty"],
                               folder=question["subTopics"][0] if question["subTopics"] else "", images=len(set(wanted)), problems=[]))
        book.close()
        data = {name: archive.read(member) for name, member in needed.items()}
    return questions, report, data


def attach_images(questions, url_for):
    """Rewrite image references in each question to ByteXL URLs. url_for(zip_path) -> url."""
    def swap(text, wanted):
        def one(match):
            if re.match(r"https?://", match.group(2)):
                return match.group(0)
            return match.group(1) + url_for(match.group(2)) + match.group(3)
        return IMAGE_REF.sub(one, text)
    for question in questions:
        question["description"] = swap(question["description"], question["_images"])
        if question.get("explanation"):
            question["explanation"] = swap(question["explanation"], question["_images"])
        options = question["multipleChoiceOptions"]
        options["options"] = [swap(o, question["_images"]) for o in options["options"]]
    return questions


def public(question):
    """Payload for ByteXL: drop the bookkeeping keys."""
    return {k: v for k, v in question.items() if not k.startswith("_")}


def taxonomy_rows(questions):
    rows = {}
    for q in questions:
        for subject in q["subjects"]:
            for topic in q["topics"]:
                for sub in q["subTopics"] or [""]:
                    rows[(subject, topic, sub)] = dict(subject=subject, topic=topic, subtopic=sub)
    return list(rows.values())


# ----------------------------------------------------------------------------- endpoints

import threading
import time
from queue import Queue

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from fastapi.responses import StreamingResponse

import studio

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
        tree = {}
        names = {}
        for subject in raw.get("subjects", []):
            tree[subject["title"]] = {}
            names[subject["_id"]] = subject["title"]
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


def parse(kind, raw, subject, topic, subtopic):
    subject, topic, subtopic = (subject or "").strip(), (topic or "").strip(), (subtopic or "").strip()
    if not subject or not topic:
        raise ValueError("Choose a subject and a topic.")
    tree = taxonomy_tree()
    if subject not in tree:
        raise ValueError(f"Subject '{subject}' is not on ByteXL. Pick one from the list.")
    if topic not in tree[subject]:
        raise ValueError(f"Topic '{topic}' is not under {subject} on ByteXL. Pick one from the list.")
    allowed = set(tree[subject][topic])
    if subtopic and subtopic not in allowed:
        raise ValueError(f"Sub-topic '{subtopic}' is not under {topic} on ByteXL. Pick one from the list.")
    try:
        if kind == "coding":
            questions, report = parse_coding_zip(raw, subject, topic, allowed, subtopic)
            return questions, report, {}
        if kind == "mcq":
            return parse_mcq_zip(raw, subject, topic, subtopic, allowed)
    except zipfile.BadZipFile as exc:
        raise ValueError("That is not a valid ZIP file.") from exc
    raise ValueError("Unknown question type.")


def summarise(kind, questions, report, existing):
    wanted = {q["title"] for q in questions}
    on = {t for t in wanted if t in existing}
    return dict(kind=kind, files=len(report), valid=len(questions), invalid=len([r for r in report if r["problems"]]),
                newQuestions=len(wanted - on), existing=len(on), 
                items=[dict(r, status="error" if r["problems"] else ("exists" if r["title"] in on else "new")) for r in report])


def existing_titles(questions):
    api = _api["m"]
    return {q.get("title") for q in api.published_questions_named({q["title"] for q in questions})}


def form_fields(file, subject, topic, subtopic):
    return dict(subject=subject.strip(), topic=topic.strip(), subtopic=subtopic.strip())


@router.get("/taxonomy")
def taxonomy(user=Depends(studio.who)):
    tree = taxonomy_tree()
    return dict(subjects=[dict(title=s, topics=[dict(title=t, subTopics=sorted(subs)) for t, subs in sorted(topics.items())])
                          for s, topics in sorted(tree.items())])


@router.get("/template/mcq")
def template(user=Depends(studio.who)):
    return Response(mcq_template(), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": 'attachment; filename="mcq-template.xlsx"'})


@router.post("/{kind}/check")
def check(kind: str, file: UploadFile = File(...), subject: str = Form("tactical"), topic: str = Form(""), subtopic: str = Form(""),
          user=Depends(studio.who)):
    raw = file.file.read()
    try:
        questions, report, _ = parse(kind, raw, subject, topic, subtopic)
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    try:
        existing = existing_titles(questions) if questions else set()
        note = ""
    except Exception as exc:
        existing, note = set(), "Could not compare with ByteXL yet: " + str(getattr(exc, "detail", exc))
    return dict(summarise(kind, questions, report, existing), note=note)


@router.post("/{kind}/upload")
async def upload(kind: str, file: UploadFile = File(...), subject: str = Form("tactical"), topic: str = Form(""), subtopic: str = Form(""),
                 update: bool = Form(False), user=Depends(studio.who)):
    raw = await file.read()
    events = Queue()
    api = _api["m"]

    def work():
        put = events.put
        try:
            put(dict(kind="step", message="Reading the ZIP"))
            questions, report, images = parse(kind, raw, subject, topic, subtopic)
            bad = [r for r in report if r["problems"]]
            if bad:
                put(dict(kind="error", reason=f"{len(bad)} question(s) have problems. Fix them and check the ZIP again."))
                return
            if not questions:
                put(dict(kind="error", reason="There are no questions to upload."))
                return
            if images:
                import course_package
                put(dict(kind="tally", resource="images", total=len(images)))
                lookup = {}

                def send(item):
                    path, data = item
                    name = PurePosixPath(path).name
                    if name.lower().endswith(".svg"):
                        png = api.svg_to_png(data)
                        if png:
                            data, name = png, name[:-4] + "-svg.png"
                    put(dict(kind="tick", resource="images", label=name, state="start"))
                    try:
                        url = api.upload_to_s3(name, data, slug(subtopic or topic))
                    except Exception:
                        put(dict(kind="tick", resource="images", label=name, state="fail"))
                        raise
                    put(dict(kind="tick", resource="images", label=name, state="done"))
                    return path, url

                for path, url in course_package.pmap(send, list(images.items())):
                    lookup[path] = url

                def url_for(ref):
                    return lookup[find_image(ref, lookup)]
                attach_images(questions, url_for)
            put(dict(kind="step", message="Checking which questions are already on ByteXL"))
            existing = existing_titles(questions)
            todo = [q for q in questions if update or q["title"] not in existing]
            skipped = len(questions) - len(todo)
            put(dict(kind="tally", resource="questions", total=len(questions)))
            for q in questions:
                if q not in todo:
                    put(dict(kind="tick", resource="questions", label=q["title"], state="done"))
            created = updated = failed = 0
            problems = []
            for start in range(0, len(todo), 25):
                batch = todo[start:start + 25]
                put(dict(kind="step", message=f"Uploading questions {start + 1}-{start + len(batch)} of {len(todo)}"))
                saved = api.upsert_assessment_questions([public(q) for q in batch])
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
