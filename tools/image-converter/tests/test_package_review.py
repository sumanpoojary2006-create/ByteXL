import io
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import package_review as pr
import review_store
import studio
from fastapi import FastAPI
from fastapi.testclient import TestClient
from openpyxl import Workbook

USERS = {"lead": {"email": "lead@x.test", "name": "Lead", "role": "author"},
         "other": {"email": "other@x.test", "name": "Other", "role": "author"},
         "boss": {"email": "boss@x.test", "name": "Boss", "role": "reviewer"}}


def workbook(title="Q1"):
    wb = Workbook(); s = wb.active; s.title = "MCQs"
    s.append(["title", "description", "difficulty", "subjects", "topics", "subTopics", "option1", "option2", "option3", "option4", "answer"])
    s.append([title, "Pick ![fig](images/a.png)", "easy", "s", "t", "u", "a", "b", "c", "d", 2])
    out = io.BytesIO(); wb.save(out); return out.getvalue()


def question_zip(title="Q1"):
    """The one template ZIP; the note file makes each version different."""
    out = io.BytesIO()
    with zipfile.ZipFile(Path(__file__).resolve().parents[1] / "packages" / "full.zip") as src, zipfile.ZipFile(out, "w") as z:
        for n in src.namelist():
            z.writestr(n, src.read(n))
        z.writestr("version-note.txt", title)
    return out.getvalue()


def make():
    review_store.use(review_store.LocalStore(Path(__import__("tempfile").mkdtemp())))
    pr._records["data"] = None; pr._items_cache.clear()
    app = FastAPI(); app.include_router(pr.router)
    who = {"u": USERS["lead"]}
    app.dependency_overrides[studio.who] = lambda: who["u"]
    return TestClient(app), who


def test_full_review_cycle_with_store_and_gate():
    c, who = make()
    r = c.post("/studio/api/packages", files={"file": ("pack.zip", question_zip(), "application/zip")}, data={"title": "Bank A", "send": "true", "due": "2026-12-31"})
    assert r.status_code == 201 and r.json()["kind"] == "course" and r.json()["status"] == "Under Review"
    pid = r.json()["id"]
    # another lead cannot see it; the manager can
    who["u"] = USERS["other"]; assert c.get(f"/studio/api/packages/{pid}").status_code == 404
    assert c.get("/studio/api/packages").json() == []
    who["u"] = USERS["boss"]
    assert len(c.get("/studio/api/packages").json()) == 1
    items = c.get(f"/studio/api/packages/{pid}/items").json()["items"]
    assert items[0]["type"] == "reading" and "asset:reading/Unit%201%20-%20Python%20basics/images/" in items[0]["markdown"]
    assert {i["type"] for i in items} >= {"reading", "mcq", "coding", "test"}
    assert c.get(f"/studio/api/packages/{pid}/asset", params={"path": "reading/Unit 1 - Python basics/images/p06_good_bad_comments.png"}).content[:4] == b"\x89PNG"
    # nothing can be published before approval
    who["u"] = USERS["lead"]
    assert c.get(f"/studio/api/packages/{pid}/file", params={"publish": "true"}).status_code == 409
    who["u"] = USERS["boss"]
    cm = c.post(f"/studio/api/packages/{pid}/comments", json={"text": "Fix option b", "item": items[0]["key"]}).json()
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"}).status_code == 409   # open comment
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "request_changes", "text": "see comment"}).json()["status"] == "Changes Requested"
    # lead replies, closes, sends version 2
    who["u"] = USERS["lead"]
    assert c.post(f"/studio/api/packages/{pid}/comments", json={"text": "Done", "parent": cm["id"]}).status_code == 201
    assert c.post(f"/studio/api/packages/{pid}/comments/{cm['id']}/done", json={"done": True}).json()["done"] is True
    v2 = c.post(f"/studio/api/packages/{pid}/versions", files={"file": ("pack.zip", question_zip("Q1 fixed"), "application/zip")}, data={"note": "fixed"})
    assert v2.json()["version"] == 2 and v2.json()["status"] == "Under Review"
    who["u"] = USERS["boss"]
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"}).json()["status"] == "Approved"
    who["u"] = USERS["lead"]
    got = c.get(f"/studio/api/packages/{pid}/file", params={"publish": "true"})
    assert got.status_code == 200 and got.content == question_zip("Q1 fixed")
    assert c.get(f"/studio/api/packages/{pid}/file", params={"publish": "true", "version": 1}).status_code == 409
    assert c.post(f"/studio/api/packages/{pid}/published").json()["status"] == "Published"
    # records survive a restart because they are in the store
    pr._records["data"] = None
    assert c.get(f"/studio/api/packages/{pid}").json()["status"] == "Published"


def test_manager_cannot_submit_and_bad_files_are_rejected():
    c, who = make()
    who["u"] = USERS["boss"]
    assert c.post("/studio/api/packages", files={"file": ("a.zip", question_zip(), "application/zip")}).status_code == 403
    who["u"] = USERS["lead"]
    assert c.post("/studio/api/packages", files={"file": ("a.zip", b"nope", "application/zip")}).status_code == 400
    assert c.post("/studio/api/packages", files={"file": ("a.xlsx", workbook(), "application/vnd.ms-excel")}).status_code == 400   # only the template ZIP


def test_github_store_talks_to_the_contents_api():
    import base64
    files = {}

    class Resp:
        def __init__(self, code, body=None, content=b""):
            self.status_code, self._b, self.content, self.text = code, body or {}, content, ""
        def json(self): return self._b

    class Http:
        headers = {}
        def request(self, method, url, **kw):
            path = url.split("/contents/")[-1]
            if "/git/trees/" in url:
                return Resp(200, {"tree": [{"type": "blob", "path": p} for p in files]})
            if method == "GET":
                if path not in files: return Resp(404)
                return Resp(200, {"sha": "s" + str(len(files[path]))}, files[path])
            files[path] = base64.b64decode(kw["json"]["content"])
            return Resp(201)

    g = review_store.GitHubStore("o/r", "t")
    g.http = Http()
    g.put("meta/a.json", b"{}", "m")
    assert g.get("meta/a.json") == b"{}" and g.get("meta/none") is None
    assert g.list("meta/") == ["meta/a.json"]
    assert g.flush(5) and g.get("meta/a.json") == b"{}"


def test_draft_is_private_until_sent_and_has_a_waiting_owner():
    c, who = make()
    r = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "D", "due": "2027-01-05"}).json()
    assert r["status"] == "Open" and r["waitingOn"] == "lead" and r["due"] == "2027-01-05"
    who["u"] = USERS["boss"]
    assert c.get("/studio/api/packages").json() == [] and c.get(f"/studio/api/packages/{r['id']}").status_code == 404
    who["u"] = USERS["lead"]
    sent = c.post(f"/studio/api/packages/{r['id']}/send").json()
    assert sent["status"] == "Under Review" and sent["waitingOn"] == "manager"
    who["u"] = USERS["boss"]
    assert len(c.get("/studio/api/packages").json()) == 1
    assert c.post(f"/studio/api/packages/{r['id']}/due", json={"due": "2027-02-01"}).json()["due"] == "2027-02-01"
    assert c.post(f"/studio/api/packages/{r['id']}/due", json={"due": "soon"}).status_code == 400


def test_lead_and_manager_can_delete_a_package_at_any_point_even_published():
    c, who = make()
    r = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"send": "true"}).json()
    pid = r["id"]
    who["u"] = USERS["other"]
    assert c.delete(f"/studio/api/packages/{pid}").status_code == 404
    who["u"] = USERS["lead"]
    assert c.delete(f"/studio/api/packages/{pid}").json() == {"deleted": pid}
    assert c.get(f"/studio/api/packages/{pid}").status_code == 404 and c.get("/studio/api/packages").json() == []
    pr._records["data"] = None
    assert c.get("/studio/api/packages").json() == []          # gone from the store too
    r2 = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip("v"), "application/zip")}, data={"send": "true"}).json()
    who["u"] = USERS["boss"]
    assert c.delete(f"/studio/api/packages/{r2['id']}").json() == {"deleted": r2["id"]}      # the manager, while under review
    who["u"] = USERS["lead"]
    r3 = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip("w"), "application/zip")}, data={"send": "true", "title": "Bank C"}).json()
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{r3['id']}/decision", json={"action": "approve"})
    who["u"] = USERS["lead"]
    c.get(f"/studio/api/packages/{r3['id']}/file", params={"publish": "true"})
    assert c.post(f"/studio/api/packages/{r3['id']}/published").json()["status"] == "Published"
    assert c.delete(f"/studio/api/packages/{r3['id']}").json() == {"deleted": r3["id"]}      # published too


def test_review_events_notify_the_right_person(monkeypatch):
    import json
    import review_notify
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps({"manager": {"name": "Boss", "email": "boss@x.test"},
                                                        "contentLeads": [{"name": "Lead", "email": "lead@x.test"}]}))
    pr.configure(None)   # other test files import server.py, which wires a real push
    sent = []
    monkeypatch.setattr(review_notify, "deliver", lambda to, subject, text: sent.append((to, subject, text)))
    monkeypatch.setattr(review_notify.threading, "Thread", lambda target, args, daemon: type("T", (), {"start": lambda self: target(*args)})())
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Bank A", "send": "true"}).json()["id"]
    assert [(to, s) for to, s, _ in sent] == [("boss@x.test", "Review requested: Bank A")] and "Lead sent" in sent[0][2]
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{pid}/decision", json={"action": "request_changes", "text": "Fix the intro"})
    assert sent[-1][0] == "lead@x.test" and sent[-1][1] == "Changes requested: Bank A" and "Fix the intro" in sent[-1][2]
    who["u"] = USERS["lead"]
    c.post(f"/studio/api/packages/{pid}/versions", files={"file": ("p.zip", question_zip("v2"), "application/zip")})
    assert sent[-1][0] == "boss@x.test"
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"})
    assert sent[-1][0] == "lead@x.test" and sent[-1][1] == "Approved: Bank A"
    who["u"] = USERS["lead"]
    c.post(f"/studio/api/packages/{pid}/published")
    assert sent[-1][0] == "boss@x.test" and sent[-1][1] == "Published: Bank A"
    assert len(sent) == 5


def test_slack_dm_and_email_channels(monkeypatch):
    import review_notify
    calls = []

    class Reply:
        def __init__(self, data): self.data, self.status_code = data, 200
        def json(self): return self.data

    monkeypatch.setenv("SLACK_BOT_TOKEN", "x-test")
    monkeypatch.setattr(review_notify.requests, "get", lambda url, **k: calls.append(("get", url, k["params"])) or Reply({"ok": True, "user": {"id": "U1"}}))
    monkeypatch.setattr(review_notify.requests, "post", lambda url, **k: calls.append(("post", url, k["json"])) or Reply({"ok": True}))
    assert review_notify.deliver("boss@x.test", "Subject", "Body") == ["slack-dm"]
    assert calls[0][2] == {"email": "boss@x.test"} and calls[1][2]["channel"] == "U1" and "Subject" in calls[1][2]["text"]
    monkeypatch.delenv("SLACK_BOT_TOKEN")
    mails = []

    class Smtp:
        def __init__(self, host, port, timeout): mails.append(("connect", host, port))
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def starttls(self): pass
        def login(self, u, p): mails.append(("login", u))
        def send_message(self, m): mails.append(("to", m["To"], m["Subject"]))

    monkeypatch.setenv("SMTP_HOST", "smtp.test"); monkeypatch.setenv("SMTP_USER", "bot@x.test"); monkeypatch.setenv("SMTP_PASSWORD", "p")
    monkeypatch.setattr(review_notify.smtplib, "SMTP", Smtp)
    assert review_notify.deliver("lead@x.test", "Subject", "Body") == ["email"]
    assert ("to", "lead@x.test", "Subject") in mails
    monkeypatch.setattr(review_notify.requests, "get", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("down")))
    monkeypatch.setenv("SLACK_BOT_TOKEN", "x-test")
    assert review_notify.deliver("lead@x.test", "S", "B") == ["email"]


def test_manager_edits_uploads_accepts_and_pushes(monkeypatch):
    import json, types, course_package
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Course A", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    who["u"] = USERS["boss"]
    items = c.get(f"{base}/items").json()["items"]
    key = items[0]["key"]
    # the manager can read and edit the raw lesson; another lead cannot even see the package
    got = c.get(f"{base}/reading", params={"key": key}).json()
    assert got["markdown"] and got["path"].startswith("reading/")
    who["u"] = USERS["other"]; assert c.get(f"{base}/reading", params={"key": key}).status_code == 404
    who["u"] = USERS["boss"]
    edited = c.post(f"{base}/reading", json={"key": key, "markdown": got["markdown"] + "\n\nManager line.", "note": "typo"}).json()
    assert edited["version"] == 2 and edited["status"] == "Under Review"
    assert "Manager line." in c.get(f"{base}/items").json()["items"][0]["markdown"]
    # manager uploads a whole new version
    up = c.post(f"{base}/versions", files={"file": ("p.zip", question_zip("v3"), "application/zip")}).json()
    assert up["version"] == 3 and up["status"] == "Under Review"
    who["u"] = USERS["lead"]; assert c.post(f"{base}/push").status_code == 409   # not approved yet
    who["u"] = USERS["boss"]
    assert c.post(f"{base}/decision", json={"action": "approve"}).json()["status"] == "Approved"
    # approving does not push anything, and the manager can never push
    assert c.get(base).json()["status"] == "Approved"
    assert c.post(f"{base}/push").status_code == 403
    who["u"] = USERS["other"]; assert c.post(f"{base}/push").status_code == 404
    who["u"] = USERS["lead"]
    calls = []

    async def fake_run(api, raw, reading_id, progress, selected, owner, **kw):
        calls.append((len(raw), owner, kw["actor"]))
        course_package.reporter.get()("Lessons", 1, 2)
        return None
    monkeypatch.setattr(course_package, "run", fake_run)
    fake = types.SimpleNamespace(package_uploader=lambda: {"_id": "u1", "name": "Uploader"}, summarize=lambda report: {"n": len(report)})
    pr.configure(fake)
    r = c.post(f"{base}/push")
    events = [json.loads(x) for x in r.text.splitlines()]
    assert events[-1]["kind"] == "success" and calls and calls[0][2] == "lead@x.test"
    assert c.get(base).json()["status"] == "Published"
    assert c.post(f"{base}/push").status_code == 409              # already published

    # a failed push leaves the package approved so it can be retried
    who["u"] = USERS["lead"]
    pid2 = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip("b"), "application/zip")}, data={"title": "Course B", "send": "true"}).json()["id"]
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{pid2}/decision", json={"action": "approve"})
    who["u"] = USERS["lead"]

    async def broken(*a, **k):
        raise RuntimeError("ByteXL said no")
    monkeypatch.setattr(course_package, "run", broken)
    events = [json.loads(x) for x in c.post(f"/studio/api/packages/{pid2}/push").text.splitlines()]
    assert events[-1]["kind"] == "error" and "said no" in events[-1]["reason"]
    assert c.get(f"/studio/api/packages/{pid2}").json()["status"] == "Approved"
    pr.configure(None)


def test_approving_a_course_does_not_push_it(monkeypatch):
    import time, types, course_package
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Auto", "send": "true"}).json()["id"]
    calls = []

    async def fake_run(api, raw, rid, progress, selected, owner, **kw):
        calls.append(kw["actor"])
    monkeypatch.setattr(course_package, "run", fake_run)
    pr.configure(types.SimpleNamespace(package_uploader=lambda: {"_id": "u"}, summarize=lambda r: {}))
    who["u"] = USERS["boss"]
    assert c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"}).status_code == 200
    time.sleep(0.5)
    assert c.get(f"/studio/api/packages/{pid}").json()["status"] == "Approved" and calls == []
    pr.configure(None)


def test_approve_and_push_single_lessons(monkeypatch):
    import json, types, course_package
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Part", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    calls = []

    async def fake_run(api, raw, rid, progress, selected, owner, **kw):
        calls.append((selected, kw.get("only")))
    monkeypatch.setattr(course_package, "run", fake_run)
    pr.configure(types.SimpleNamespace(package_uploader=lambda: {"_id": "u"}, summarize=lambda r: {}))
    who["u"] = USERS["boss"]
    reading = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")
    assert reading["approved"] is False and reading["pushed"] is False
    # not approved yet: the lead cannot push it
    who["u"] = USERS["lead"]
    assert c.post(f"{base}/lessons/push", json={"paths": [reading["path"]]}).status_code == 409
    who["u"] = USERS["lead"]; assert c.post(f"{base}/lessons/approve", json={"paths": [reading["path"]]}).status_code == 403
    who["u"] = USERS["boss"]
    assert c.post(f"{base}/lessons/approve", json={"paths": [reading["path"]]}).status_code == 200
    assert c.post(f"{base}/lessons/approve", json={"paths": ["reading/nope.md"]}).status_code == 400
    assert c.post(f"{base}/lessons/push", json={"paths": [reading["path"]]}).status_code == 403   # the manager never pushes
    # the lead can push what the manager approved; the package itself stays under review
    who["u"] = USERS["lead"]
    ev = [json.loads(x) for x in c.post(f"{base}/lessons/push", json={"paths": [reading["path"]]}).text.splitlines()]
    assert ev[-1]["kind"] == "success" and calls == [(["reading"], {reading["path"]})]
    got = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")
    assert got["approved"] and got["pushed"] and c.get(base).json()["status"] == "Under Review"
    pr.configure(None)


def test_lead_edits_own_lesson_as_new_version():
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Course L"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    key = c.get(f"{base}/items").json()["items"][0]["key"]
    got = c.get(f"{base}/reading", params={"key": key}).json()
    # still a draft: the edit is a new draft version, nothing reaches the manager
    r = c.post(f"{base}/reading", json={"key": key, "markdown": got["markdown"] + "\n\nLead line.", "note": "fix"}).json()
    assert r["version"] == 2 and r["status"] == "Open"
    assert "Lead line." in c.get(f"{base}/items").json()["items"][0]["markdown"]
    # once sent and approved, a lead edit withdraws the approval and sends it back for review
    c.post(f"{base}/send")
    who["u"] = USERS["boss"]
    assert c.post(f"{base}/decision", json={"action": "approve"}).json()["status"] == "Approved"
    who["u"] = USERS["lead"]
    r = c.post(f"{base}/reading", json={"key": key, "markdown": got["markdown"] + "\n\nSecond.", "note": ""}).json()
    assert r["version"] == 3 and r["status"] == "Under Review"
    # another lead cannot edit it
    who["u"] = USERS["other"]
    assert c.post(f"{base}/reading", json={"key": key, "markdown": "x", "note": ""}).status_code == 404


def test_notifications_tell_each_side_what_the_other_did():
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Bell", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    # the lead's own action is not news to the lead; the manager hears about it
    assert c.get("/studio/api/packages/notifications").json() == []
    who["u"] = USERS["boss"]
    got = c.get("/studio/api/packages/notifications").json()
    assert [n["text"] for n in got] == ["Sent for review - Version 1"] and got[0]["package"] == pid
    c.post(f"{base}/comments", json={"text": "Fix this", "item": "", "version": 1})
    c.post(f"{base}/decision", json={"action": "request_changes", "text": "see comment"})
    assert c.get("/studio/api/packages/notifications").json()[0]["text"] == "Sent for review - Version 1"   # the manager does not hear about their own acts
    who["u"] = USERS["lead"]
    texts = [n["text"] for n in c.get("/studio/api/packages/notifications").json()]
    assert "Requested changes - see comment" in texts and any(t.startswith("Commented: Fix this") for t in texts)
    # another lead sees nothing, and a draft is invisible to the manager
    who["u"] = USERS["other"]; assert c.get("/studio/api/packages/notifications").json() == []
    who["u"] = USERS["lead"]
    c.post("/studio/api/packages", files={"file": ("p.zip", question_zip("d"), "application/zip")}, data={"title": "Draft"})
    who["u"] = USERS["boss"]
    assert all(n["title"] == "Bell" for n in c.get("/studio/api/packages/notifications").json())


def test_push_is_credited_to_the_lead_on_the_platform(monkeypatch):
    import json, types, course_package, server
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps({"manager": {"name": "Boss", "email": "boss@x.test"},
                                                        "contentLeads": [{"name": "Lead", "email": "lead@x.test", "bytexlId": "44lead"}]}))
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Credit", "send": "true"}).json()["id"]
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{pid}/decision", json={"action": "approve"})
    who["u"] = USERS["lead"]
    seen = []

    async def fake_run(api, raw, rid, progress, selected, owner, **kw):
        seen.append((kw.get("author_id"), server.author_override.get()))
    monkeypatch.setattr(course_package, "run", fake_run)
    pr.configure(types.SimpleNamespace(package_uploader=lambda: {"_id": "token-owner"}, summarize=lambda r: {}, author_override=server.author_override))
    c.post(f"/studio/api/packages/{pid}/push")
    assert seen == [("44lead", "44lead")]
    pr.configure(None)


def test_new_items_get_the_lead_as_creator_and_old_ones_keep_theirs():
    import server
    token = server.author_override.set("44lead")
    try:
        assert server.with_author("/api/tests", {"title": "T"}) == {"title": "T", "createdBy": {"_id": "44lead"}}
        assert server.with_author("/api/tests", {"title": "T", "_id": "old"}) == {"title": "T", "_id": "old"}
        assert server.with_author("/api/questions/batch", [{"title": "a"}, {"title": "b", "_id": "x"}]) == [{"title": "a", "createdBy": {"_id": "44lead"}}, {"title": "b", "_id": "x"}]
        assert server.with_author("/api/something-else", {"title": "T"}) == {"title": "T"}
    finally:
        server.author_override.reset(token)
    assert server.with_author("/api/tests", {"title": "T"}) == {"title": "T"}


def test_lead_pushes_chosen_parts_and_the_package_publishes_when_all_are_there(monkeypatch):
    import json, types, server
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import test_incremental_sync as ti

    class Owned(ti.Platform):
        def __init__(self):
            super().__init__()
            self.product["createdBy"] = {"_id": "u1"}
        def store(self, table, obj, kind):
            return super().store(table, {"createdBy": {"_id": "u1"}, **obj}, kind)

    platform = Owned()
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Parts", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    who["u"] = USERS["boss"]
    c.post(f"{base}/decision", json={"action": "approve"})
    assert c.get(f"{base}/push-options").status_code == 403                      # the manager has no push options
    who["u"] = USERS["lead"]
    opts = c.get(f"{base}/push-options").json()
    assert {p["key"]: p["count"] for p in opts["parts"]} == {"reading": 1, "mcq": 2, "coding": 2, "tests": 3, "course": 1}
    with platform.patches():
        server.package_uploader = lambda: {"_id": "u1", "name": "Uploader"}
        pr.configure(server)

        def push(parts):
            platform.writes.clear()
            events = [json.loads(x) for x in c.post(f"{base}/push", json={"parts": parts, "newSeries": True}).text.splitlines()]
            assert events[-1]["kind"] == "success", events[-1]
            return list(platform.writes)

        assert push(["reading"]).count("page") == 1 and "question" not in platform.writes
        assert c.get(base).json()["status"] == "Approved"                        # a part is not the whole package
        w = push(["coding"]); assert w.count("question") == 2 and "page" not in w and "test" not in w
        w = push(["mcq"]); assert w.count("question") == 2 and "test" not in w
        assert c.post(f"{base}/push", json={"parts": ["nonsense"]}).status_code == 400
        assert c.get(f"{base}/push-options").json()["parts"][0]["pushed"] is True
        w = push(["tests"]); assert w.count("test") == 3
        assert c.get(base).json()["status"] == "Approved"
        w = push(["course"]); assert "course" in w
        assert c.get(base).json()["status"] == "Published"                       # every part is now on the platform
    pr.configure(None)


def test_lead_picks_the_existing_series_and_the_push_goes_into_it(monkeypatch):
    import json, types, course_package
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps({"manager": {"name": "Boss", "email": "boss@x.test"},
                                                        "contentLeads": [{"name": "Lead", "email": "lead@x.test", "bytexlId": "44lead"}]}))
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Pick", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    series = [{"_id": "s-fast", "title": "Backend Development using FastAPI", "createdBy": {"_id": "44lead", "name": "Lead"}},
              {"_id": "s-other", "title": "Backend Development in Go", "createdBy": {"_id": "someone-else", "name": "Else"}},
              {"_id": "s-tok", "title": "Backend Basics", "createdBy": {"_id": "token-owner", "name": "Token"}}]
    fake = types.SimpleNamespace(bytexl_get=lambda path: {"items": series}, package_uploader=lambda: {"_id": "token-owner"}, summarize=lambda r: {})
    pr.configure(fake)
    who["u"] = USERS["boss"]; assert c.get(f"{base}/target").status_code == 403
    who["u"] = USERS["lead"]
    first = c.get(f"{base}/target", params={"q": "backend dev"}).json()
    assert first["current"] is None and first["newTitle"]                              # nothing matches the ZIP's title, so a push would create a new series
    assert [x["id"] for x in first["results"]] == ["s-fast"]                           # only series the lead may use: not someone else's
    assert c.post(f"{base}/target", json={"readingId": "s-other"}).status_code == 400
    assert c.post(f"{base}/target", json={"readingId": "s-fast"}).json()["source"] == "chosen"
    assert c.get(f"{base}/target").json()["current"]["id"] == "s-fast"
    seen = []

    async def fake_run(api, raw, reading_id, progress, selected, owner, **kw):
        seen.append(reading_id)
    monkeypatch.setattr(course_package, "run", fake_run)
    who["u"] = USERS["boss"]; c.post(f"{base}/lessons/approve", json={"paths": [next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")["path"]]})
    who["u"] = USERS["lead"]
    path = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")["path"]
    c.post(f"{base}/lessons/push", json={"paths": [path]})
    assert seen == ["s-fast"]
    pr.configure(None)


def test_push_without_a_series_must_confirm_a_new_one_and_typos_are_suggested(monkeypatch):
    import json, types, course_package
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps({"manager": {"name": "Boss", "email": "boss@x.test"},
                                                        "contentLeads": [{"name": "Lead", "email": "lead@x.test", "bytexlId": "44lead"}]}))
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Zed", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    series = [{"_id": "s-fast", "title": "Backend Developement using FastAPI", "createdBy": {"_id": "44lead", "name": "Lead"}}]
    pr.configure(types.SimpleNamespace(bytexl_get=lambda path: {"items": series}, package_uploader=lambda: {"_id": "t"}, summarize=lambda r: {}))
    mine = {"s-fast": series[0]}
    assert [x["id"] for x in pr._similar("Backend Development with FastAPI", mine)] == ["s-fast"]   # the typo still looks alike
    assert pr._similar("Operating Systems", mine) == []
    seen = []

    async def fake_run(api, raw, reading_id, progress, selected, owner, **kw):
        seen.append(reading_id)
    monkeypatch.setattr(course_package, "run", fake_run)
    who["u"] = USERS["boss"]
    path = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")["path"]
    assert c.post(f"{base}/lessons/approve", json={"paths": [path]}).status_code == 200
    assert c.post(f"{base}/lessons/approve", json={"paths": [path]}).status_code == 200      # a second click adds nothing
    who["u"] = USERS["lead"]
    assert len(c.get("/studio/api/packages/notifications").json()) == 1              # one approval, heard once
    who["u"] = USERS["boss"]
    who["u"] = USERS["lead"]
    assert c.post(f"{base}/lessons/push", json={"paths": [path]}).status_code == 409           # no series chosen: it would silently create a second course
    assert seen == []
    assert c.post(f"{base}/lessons/push", json={"paths": [path], "newSeries": True}).status_code == 200
    assert seen == [""]
    pr.configure(None)


def test_a_comment_can_be_deleted_only_by_its_author_with_its_replies():
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Del", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    who["u"] = USERS["boss"]
    top = c.post(f"{base}/comments", json={"text": "Change title", "item": "", "version": 1}).json()
    who["u"] = USERS["lead"]
    reply = c.post(f"{base}/comments", json={"text": "ok", "parent": top["id"]}).json()
    assert c.delete(f"{base}/comments/{top['id']}").status_code == 403           # not the lead's comment
    who["u"] = USERS["boss"]
    assert c.delete(f"{base}/comments/nope").status_code == 404
    assert c.delete(f"{base}/comments/{top['id']}").status_code == 200
    assert c.get(base).json()["comments"] == []                                    # the reply went with it


def test_github_store_answers_at_once_and_writes_in_the_background():
    import threading, review_store
    gate, calls = threading.Event(), []

    class Resp:
        def __init__(self, code, body=None):
            self.status_code, self._b, self.content, self.text = code, body or {}, b"", ""
        def json(self):
            return self._b

    class Slow:
        headers = {}
        def request(self, method, url, **kw):
            if method == "PUT":
                gate.wait(5)
                calls.append(url)
                return Resp(201, {"content": {"sha": "s"}})
            return Resp(404)

    g = review_store.GitHubStore("o/r", "t")
    g.http = Slow()
    g.put("files/a.zip", b"zip-bytes", "m")                    # returns while GitHub is still busy
    assert g.get("files/a.zip") == b"zip-bytes" and calls == []   # and reads see it straight away
    gate.set()
    assert g.flush(5) and len(calls) == 1


def test_code_in_a_review_becomes_runnable_once_and_unrunnable_code_stays_plain():
    import types
    from fastapi import HTTPException
    c, who = make()
    pid = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"title": "Run", "send": "true"}).json()["id"]
    base = f"/studio/api/packages/{pid}"
    calls = []

    async def maker(payload):
        calls.append(payload["language"])
        if "bad_package" in payload["code"]:
            raise HTTPException(400, "The OneCompiler Python sandbox cannot import bad_package.")
        return {"embedUrl": "https://onecompiler.com/embed/abc" + str(len(calls))}
    pr.configure(types.SimpleNamespace(create_onecompiler_workspace=maker))
    who["u"] = USERS["boss"]
    # put two code blocks into the lesson through the manager's own edit
    key = next(i["key"] for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")
    md = "# T\n\n```python\nprint(1)\n```\n\ntext\n\n```python\nimport bad_package\n```\n"
    assert c.post(f"{base}/reading", json={"key": key, "markdown": md}).status_code == 200
    lesson = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")
    assert [e["pending"] for e in lesson["editors"]] == [True, True]          # not made yet: the page asks for them
    got = c.post(f"{base}/editors", params={"key": key}).json()["editors"]
    assert got[0]["url"].startswith("https://onecompiler.com/embed/") and got[1]["url"] == "" and not got[0]["pending"] and not got[1]["pending"]
    assert len(calls) == 2
    c.post(f"{base}/editors", params={"key": key})
    assert len(calls) == 2                                                    # reused, never made twice
    again = next(i for i in c.get(f"{base}/items").json()["items"] if i["type"] == "reading")
    assert again["editors"][0]["url"] == got[0]["url"] and again["editors"][0]["code"] == "print(1)"
    pr.configure(None)
