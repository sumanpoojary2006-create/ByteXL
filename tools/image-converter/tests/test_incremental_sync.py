"""A content lead keeps updating one ZIP. Each upload must only do the difference and say so."""
import asyncio
import io
import itertools
import zipfile
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

from openpyxl import load_workbook
from starlette.datastructures import UploadFile

import server

TEMPLATE = Path(__file__).resolve().parents[1] / "packages" / "full.zip"


class Platform:
    """In-memory ByteXL."""
    def __init__(self):
        self.ids = itertools.count()
        self.product = {"_id": "sample", "title": "Sample", "contentSections": []}
        self.pages, self.questions, self.tests, self.courses = {}, {}, {}, {}
        self.writes = []

    def store(self, table, obj, kind):
        obj = {**obj, "_id": obj.get("_id") or str(next(self.ids))}
        table[obj["_id"]] = obj
        self.writes.append(kind)
        return obj

    def post(self, path, payload):
        if path.startswith("/api/metadata/bulk"):
            self.writes.append("taxonomy")
            return {}
        if path == "/api/questions/batch":
            return [self.store(self.questions, q, "question") for q in payload]
        assert path == "/api/tests"
        return self.store(self.tests, payload, "test")

    def patches(self):
        async def editor(payload):
            return {"embedUrl": "https://onecompiler.example/embed/python/sample"}
        stack = ExitStack()
        replacements = dict(
            get_upload_token=lambda: "fixture", get_bytexl_id=lambda: str(next(self.ids)),
            upload_to_s3=lambda name, *a: "https://media.example/" + name, create_onecompiler_workspace=editor,
            fetch_content=lambda _: self.product, save_content=lambda obj: obj,
            save_content_page=lambda obj: self.store(self.pages, obj, "page"),
            fetch_content_page=lambda key: dict(self.pages[key]),
            bytexl_post=self.post, published_test_items=lambda: list(self.tests.values()),
            published_question_items=lambda: list(self.questions.values()),
            published_tests_cached=lambda: list(self.tests.values()), courses_cached=lambda: list(self.courses.values()), clear_list_cache=lambda: None,
            published_questions_named=lambda titles: [q for q in self.questions.values() if q.get('title') in titles],
            published_questions_by_id=lambda ids: [q for q in self.questions.values() if q.get('_id') in ids],
            fetch_test_question_ids=lambda key: set(self.tests[key]["questions"]),
            bytexl_get=lambda path: list(self.courses.values()),
            bytexl_courses_save=lambda obj: self.store(self.courses, obj, "course"),
            bytexl_courses_get=lambda key: self.courses[key])
        for key, value in replacements.items():
            stack.enter_context(patch.object(server, key, value))
        return stack


def edit(change):
    """Return the template ZIP after `change(workbook, files)`."""
    source = zipfile.ZipFile(TEMPLATE)
    files = {n: source.read(n) for n in source.namelist()}
    book = load_workbook(io.BytesIO(files["course.xlsx"]))
    change(book, files)
    out = io.BytesIO()
    book.save(out)
    files["course.xlsx"] = out.getvalue()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as target:
        for name, data in files.items():
            target.writestr(name, data)
    return buf.getvalue()


def sync(raw, force=False):
    upload = UploadFile(io.BytesIO(raw), filename="course.zip")
    return asyncio.run(server.package_run(upload, "sample", force=force))


def actions(result, stage):
    return sorted(i["action"] for i in result["report"] if i["stage"] == stage)


def test_second_upload_changes_nothing_and_says_so():
    platform = Platform()
    with platform.patches():
        first = sync(edit(lambda b, f: None))
        assert actions(first, "reading") == ["created"] and actions(first, "questions") == ["created"] * 4
        assert actions(first, "tests") == ["created"] * 3 and actions(first, "course") == ["created"]
        platform.writes.clear()
        second = sync(edit(lambda b, f: None))
        assert platform.writes == [], platform.writes
        assert all(i["action"] == "skipped" for i in second["report"]), second["report"]


def test_only_the_edited_reading_and_question_are_updated():
    platform = Platform()
    with platform.patches():
        sync(edit(lambda b, f: None))
        platform.writes.clear()
        md = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".md"))
        def change(book, files):
            files[md] = files[md] + b"\n\nA new closing paragraph.\n"
            sheet = book["MCQs"]
            header = [c.value for c in sheet[1]]
            sheet.cell(row=2, column=header.index("explanation") + 1).value = "A reworded explanation"
        result = sync(edit(change))
        assert actions(result, "reading") == ["updated"]
        assert actions(result, "questions").count("updated") == 1 and actions(result, "questions").count("skipped") == 3
        assert actions(result, "tests") == ["skipped"] * 3
        assert platform.writes.count("page") == 1 and platform.writes.count("question") == 1 and "test" not in platform.writes


def test_changed_image_counts_as_a_changed_reading():
    platform = Platform()
    with platform.patches():
        sync(edit(lambda b, f: None))
        platform.writes.clear()
        image = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".png"))
        result = sync(edit(lambda b, f: f.__setitem__(image, f[image] + b"x")))
        assert actions(result, "reading") == ["updated"]


def test_content_deleted_on_the_platform_is_recreated():
    platform = Platform()
    with platform.patches():
        sync(edit(lambda b, f: None))
        platform.questions.clear()
        result = sync(edit(lambda b, f: None))
        assert actions(result, "questions") == ["created"] * 4


def test_unfinished_stages_are_left_alone_and_pending_readings_reported():
    platform = Platform()
    def readings_only(book, files):
        for name in ("MCQs", "Coding", "Tests"):
            sheet = book[name]
            sheet.delete_rows(2, sheet.max_row)
        for row in book["Setup"].iter_rows():
            if row[0].value == "buildCourse":
                row[1].value = "FALSE"
        outline = book["Course outline"]
        outline.append(["Python basics", "Readable code", "Python basics", "Not written yet", "reading/Unit 1 - Python basics/02 - Later.md", None])
    with platform.patches():
        result = sync(edit(readings_only))
        assert {i["stage"] for i in result["report"]} == {"reading"}
        assert actions(result, "reading") == ["created", "pending"]
        assert not platform.questions and not platform.tests and not platform.courses


def test_many_lessons_upload_in_parallel_and_keep_their_order():
    platform = Platform()
    md = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".md"))
    folder = md.rsplit("/", 1)[0]
    def grow(book, files):
        outline = book["Course outline"]
        for number in range(2, 13):
            path = f"{folder}/{number:02d} - Extra lesson {number}.md"
            files[path] = files[md].replace(b"Comments and Readable Code", f"Extra lesson {number}".encode())
            outline.append(["Python basics", "Readable code", "Python basics", f"Extra lesson {number}", path, None])
        for row in book["Setup"].iter_rows():
            if row[0].value == "buildCourse":
                row[1].value = "FALSE"
    ticks = []
    import course_package
    token = course_package.tick_reporter.set(ticks.append)
    try:
        with platform.patches():
            result = sync(edit(grow))
    finally:
        course_package.tick_reporter.reset(token)
    assert actions(result, "reading") == ["created"] * 12
    titles = [p["title"] for p in sorted(platform.pages.values(), key=lambda p: int(p["_id"]))]
    assert len(titles) == 12 and all("<iframe" in p["markdown"] and 'height="520"' in p["markdown"] and 'width="100%"' in p["markdown"] for p in platform.pages.values())
    assert {t["resource"] for t in ticks if t["kind"] == "tally"} >= {"readings", "editors"}
    assert sum(1 for t in ticks if t["kind"] == "tick" and t["resource"] == "readings" and t["state"] == "done") == 12
    sections = platform.product["contentSections"]
    order = [page["title"] for page in sections[0]["contentPages"]]
    numbers = [int(t.split()[-1]) for t in order[1:]]
    assert len(order) == 12 and numbers == sorted(numbers), order


def test_course_lessons_match_reading_titles_despite_punctuation():
    import course_package
    assert course_package.title_key("The First Model Call: Raw HTTP and the SDK") == course_package.title_key("The First Model Call- Raw HTTP and the SDK")
    assert course_package.title_key("  Loops  &  Lists ") == "loops lists"


def test_review_push_overwrites_a_lesson_the_ledger_does_not_remember():
    """The Render ledger is lost on every redeploy. A lesson pushed from a review must still reach ByteXL."""
    import course_package, sync_ledger
    platform = Platform()
    md = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".md"))
    with platform.patches():
        sync(edit(lambda b, f: None))
        sync_ledger.save("Python Studio Workshop Complete", sync_ledger.empty("Python Studio Workshop Complete"))   # a redeploy forgot everything
        raw = edit(lambda b, f: f.__setitem__(md, f[md].replace(b"comment", b"remark", 1)))
        platform.writes.clear()
        report = []
        asyncio.run(course_package.run(server, raw, "", [], ["reading"], None, report=report, only={md}, overwrite_unrecorded=True))
        assert [i["action"] for i in report if i["stage"] == "reading"] == ["updated"] and platform.writes.count("page") == 1
        # pushing the very same lesson again still goes through: a chosen lesson is never skipped on the ledger's say-so
        platform.writes.clear(); report.clear()
        asyncio.run(course_package.run(server, raw, "", [], ["reading"], None, report=report, only={md}, overwrite_unrecorded=True))
        assert [i["action"] for i in report if i["stage"] == "reading"] == ["updated"] and platform.writes.count("page") == 1


def test_ledger_survives_a_wiped_disk_through_the_store(tmp_path, monkeypatch):
    """Render's disk is erased on each redeploy; the ledger is copied to the private store and read back from it."""
    import review_store, sync_ledger

    class FakeGitHub(review_store.GitHubStore):
        def __init__(self):
            self.files = {}
        def get(self, path):
            return self.files.get(path)
        def put(self, path, data, message=""):
            self.files[path] = data

    fake = FakeGitHub()
    review_store.use(fake)
    monkeypatch.setenv("SYNC_STATE_DIR", str(tmp_path / "a"))
    ledger = sync_ledger.empty("Course X"); ledger["lessons"] = {"reading/a.md": "h1"}
    sync_ledger.save("Course X", ledger, {"created": 1}, by="lead@x.test")
    monkeypatch.setenv("SYNC_STATE_DIR", str(tmp_path / "b"))                   # a fresh server with an empty disk
    assert sync_ledger.load("Course X")["lessons"] == {"reading/a.md": "h1"}
    review_store.use(review_store.LocalStore(tmp_path / "store"))


def test_choosing_a_different_series_forgets_what_was_sent_to_the_old_one():
    import course_package
    platform = Platform()
    raw = edit(lambda b, f: None)
    with platform.patches():
        def go(reading_id):
            report = []
            asyncio.run(course_package.run(server, raw, reading_id, [], ["reading"], None, report=report, overwrite_unrecorded=True))
            return [i["action"] for i in report if i["stage"] == "reading"]
        assert go("sample") == ["created"]
        assert go("sample") == ["skipped"]            # same series: unchanged, left alone
        assert go("another") == ["updated"]           # a different series: the old record does not apply, so it is brought up to date


def test_a_unit_updated_in_place_keeps_its_place_and_a_new_one_goes_by_number():
    existing = [{"_id": "a", "title": "1.2 - Second"}, {"_id": "b", "title": "2.1 - Third"}, {"_id": "c", "title": "Loose notes"}]
    updated = existing[1]
    new = {"_id": "n", "title": "1.1 - First"}
    merged = server.merge_sections(existing, [updated, new])
    assert [s["_id"] for s in merged] == ["n", "a", "b", "c"]            # the new 1.1 goes first, nothing else moves
    assert [s["_id"] for s in server.merge_sections(existing, [existing[0]])] == ["a", "b", "c"]   # re-uploading a unit leaves it where it was
    assert [s["_id"] for s in server.merge_sections([], [new, {"_id": "m", "title": "Plain"}])] == ["n", "m"]
    stranded = [{"_id": "a", "title": "1.2 - Second"}, {"_id": "b", "title": "2.1 - Third"}, {"_id": "z", "title": "1.1 - First"}]   # an earlier upload left 1.1 at the bottom
    assert [s["_id"] for s in server.merge_sections(stranded, [stranded[2]])] == ["z", "a", "b"]


def test_a_block_the_sandbox_cannot_run_stays_plain_code_and_the_push_goes_on():
    platform = Platform()
    md = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".md"))
    def spoil(book, files):
        files[md] = files[md] + b"\n\n```python\nfrom pydantic_settings import BaseSettings\nprint(BaseSettings)\n```\n"
    with platform.patches():
        result = sync(edit(spoil))
    assert actions(result, "reading") == ["created"]
    page = next(iter(platform.pages.values()))["markdown"]
    assert "pydantic_settings" in page and page.count("<iframe") >= 1 and "from pydantic_settings" in page   # the other blocks became editors; this one is still code


def test_a_picture_in_a_coding_question_is_uploaded_and_the_link_replaced():
    import course_package
    md = next(n for n in zipfile.ZipFile(TEMPLATE).namelist() if n.endswith(".png"))
    uploaded = []
    def up(name, data, subtype):
        uploaded.append((name, subtype)); return "https://media.example/" + name
    with zipfile.ZipFile(TEMPLATE) as z:
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as out:
            out.writestr("images/flow.png", z.read(md))
        raw = buf.getvalue()
    q = {"title": "Q1", "description": "Trace this.\n\n![flow](images/flow.png)\n\nand ![web](https://x.test/a.png)", "explanation": ""}
    got = course_package.question_images(q, raw, up)
    assert "https://media.example/flow.png" in got["description"] and "https://x.test/a.png" in got["description"] and "images/flow.png" not in got["description"]
    assert uploaded == [("flow.png", "question-images")] and q["description"].count("images/flow.png") == 1   # the original is untouched
    try:
        course_package.question_images({"title": "Q2", "description": "![x](images/none.png)"}, raw, up)
        assert False
    except ValueError as exc:
        assert "not in the ZIP" in str(exc)


def test_tests_and_course_page_can_be_built_over_lessons_and_questions_already_on_the_platform():
    """No reading files and no question sheets: the outline and Tests sheet link what ByteXL already has."""
    import course_package
    platform = Platform()
    def link_only(book, files):
        for name in ("Taxonomy", "MCQs", "Coding"):
            book[name].delete_rows(2, book[name].max_row)
        for key in list(files):
            if key.endswith((".md", ".png")):
                del files[key]
        for row in book["Course outline"].iter_rows(min_row=2):
            row[4].value = None
    platform.product = {"_id": "sample", "title": "Sample", "contentSections": [{"_id": "s1", "title": "Python basics", "contentPages": [{"_id": "pg1", "title": "Comments and Readable Code"}]}]}
    for title, tag in (("MCQ 1.1.1", "set 1"), ("Coding Question 1.1.2", "set 1"), ("MCQ 1.2.1", "set 2"), ("Coding Question 1.2.2", "set 2")):
        name = "Python Studio Workshop Complete - " + title
        platform.questions[name] = {"_id": name, "title": name, "tags": [tag], "type": "multipleChoice" if "MCQ" in title else "coding"}
    with platform.patches(), patch.object(course_package, "creator_of", lambda x: "owner"):
        result = sync(edit(link_only))
    assert actions(result, "tests") == ["created"] * 3 and actions(result, "course") == ["created"]
    assert actions(result, "reading") == [] and len(platform.courses) == 1     # nothing about the lessons is called missing
