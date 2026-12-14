import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import question_bank as qb
from fastapi import FastAPI
from fastapi.testclient import TestClient
from openpyxl import Workbook, load_workbook
import studio

MCQ = ["title", "description", "explanation", "difficulty", "subjects", "topics", "subTopics", "option1", "option2", "option3", "option4", "answer"]
CODE = ["title", "description", "difficulty", "subjects", "topics", "subTopics", "language", "testcase1_input", "testcase1_output", "solution_python"]


def book(mcq=(), coding=()):
    wb = Workbook()
    wb.remove(wb.active)
    if mcq is not None and (mcq or not coding):
        s = wb.create_sheet("MCQs"); s.append(MCQ); [s.append(r) for r in mcq]
    if coding:
        s = wb.create_sheet("Coding"); s.append(CODE); [s.append(r) for r in coding]
    if not wb.sheetnames:
        wb.create_sheet("Other")
    out = io.BytesIO(); wb.save(out); return out.getvalue()


class Fake:
    batches = []
    def bytexl_get(self, path):
        return {"subjects": [{"_id": "s1", "title": "tactical"}],
                "topics": [{"_id": "t1", "title": "os", "properties": {"subject": {"_id": "s1", "title": "tactical"}}}],
                "subTopics": [{"_id": "u1", "title": "basics", "properties": {"subject": {"_id": "s1"}, "topic": {"_id": "t1", "title": "os"}}}]}
    def published_questions_named(self, titles):
        return [{"title": "Old one"}]
    def upsert_assessment_questions(self, batch):
        self.batches.append(len(batch)); return [{"_id": "x"} for _ in batch]
    def clear_list_cache(self): pass


def client():
    qb._tree.update(at=0.0, data=None)
    qb.configure(Fake())
    app = FastAPI(); app.include_router(qb.router)
    app.dependency_overrides[studio.who] = lambda: {"email": "a@b.c"}
    return TestClient(app)


GOOD_MCQ = ["What is 1+1?", "Pick one", "Two", "easy", "tactical", "os", "basics", "1", "2", "3", "4", "2"]
GOOD_CODE = ["Print one", "Print 1", "easy", "tactical", "os", "basics", "python", "", "1", "print(1)"]


def test_workbook_parses_both_sheets_and_flags_taxonomy():
    bad = list(GOOD_MCQ); bad[5] = "nope"
    questions, report, _ = qb.parse_workbook(book([GOOD_MCQ, bad], [GOOD_CODE]), {"tactical": {"os": ["basics"]}})
    assert len(questions) == 2 and len(report) == 3
    assert "Topic 'nope'" in report[1]["problems"][0]
    assert [r["kind"] for r in report] == ["mcq", "mcq", "coding"]


def test_duplicate_titles_and_missing_sheets():
    tree = {"tactical": {"os": ["basics"]}}
    _, report, _ = qb.parse_workbook(book([GOOD_MCQ, GOOD_MCQ]), tree)
    assert "already used" in report[1]["problems"][0]
    try:
        qb.parse_workbook(book(None), tree)
    except ValueError as exc:
        assert "MCQs or Coding" in str(exc)
    else:
        raise AssertionError


def test_templates_carry_platform_dropdowns():
    c = client()
    for kind, sheet in (("mcq", "MCQs"), ("coding", "Coding")):
        wb = load_workbook(io.BytesIO(c.get(f"/studio/api/qbank/template/{kind}").content))
        assert wb.sheetnames == [sheet, "Platform taxonomy"]
        assert wb[sheet].data_validations.dataValidation
        assert wb["Platform taxonomy"]["A2"].value == "tactical"


def test_check_upload_and_analytics_shape():
    c = client()
    files = {"file": ("q.xlsx", book([GOOD_MCQ], [GOOD_CODE]), "application/octet-stream")}
    checked = c.post("/studio/api/qbank/check", files=files).json()
    assert checked["valid"] == 2 and checked["newQuestions"] == 2 and checked["mcq"] == 1 and checked["coding"] == 1
    res = c.post("/studio/api/qbank/upload", files=files, data={})
    events = [json.loads(l) for l in res.text.splitlines()]
    assert [e["id"] for e in events if e["kind"] == "stage" and e["state"] == "active"] == ["read", "taxonomy", "compare", "upload"]
    assert [e for e in events if e["kind"] == "result"][0]["created"] == 2


def test_zip_with_images():
    import zipfile
    tree = {"tactical": {"os": ["basics"]}}
    row = list(GOOD_MCQ); row[1] = "See ![fig](images/a.png) and ![gone](images/b.png)"
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("pack/questions.xlsx", book([row])); z.writestr("pack/images/a.png", b"png")
    questions, report, images = qb.parse_workbook(out.getvalue(), tree)
    assert list(images) == ["pack/images/a.png"] and "images/b.png" in report[0]["problems"][0]
    row[1] = "![fig](images/a.png)"
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("questions.xlsx", book([row])); z.writestr("images/a.png", b"png")
    questions, report, images = qb.parse_workbook(out.getvalue(), tree)
    qb.attach_images(questions, lambda ref: "https://cdn/" + ref)
    assert "https://cdn/images/a.png" in questions[0]["description"] and not report[0]["problems"]


def test_quick_numbers_come_from_the_warmed_board(monkeypatch):
    board = dict(qbank=dict(kinds={"multipleChoice": 3, "coding": 1}, levels={"easy": 2, "hard": 2},
                            subjects={"python": 3, "sql": 1}, months={"2026-11": 1, "2026-12": 3}), asOf="2026-12-14T10:00:00Z")
    monkeypatch.setitem(studio._cache, "data", board)
    quick = studio.quick_questions()
    assert quick["total"] == 4 and quick["mcq"] == 3 and quick["explained"] is None and quick["quick"]
    assert quick["subjects"][0] == dict(label="python", value=3) and quick["months"][-1]["value"] == 3
