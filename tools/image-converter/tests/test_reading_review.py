import json
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import course_package
import package_review as pr
import reading_review as rr
import review_store
import studio
from fastapi import FastAPI
from fastapi.testclient import TestClient

USERS = {"lead": {"email": "lead@x.test", "name": "Lead", "role": "author"},
         "other": {"email": "other@x.test", "name": "Other", "role": "author"},
         "boss": {"email": "boss@x.test", "name": "Boss", "role": "reviewer"}}


class Fake:
    """A platform with two reading series; one is already linked from a course page."""
    def __init__(self):
        self.pages = {"p1": "# If\nbody one", "p2": "# Loops\nbody two", "p3": "# Old\nold"}
        self.series = {
            "s1": {"_id": "s1", "title": "Python Basics", "createdBy": {"_id": "u1", "name": "Lead"}, "topicCount": 2, "chapterCount": 1,
                   "contentSections": [{"_id": "a", "title": "Control flow", "contentPages": [{"_id": "p1", "title": "If statements"}, {"_id": "p2", "title": "Loops"}]}]},
            "s2": {"_id": "s2", "title": "Finished Course", "createdBy": {"_id": "u1", "name": "Lead"}, "topicCount": 1, "chapterCount": 1,
                   "contentSections": [{"_id": "b", "title": "Old", "contentPages": [{"_id": "p3", "title": "Old lesson"}]}]}}
        self.courses = [{"_id": "c1", "title": "Finished", "modules": [{"topics": [{"subTopics": [
            {"topicType": "readingMaterial", "data": "https://app.bytexl.ai/reading/s2/finished-course/p3/old/old-lesson"},
            {"topicType": "challenge", "data": "t1"}]}]}]}]
        self.saved = []

    def cached_list(self, key, build, stale=False):
        return build()

    def bytexl_get(self, path):
        return {"items": [{k: v for k, v in s.items() if k != "contentSections"} | {"lastUpdatedAt": "2026-12-01"} for s in self.series.values()]}

    def fetch_content(self, sid):
        return self.series[sid]

    def fetch_content_page(self, pid):
        return {"_id": pid, "markdown": self.pages[pid]}

    def courses_cached(self):
        return self.courses


def make():
    review_store.use(review_store.LocalStore(Path(__import__("tempfile").mkdtemp())))
    pr._records["data"] = None
    pr._items_cache.clear()
    fake = Fake()
    rr.configure(fake)
    pr.configure(types.SimpleNamespace(package_uploader=lambda: {"_id": "u"}, summarize=lambda r: {}))
    app = FastAPI()
    app.include_router(pr.router)
    app.include_router(rr.router)
    who = {"u": USERS["lead"]}
    app.dependency_overrides[studio.who] = lambda: who["u"]
    return TestClient(app), who, fake


def test_open_means_no_course_page_uses_it_and_the_cycle_ends_in_a_partial_upload(monkeypatch):
    c, who, fake = make()
    rows = c.get("/studio/api/reading/open").json()["rows"]
    assert [r["id"] for r in rows] == ["s1", "s2"] and rows[0]["status"] == "Open" and rows[1]["inCourse"]   # s2 is on a course page: listed, and marked
    sent = c.post("/studio/api/reading/s1/review")
    assert sent.status_code == 201 and sent.json()["status"] == "Under Review"
    pid = sent.json()["id"]
    assert c.post("/studio/api/reading/s1/review").status_code == 409                   # already with the manager
    assert {r["id"]: r["status"] for r in c.get("/studio/api/reading/open").json()["rows"]}["s1"] == "Under Review"
    who["u"] = USERS["boss"]
    assert c.post("/studio/api/reading/s1/review").status_code == 403
    items = [i for i in c.get(f"/studio/api/packages/{pid}/items").json()["items"] if i["type"] == "reading"]
    assert [i["title"] for i in items] == ["If statements", "Loops"] and "body one" in items[0]["markdown"]
    c.post(f"/studio/api/packages/{pid}/comments", json={"text": "Tighten the intro", "item": items[0]["key"]})
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "request_changes", "text": "see comment"}).json()["status"] == "Changes Requested"
    # the lead fixes it on the platform and sends it again: the new text is what the manager now reads
    who["u"] = USERS["lead"]
    fake.pages["p1"] = "# If\nbody one, tightened"
    again = c.post("/studio/api/reading/s1/review")
    assert again.status_code == 201 and again.json()["version"] == 2 and again.json()["status"] == "Under Review"
    who["u"] = USERS["boss"]
    items = [i for i in c.get(f"/studio/api/packages/{pid}/items?version=2").json()["items"] if i["type"] == "reading"]
    assert "tightened" in items[0]["markdown"]
    for cm in c.get(f"/studio/api/packages/{pid}").json()["comments"]:
        c.post(f"/studio/api/packages/{pid}/comments/{cm['id']}/done", json={"done": True})
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"}).json()["status"] == "Approved"
    # the lead uploads the approved text: only lessons that differ from the platform are written, and it becomes Published
    calls = []

    async def fake_run(api, raw, rid, progress, selected, owner, **kw):
        calls.append((rid, selected, kw.get("only")))
    monkeypatch.setattr(course_package, "run", fake_run)
    who["u"] = USERS["lead"]
    d = c.get(f"/studio/api/packages/{pid}").json()
    now = {i["path"]: i["digest"] for i in c.get(f"/studio/api/packages/{pid}/items").json()["items"] if i["type"] == "reading"}
    assert d["baseline"] == now                                                          # nothing changed since the copy: nothing to upload
    ev = [json.loads(x) for x in c.post(f"/studio/api/packages/{pid}/lessons/push", json={"paths": list(now)[:1]}).text.splitlines()]
    assert ev[-1]["kind"] == "success" and calls == [("s1", ["reading"], {list(now)[0]})]
    assert c.get(f"/studio/api/packages/{pid}").json()["status"] == "Published"
    again = {r["id"]: r for r in c.get("/studio/api/reading/open").json()["rows"]}
    assert again["s1"]["status"] == "Open" and again["s1"]["reviewed"]                  # uploaded after review: can be reviewed again later


def test_edits_made_in_the_review_are_not_lost_by_sending_again():
    c, who, fake = make()
    pid = c.post("/studio/api/reading/s1/review").json()["id"]
    who["u"] = USERS["boss"]
    key = next(i for i in c.get(f"/studio/api/packages/{pid}/items").json()["items"] if i["type"] == "reading")["key"]
    assert c.post(f"/studio/api/packages/{pid}/reading", json={"key": key, "markdown": "# If\nmanager rewrote this", "note": ""}).status_code == 200
    who["u"] = USERS["lead"]
    assert c.get(f"/studio/api/packages/{pid}").json()["status"] == "Under Review"
    assert c.post("/studio/api/reading/s1/review").status_code == 409                   # still with the manager
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{pid}/decision", json={"action": "request_changes", "text": "one more"})
    who["u"] = USERS["lead"]
    resend = c.post("/studio/api/reading/s1/review")
    assert resend.status_code == 409 and "not on the platform" in resend.json()["detail"]
    who["u"] = USERS["other"]
    assert c.post("/studio/api/reading/s1/review").status_code == 409                   # someone else's review


def test_my_open_list_fills_itself_and_a_lead_can_take_over_someone_elses_course(monkeypatch):
    team = {"manager": {"email": "boss@x.test", "name": "Boss"},
            "contentLeads": [{"email": "lead@x.test", "name": "Lead", "bytexlId": "u1"}, {"email": "other@x.test", "name": "Other", "bytexlId": "u9"}]}
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps(team))
    c, who, fake = make()
    fake.series["s3"] = {"_id": "s3", "title": "Someone Else's Course", "createdBy": {"_id": "u7", "name": "Priya"}, "topicCount": 1, "chapterCount": 1,
                         "contentSections": [{"_id": "z", "title": "Arrays", "contentPages": [{"_id": "p9", "title": "Array basics"}]}]}
    fake.pages["p9"] = "# Arrays"
    # no search needed: what I created and nobody uses yet is already in my Open list (s2 is on a course page)
    mine = c.get("/studio/api/reading/mine").json()["rows"]
    assert [r["id"] for r in mine] == ["s1", "s2"] and [r["inCourse"] for r in mine] == [False, True]   # everything under my name, course-page ones marked
    who["u"] = USERS["other"]
    assert c.get("/studio/api/reading/mine").json()["rows"] == []
    # taking over someone else's course puts it in my Open list, and releasing takes it out again
    assert c.post("/studio/api/reading/s3/claim").status_code == 200
    assert [r["id"] for r in c.get("/studio/api/reading/mine").json()["rows"]] == ["s3"]
    who["u"] = USERS["lead"]
    assert [r["id"] for r in c.get("/studio/api/reading/mine").json()["rows"]] == ["s1", "s2"]
    assert {r["id"]: r["mine"] for r in c.get("/studio/api/reading/open").json()["rows"]} == {"s1": True, "s2": True, "s3": False}
    assert c.delete("/studio/api/reading/s3/claim").status_code == 404                  # not mine to release
    who["u"] = USERS["other"]
    assert c.delete("/studio/api/reading/s3/claim").status_code == 200
    assert c.get("/studio/api/reading/mine").json()["rows"] == []
    # once I send it for review it leaves Open and sits in the board's review columns
    who["u"] = USERS["lead"]
    assert c.post("/studio/api/reading/s1/review").status_code == 201
    assert [r["id"] for r in c.get("/studio/api/reading/mine").json()["rows"]] == ["s2"]
    who["u"] = USERS["boss"]
    assert c.get("/studio/api/reading/mine").json()["rows"] == []
    assert c.post("/studio/api/reading/s3/claim").status_code == 403


def test_manager_approves_a_topic_a_chapter_or_a_unit_and_the_lead_uploads_only_what_changed(monkeypatch):
    c, who, fake = make()
    fake.series["s1"]["contentSections"] = [
        {"_id": "a", "title": "1.1 - Intro", "contentPages": [{"_id": "p1", "title": "If statements"}, {"_id": "p2", "title": "Loops"}]},
        {"_id": "b", "title": "1.2 - Functions", "contentPages": [{"_id": "p3", "title": "Defining"}]},
        {"_id": "c", "title": "2.1 - Files", "contentPages": [{"_id": "p4", "title": "Reading files"}]}]
    fake.pages.update(p3="# Defining", p4="# Files")
    pid = c.post("/studio/api/reading/s1/review").json()["id"]
    base = f"/studio/api/packages/{pid}"
    who["u"] = USERS["boss"]
    items = {i["title"]: i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading"}
    assert {t: i["unit"] for t, i in items.items()} == {"If statements": "Unit 1", "Loops": "Unit 1", "Defining": "Unit 1", "Reading files": "Unit 2"}
    # the manager rewrites one topic, then approves in three different sizes
    assert c.post(f"{base}/reading", json={"key": items["Loops"]["key"], "markdown": "# Loops\nrewritten", "note": ""}).status_code == 200
    who["u"] = USERS["boss"]
    items = {i["title"]: i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading"}
    assert c.post(f"{base}/lessons/approve", json={"paths": [items["Reading files"]["path"]]}).status_code == 200                 # one topic
    chapter = [items["If statements"]["path"], items["Loops"]["path"]]
    assert c.post(f"{base}/lessons/approve", json={"paths": chapter}).status_code == 200                                             # a chapter
    assert c.post(f"{base}/lessons/approve", json={"paths": [i["path"] for i in items.values() if i["unit"] == "Unit 1"]}).status_code == 200   # a unit
    got = {i["title"]: i["approved"] for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading"}
    assert all(got.values())
    # the lead uploads: only the rewritten topic differs from the platform, and uploading it publishes the review
    calls = []

    async def fake_run(api, raw, rid, progress, selected, owner, **kw):
        calls.append(kw.get("only"))
    monkeypatch.setattr(course_package, "run", fake_run)
    who["u"] = USERS["lead"]
    d = c.get(base).json()
    changed = [p for p, dg in {i["path"]: i["digest"] for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading"}.items() if d["baseline"].get(p) != dg]
    assert changed == [items["Loops"]["path"]]
    ev = [json.loads(x) for x in c.post(f"{base}/lessons/push", json={"paths": changed}).text.splitlines()]
    assert ev[-1]["kind"] == "success" and calls == [set(changed)]
    assert c.get(base).json()["status"] == "Published"


def test_records_from_github_are_read_together_and_in_order(monkeypatch):
    import threading
    import time
    import review_store

    class Slow:
        kind = "github"

        def __init__(self):
            self.live = self.peak = 0
            self.lock = threading.Lock()

        def get(self, path):
            with self.lock:
                self.live += 1
                self.peak = max(self.peak, self.live)
            time.sleep(0.05)
            with self.lock:
                self.live -= 1
            return path.encode()

    slow = Slow()
    review_store.use(slow)
    try:
        paths = [f"meta/{i}.json" for i in range(12)]
        started = time.time()
        got = review_store.read_many(paths)
        assert got == [p.encode() for p in paths]                 # same order as asked
        assert slow.peak > 1 and time.time() - started < 0.4      # not 12 x 50 ms one after another
    finally:
        review_store.use(None)


def test_reviews_use_the_one_shared_platform_list(monkeypatch):
    team = {"manager": {"email": "boss@x.test", "name": "Boss"}, "contentLeads": [{"email": "lead@x.test", "name": "Lead", "bytexlId": "u1"}]}
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps(team))
    c, who, fake = make()
    fake.platform_lists = lambda: (list(fake.series.values()), set(), {"s2"})    # series, course titles, ids a course page uses
    fake.courses_cached = lambda: (_ for _ in ()).throw(AssertionError("the course list must not be downloaded again"))
    rows = c.get("/studio/api/reading/mine").json()["rows"]
    assert {r["id"]: r["inCourse"] for r in rows} == {"s1": False, "s2": True}
