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


def test_lead_can_delete_own_package_but_not_a_published_one():
    c, who = make()
    r = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip(), "application/zip")}, data={"send": "true"}).json()
    pid = r["id"]
    who["u"] = USERS["boss"]
    assert c.delete(f"/studio/api/packages/{pid}").status_code == 403
    who["u"] = USERS["other"]
    assert c.delete(f"/studio/api/packages/{pid}").status_code == 404
    who["u"] = USERS["lead"]
    assert c.delete(f"/studio/api/packages/{pid}").json() == {"deleted": pid}
    assert c.get(f"/studio/api/packages/{pid}").status_code == 404 and c.get("/studio/api/packages").json() == []
    pr._records["data"] = None
    assert c.get("/studio/api/packages").json() == []          # gone from the store too
    r2 = c.post("/studio/api/packages", files={"file": ("p.zip", question_zip("v"), "application/zip")}, data={"send": "true"}).json()
    who["u"] = USERS["boss"]
    c.post(f"/studio/api/packages/{r2['id']}/decision", json={"action": "approve"})
    who["u"] = USERS["lead"]
    c.get(f"/studio/api/packages/{r2['id']}/file", params={"publish": "true"})
    assert c.post(f"/studio/api/packages/{r2['id']}/published").json()["status"] == "Published"
    assert c.delete(f"/studio/api/packages/{r2['id']}").status_code == 409


def test_review_events_notify_the_right_person(monkeypatch):
    import json
    import review_notify
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps({"manager": {"name": "Boss", "email": "boss@x.test"},
                                                        "contentLeads": [{"name": "Lead", "email": "lead@x.test"}]}))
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
