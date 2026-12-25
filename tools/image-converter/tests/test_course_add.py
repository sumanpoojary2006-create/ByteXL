import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import course_add
import server
import studio
from fastapi import FastAPI
from fastapi.testclient import TestClient
from test_incremental_sync import Platform

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 40
LEAD = {"email": "lead@x.test", "name": "Lead", "role": "author"}
BOSS = {"email": "boss@x.test", "name": "Boss", "role": "reviewer"}


def setup(owner="u1"):
    platform = Platform()
    platform.product = {"_id": "c1", "title": "Python", "createdBy": {"_id": owner},
                        "contentSections": [{"_id": f"s{i}", "title": f"Unit {i}", "contentPages": [{"_id": f"p{i}", "title": f"Lesson {i}"}]} for i in range(1, 6)]}
    app = FastAPI(); app.include_router(course_add.router)
    who = {"u": LEAD}
    app.dependency_overrides[studio.who] = lambda: who["u"]
    course_add.configure(server)
    return platform, TestClient(app), who


def stack(platform):
    s = platform.patches()
    s.enter_context(patch.object(server, "package_uploader", lambda: {"_id": "u1", "name": "Lead"}))
    s.enter_context(patch.object(course_add, "lead_of", lambda user: {}))
    return s


def files(*items):
    return [("files", (name, data)) for name, data in items], {"paths": json.dumps([name for name, _ in items])}


LESSON = b"# Functions\n\nText ![fig](img/a.png)\n\n```python\nprint('hi')\n```\n"


def form(**extra):
    return {"readingId": "c1", "unit": json.dumps({"title": "Functions"}), **extra}


def events(response):
    return [json.loads(x) for x in response.text.splitlines() if x]


def test_course_opens_like_the_platform_with_units_in_order():
    platform, c, _ = setup()
    with stack(platform):
        body = c.get("/studio/api/add/course/c1").json()
    assert [s["title"] for s in body["sections"]] == [f"Unit {i}" for i in range(1, 6)] and body["canAdd"]
    assert body["sections"][0]["lessons"][0]["title"] == "Lesson 1"


def test_preview_counts_pictures_and_code_and_blocks_a_missing_picture():
    platform, c, _ = setup()
    f, extra = files(("Functions.md", LESSON))
    with stack(platform):
        bad = c.post("/studio/api/add/preview", data={**form(), **extra}, files=f).json()
        f, extra = files(("Functions.md", LESSON), ("img/a.png", PNG))
        good = c.post("/studio/api/add/preview", data={**form(), **extra}, files=f).json()
    assert not bad["canUpload"] and "picture" in bad["problems"][0]
    assert good["canUpload"] and good["totals"]["images"] == 1 and good["totals"]["code"] == 1 and good["lessons"][0]["title"] == "Functions"


def test_a_new_sixth_unit_is_added_with_pictures_in_storage_and_code_as_editors():
    platform, c, _ = setup()
    f, extra = files(("Functions.md", LESSON), ("img/a.png", PNG), ("Return values.md", b"# Return values\n\nPlain words.\n"))
    with stack(platform):
        done = events(c.post("/studio/api/add/upload", data={**form(), **extra}, files=f))
    assert done[-1]["kind"] == "success", done[-1]
    sections = platform.product["contentSections"]
    assert [s["title"] for s in sections] == [f"Unit {i}" for i in range(1, 6)] + ["Functions"]
    assert [p["title"] for p in sections[-1]["contentPages"]] == ["Functions", "Return values"]
    text = next(p["markdown"] for p in platform.pages.values() if p["title"] == "Functions")
    assert "https://media.example/a.png" in text and "onecompiler.example" in text and "img/a.png" not in text
    assert done[-1]["images"] == 1 and done[-1]["editors"] == 1


def test_pictures_and_editors_can_be_left_alone():
    platform, c, _ = setup()
    f, extra = files(("Functions.md", LESSON), ("img/a.png", PNG))
    with stack(platform):
        done = events(c.post("/studio/api/add/upload", data={**form(images="false", editors="false"), **extra}, files=f))
    assert done[-1]["kind"] == "success"
    text = next(p["markdown"] for p in platform.pages.values())
    assert "img/a.png" in text and "```python" in text and "onecompiler" not in text and "media.example" not in text


def test_a_new_unit_can_go_after_a_chosen_one_and_an_existing_unit_can_take_more_lessons():
    platform, c, _ = setup()
    f, extra = files(("Functions.md", b"# Functions\n\nx\n"))
    with stack(platform):
        events(c.post("/studio/api/add/upload", data={"readingId": "c1", "unit": json.dumps({"title": "Extra", "after": "s2"}), **extra}, files=f))
        assert [s["title"] for s in platform.product["contentSections"]][:4] == ["Unit 1", "Unit 2", "Extra", "Unit 3"]
        f, extra = files(("More.md", b"# More\n\ny\n"))
        events(c.post("/studio/api/add/upload", data={"readingId": "c1", "unit": json.dumps({"sectionId": "s5"}), **extra}, files=f))
    assert [p["title"] for p in platform.product["contentSections"][-1]["contentPages"]] == ["Lesson 5", "More"]


def test_refusals_for_a_manager_and_a_unit_that_exists():
    platform, c, who = setup()
    f, extra = files(("Functions.md", b"# Functions\n\nx\n"))
    with stack(platform):
        who["u"] = BOSS
        assert c.post("/studio/api/add/upload", data={**form(), **extra}, files=f).status_code == 403
        who["u"] = LEAD
        platform.product["createdBy"] = {"_id": "somebody", "name": "Somebody"}
        body = c.get("/studio/api/add/course/c1").json()
        assert body["canAdd"] and not body["mine"] and body["madeBy"] == "Somebody"
        platform.product["createdBy"] = {"_id": "u1"}
        r = c.post("/studio/api/add/upload", data={"readingId": "c1", "unit": json.dumps({"title": "unit 3"}), **extra}, files=f)
        assert r.status_code == 400 and "already has a unit" in r.json()["detail"]
    assert platform.pages == {}


def test_an_upload_is_reported_failed_when_byte_xl_does_not_keep_the_new_unit():
    import copy
    platform, c, _ = setup()
    f, extra = files(("Functions.md", b"# Functions\n\nx\n"))
    with stack(platform):
        with patch.object(server, "fetch_content", lambda _: copy.deepcopy(platform.product)), \
             patch.object(server, "save_content", lambda obj: platform.product.update(contentSections=[s for s in obj["contentSections"] if s["_id"].startswith("s")]) or obj):
            done = events(c.post("/studio/api/add/upload", data={**form(), **extra}, files=f))
    assert done[-1]["kind"] == "error" and "did not keep the lessons" in done[-1]["reason"]


def test_sql_blocks_and_blocks_the_editor_service_refuses_stay_plain_code():
    platform, c, _ = setup()
    md = b"# Queries\n\n```sql\nSELECT 1;\n```\n\n```python\nprint(1)\n```\n"
    f, extra = files(("Queries.md", md))
    with stack(platform):
        pv = c.post("/studio/api/add/preview", data={**form(), **extra}, files=f).json()
        assert pv["totals"]["code"] == 1 and pv["totals"]["plain"] == 1
        done = events(c.post("/studio/api/add/upload", data={**form(), **extra}, files=f))
    assert done[-1]["kind"] == "success" and done[-1]["editors"] == 1 and done[-1]["plain"] == 1
    text = next(p["markdown"] for p in platform.pages.values())
    assert "```sql" in text and "onecompiler" in text
