"""Plan the tests and the course builder page for a course that is already on ByteXL.

Questions are matched to lessons by their taxonomy: a question's topic is the course and its sub-topic is a lesson or a unit.
The plan is shown first; building it goes through the same sync that the Template ZIP uses.
"""
import asyncio
import io
import json
import re
import threading
import zipfile
from collections import Counter
from pathlib import Path
from queue import Queue

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

import course_add
import course_package
import studio

router = APIRouter(prefix="/studio/api/plan")
_busy = set()
_lock = threading.Lock()
LESSON_MATCH = 0.85      # sub-topic against a lesson or unit title
COURSE_MATCH = 0.72      # topic against the course title


class Settings(BaseModel):
    topic: str = ""            # taxonomy topic to draw from; empty means the one that matches the course title
    prefix: str = ""           # test names start with this; empty means the course title
    quiz: int = 10             # MCQs per lesson quiz
    lab: int = 2               # coding questions per lesson lab
    assessMcq: int = 15        # MCQs per unit assessment
    assessCoding: int = 1      # coding questions per unit assessment
    quizMinutes: int = 10
    labMinutes: int = 30
    assessMinutes: int = 30
    exclude: list[str] = []    # test titles left out of the build
    course: bool = True        # build the course page too


def words(value):
    return " ".join(re.sub(r"[^0-9a-z]+", " ", str(value or "").casefold()).split())


def listed(value):
    if isinstance(value, str):
        value = [value]
    return [str(x) for x in (value or [])]


def set_of(tags):
    found = re.search(r"set\s*(\d)", " ".join(listed(tags)).casefold())
    return int(found.group(1)) if found else 0


def pool(m, course_title, wanted):
    """The published questions that could belong to this course, slim. One pass over the whole question list, kept a few minutes."""
    wanted = frozenset(wanted)
    memo = {}

    def near(a, b):
        key = (a, b)
        if key not in memo:
            memo[key] = m.similarity(a, b)
        return memo[key]

    def build():
        kept, count = [], Counter()
        for q in m.bytexl_stream_items("/api/questions?status=published&summaryScreen=true"):
            count[q.get("title")] += 1
            topics, subs = listed(q.get("topics")), listed(q.get("subTopics"))
            if q.get("type") not in ("multipleChoice", "coding"):
                continue
            if any(near(words(t), course_title) >= COURSE_MATCH for t in topics) or any(near(words(s), w) >= LESSON_MATCH for s in subs for w in wanted):
                kept.append(dict(_id=q.get("_id"), title=q.get("title"), type=q.get("type"), set=set_of(q.get("tags")),
                                 topics=[words(t) for t in topics], subs=[words(s) for s in subs]))
        return kept, {t for t, n in count.items() if n > 1}
    return m.cached_list(("plan-pool", course_title, wanted), build)


def natural(m, items):
    return sorted(items, key=lambda q: m.natural_sort_key(q["title"]))


def make(m, content, settings):
    """The plan: per lesson a quiz and a lab, per unit a Set 2 assessment, and what is missing."""
    title = content.get("title") or ""
    sections = content.get("contentSections") or []
    wanted = {words(s.get("title")) for s in sections} | {words(p.get("title")) for s in sections for p in s.get("contentPages") or []}
    questions, dupes = pool(m, words(title), wanted)
    topics = Counter(t for q in questions for t in set(q["topics"]))
    chosen = words(settings.topic) or next((t for t, _ in topics.most_common() if m.similarity(t, words(title)) >= COURSE_MATCH), "")
    inside = [q for q in questions if not chosen or chosen in q["topics"]]
    prefix = settings.prefix.strip() or title
    have = {words(t.get("title")) for t in m.published_tests_cached()}
    tests, gaps, skipped = [], [], sorted({q["title"] for q in inside if q["title"] in dupes})
    usable = [q for q in inside if q["title"] not in dupes]

    def matching(name, **filters):
        key = words(name)
        return [q for q in usable if any(m.similarity(s, key) >= LESSON_MATCH for s in q["subs"]) and all(q[k] == v for k, v in filters.items())]

    def add(kind, name, label, rows, size, minutes, unit, lesson=""):
        rows = [q["title"] for q in natural(m, rows)][:max(0, size)]
        if not rows:
            gaps.append(dict(unit=unit, lesson=lesson, kind=kind, why=f"No {label} found for this {'lesson' if lesson else 'unit'} in the taxonomy."))
            return
        if any(t["title"] == name for t in tests):
            name = f"{name} ({unit})"
        tests.append(dict(title=name, kind=kind, destination="Assessment" if kind == "assessment" else "Course", minutes=minutes, questions=rows,
                          unit=unit, lesson=lesson, exists=words(name) in have, left_out=name in settings.exclude))

    units = []
    for section in sections:
        unit = section.get("title") or ""
        lessons, unit_rows = [], []
        for page in section.get("contentPages") or []:
            lesson = page.get("title") or ""
            mcq, cod = matching(lesson, type="multipleChoice", set=1), matching(lesson, type="coding", set=1)
            unit_rows += matching(lesson, set=2)
            add("quiz", f"{prefix} - Quiz - {lesson}", "Set 1 MCQs", mcq, settings.quiz, settings.quizMinutes, unit, lesson)
            add("lab", f"{prefix} - Lab - {lesson}", "Set 1 coding questions", cod, settings.lab, settings.labMinutes, unit, lesson)
            lessons.append(dict(id=page.get("_id"), title=lesson, mcq=len(mcq), coding=len(cod)))
        unit_rows += matching(unit, set=2)
        seen, rows = set(), []
        for q in unit_rows:
            if q["title"] not in seen:
                seen.add(q["title"])
                rows.append(q)
        mcq2 = [q for q in rows if q["type"] == "multipleChoice"][:max(0, settings.assessMcq)]
        cod2 = [q for q in rows if q["type"] == "coding"][:max(0, settings.assessCoding)]
        add("assessment", f"{prefix} - {unit} - Set 2", "Set 2 questions", natural(m, mcq2) + natural(m, cod2), len(mcq2) + len(cod2), settings.assessMinutes, unit)
        units.append(dict(id=section.get("_id"), title=unit, lessons=lessons))
    course_exists = words(title) in {words(c.get("title")) for c in m.courses_cached()}
    return dict(course=title, topic=chosen, topics=[dict(slug=t, count=n) for t, n in topics.most_common(6)], units=units, tests=tests, gaps=gaps,
                duplicates=skipped, courseExists=course_exists,
                totals=dict(tests=len(tests), new=sum(1 for t in tests if not t["exists"]), questions=sum(len(t["questions"]) for t in tests)))


def package(m, content, plan, settings):
    """The plan written as the Template ZIP's workbook: the outline with its quizzes and labs, and the tests."""
    from openpyxl import load_workbook
    with zipfile.ZipFile(Path(__file__).parent / "packages" / "full.zip") as z:
        book = load_workbook(io.BytesIO(z.read("course.xlsx")))
    for row in book["Setup"].iter_rows(min_row=2):
        if row[0].value == "courseTitle":
            row[1].value = plan["course"]
        if row[0].value == "testPrefix":
            row[1].value = settings.prefix.strip() or plan["course"]
        if row[0].value == "buildCourse":
            row[1].value = "TRUE" if settings.course else "FALSE"
    for name in ("Taxonomy", "MCQs", "Coding", "Tests", "Course outline"):
        sheet = book[name]
        if sheet.max_row > 1:
            sheet.delete_rows(2, sheet.max_row)
    picked = [t for t in plan["tests"] if not t["left_out"]]
    for t in picked:
        for q in t["questions"]:
            book["Tests"].append([t["title"], t["lesson"] or None, t["destination"], t["minutes"], q])
    outline = book["Course outline"]
    for s in content.get("contentSections") or []:
        unit = s.get("title") or ""
        for p in s.get("contentPages") or []:
            outline.append([unit, unit, unit, p.get("title"), None, None])
        for t in picked:
            if t["unit"] == unit and t["kind"] in ("quiz", "lab"):
                outline.append([unit, unit, unit, None, None, t["title"]])
    out = io.BytesIO()
    book.save(out)
    wrapped = io.BytesIO()
    with zipfile.ZipFile(wrapped, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("course.xlsx", out.getvalue())
    return wrapped.getvalue()


def opened(user, reading_id):
    m = course_add.platform()
    content = m.fetch_content(reading_id)
    course_add.check_owner(m, user, content)
    return m, content


@router.post("/{reading_id}")
def show(reading_id: str, settings: Settings, user=Depends(studio.who)):
    m, content = opened(user, reading_id)
    return make(m, content, settings)


@router.post("/{reading_id}/build")
def build(reading_id: str, settings: Settings, user=Depends(studio.who)):
    m, content = opened(user, reading_id)
    plan = make(m, content, settings)
    if not [t for t in plan["tests"] if not t["left_out"]] and not settings.course:
        raise HTTPException(400, "Nothing is selected to build.")
    raw = package(m, content, plan, settings)
    with _lock:
        if reading_id in _busy:
            raise HTTPException(409, "This course is already being built. Wait for that to finish.")
        _busy.add(reading_id)
    events, author = Queue(), str(course_add.lead_of(user).get("bytexlId") or "")

    def work():
        state = dict(done=0, total=0, current="Checking the plan")
        counter = threading.Lock()

        def progress(message, advance=0, planned=None):
            with counter:
                state["current"] = message
                state["done"] += advance
                if planned is not None:
                    state["total"] = planned
                events.put(dict(kind="activity", message=message, done=state["done"], total=state["total"]))

        tokens = (course_package.reporter.set(progress), course_package.item_reporter.set(lambda item: events.put(dict(kind="item", **item))),
                  course_package.tick_reporter.set(lambda event: events.put(event)))
        report, completed = [], []
        try:
            if author and hasattr(m, "author_override"):
                m.author_override.set(author)
            progress(state["current"])
            asyncio.run(course_package.run(m, raw, reading_id, completed, ["tests", "course"], m.package_uploader(), report=report, actor=user["email"], author_id=author))
            summary = {}
            for item in report:
                row = summary.setdefault(item["stage"], {})
                row[item["action"]] = row.get(item["action"], 0) + 1
            events.put(dict(kind="success", report=report, summary=summary, completed=completed))
        except Exception as exc:
            events.put(dict(kind="error", message=state["current"], reason=str(getattr(exc, "detail", exc)), report=report))
        finally:
            course_package.reporter.reset(tokens[0])
            course_package.item_reporter.reset(tokens[1])
            course_package.tick_reporter.reset(tokens[2])
            with _lock:
                _busy.discard(reading_id)
            course_package.release_memory()
            events.put(None)

    threading.Thread(target=work, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson", headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})
