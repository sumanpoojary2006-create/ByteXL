import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import course_add
import course_package as course_package_module
import course_plan
import server
import studio
from fastapi import FastAPI
from fastapi.testclient import TestClient
from test_incremental_sync import Platform

LEAD = {"email": "lead@x.test", "name": "Lead", "role": "author"}


def question(i, title, kind, tag, topic, sub):
    return {"_id": f"q{i}", "title": title, "type": kind, "tags": [tag], "status": "published", "topics": [topic], "subTopics": [sub], "subjects": ["x"]}


def setup():
    platform = Platform()
    platform.product = {"_id": "c1", "title": "Python Programming", "createdBy": {"_id": "u1"},
                        "contentSections": [{"_id": "s1", "title": "Control Flow", "contentPages": [{"_id": "p1", "title": "If statements"}, {"_id": "p2", "title": "Loops"}]},
                                            {"_id": "s2", "title": "Functions", "contentPages": [{"_id": "p3", "title": "Defining functions"}]}]}
    rows, n = [], 0
    def add(title, kind, tag, sub, topic="python-programming"):
        nonlocal n
        n += 1
        rows.append(question(n, title, kind, tag, topic, sub))
    for i in range(1, 5):
        add(f"Python - MCQ - 1.1.{i}", "multipleChoice", "python - set 1", "if-statements")
    add("Python - Print Parity", "coding", "python - set 1", "if-statements")
    for i in range(1, 3):
        add(f"Python - MCQ - 1.2.{i}", "multipleChoice", "python - set 1", "loops")
    for i in range(1, 4):
        add(f"Python - MCQ - 2.1.{i}", "multipleChoice", "python - set 2", "control-flow")
    add("Python - Flow Capstone", "coding", "python - set 2", "control-flow")
    add("Other - MCQ - 9", "multipleChoice", "other - set 1", "if-statements", topic="java-basics")
    add("Python - MCQ - 1.1.1", "multipleChoice", "python - set 1", "if-statements")   # same title twice: ambiguous, left out
    for q in rows:
        platform.questions[q["_id"]] = {k: q[k] for k in ("_id", "title", "type", "tags", "status")}
    app = FastAPI(); app.include_router(course_plan.router)
    app.dependency_overrides[studio.who] = lambda: LEAD
    course_add.configure(server)
    server._LIST_CACHE.clear()
    return platform, rows, TestClient(app)


def stack(platform, rows):
    s = platform.patches()
    s.enter_context(patch.object(server, "package_uploader", lambda: {"_id": "u1", "name": "Lead"}))
    s.enter_context(patch.object(course_add, "lead_of", lambda user: {}))
    s.enter_context(patch.object(course_package_module, "creator_of", lambda x: ((x or {}).get("createdBy") or {}).get("_id") or "u1"))
    s.enter_context(patch.object(server, "bytexl_stream_items", lambda path: iter(rows)))
    return s


def test_plan_matches_questions_to_lessons_by_taxonomy_and_reports_gaps():
    platform, rows, c = setup()
    with stack(platform, rows):
        plan = c.post("/studio/api/plan/c1", json={}).json()
    by = {t["title"]: t for t in plan["tests"]}
    assert plan["topic"] == "python programming"
    quiz = by["Python Programming - Quiz - If statements"]
    assert quiz["questions"] == ["Python - MCQ - 1.1.2", "Python - MCQ - 1.1.3", "Python - MCQ - 1.1.4"], quiz   # the ambiguous 1.1.1 is left out
    assert by["Python Programming - Lab - If statements"]["questions"] == ["Python - Print Parity"]
    assert len(by["Python Programming - Quiz - Loops"]["questions"]) == 2
    assert by["Python Programming - Control Flow - Set 2"]["destination"] == "Assessment"
    assert "Other - MCQ - 9" not in json.dumps(plan["tests"])
    assert plan["duplicates"] == ["Python - MCQ - 1.1.1"]
    assert {(g["lesson"], g["kind"]) for g in plan["gaps"]} >= {("Loops", "lab"), ("Defining functions", "quiz"), ("", "assessment")}


def test_sizes_are_honoured_and_a_test_can_be_left_out():
    platform, rows, c = setup()
    with stack(platform, rows):
        plan = c.post("/studio/api/plan/c1", json={"quiz": 2, "exclude": ["Python Programming - Lab - If statements"]}).json()
    by = {t["title"]: t for t in plan["tests"]}
    assert len(by["Python Programming - Quiz - If statements"]["questions"]) == 2
    assert by["Python Programming - Lab - If statements"]["left_out"]


def test_build_creates_the_tests_and_the_course_page_over_the_existing_lessons():
    platform, rows, c = setup()
    platform.pages.update({p["_id"]: {"_id": p["_id"], "title": p["title"]} for s in platform.product["contentSections"] for p in s["contentPages"]})
    with stack(platform, rows):
        r = c.post("/studio/api/plan/c1/build", json={"exclude": ["Python Programming - Lab - If statements"]})
        events = [json.loads(x) for x in r.text.splitlines() if x]
    assert events[-1]["kind"] == "success", events[-1]
    titles = {t["title"] for t in platform.tests.values()}
    assert "Python Programming - Quiz - If statements" in titles and "Python Programming - Control Flow - Set 2" in titles
    assert "Python Programming - Lab - If statements" not in titles
    assert [c_["title"] for c_ in platform.courses.values()] == ["Python Programming"]


def test_a_manager_may_not_plan():
    platform, rows, c = setup()
    with stack(platform, rows):
        course_add_who = c.app.dependency_overrides[studio.who]
        c.app.dependency_overrides[studio.who] = lambda: {"email": "b@x.test", "name": "B", "role": "reviewer"}
        assert c.post("/studio/api/plan/c1", json={}).status_code == 403
