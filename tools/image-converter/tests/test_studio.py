"""Signed-in dashboard: roster-only access, name matching and the person's own figures."""
import json

import pytest
from fastapi.testclient import TestClient

import server
import studio

TEAM = {"manager": {"name": "Manny", "email": "manny@example.com"},
        "contentLeads": [{"name": "Asha Rao", "email": "asha@example.com"},
                         {"name": "Jai Gupta", "email": "jai@example.com"}]}


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("STUDIO_DEV_LOGIN", "1")
    monkeypatch.setenv("REVIEW_TEAM_JSON", json.dumps(TEAM))
    studio._cache.update(at=0.0, data=None)
    def build_now():
        fresh = studio.build_board()
        studio._cache.update(data=fresh, at=__import__("time").time())
    monkeypatch.setattr(studio, "refresh_in_background", build_now)   # the real one runs in a thread; tests want its result at once
    studio._refreshing.update(on=False, error="", failedAt=0)
    asha, jai = {"_id": "u1", "name": "Asha Rao"}, {"_id": "u2", "name": "Jai Gupta"}
    def fetch(path):
        if "questions" in path:
            return [{"_id": "45aa1", "type": "multipleChoice", "createdBy": asha}, {"_id": "45aa2", "type": "coding", "createdBy": asha},
                    {"_id": "45aa3", "type": "multipleChoice", "createdBy": asha}, {"_id": "45aa4", "type": "multipleChoice", "createdBy": jai},
                    {"_id": "45aa5", "type": "multipleChoice"}]
        if "tests" in path:
            return [{"_id": "45aa0", "created": "2026-12-01T00:00:00Z", "createdBy": asha},
                    {"_id": "45zz9", "created": "2026-12-20T00:00:00Z", "createdBy": {"_id": "u2", "name": "Jai Bytexl"}}]
        if "content" in path:
            return {"items": [{"createdBy": asha, "topicCount": 7}]}
        return [{"createdBy": {"_id": "u1"}}, {"createdBy": {"_id": "u1"}}, {"createdBy": {"_id": "u2"}}]
    studio.configure(get=fetch, stream=lambda path: iter(fetch(path)))
    return TestClient(server.app)


def login(email):
    return {"X-Studio-Email": email}


def test_only_roster_emails_get_in(client):
    assert client.get("/studio/api/me", headers=login("stranger@example.com")).status_code == 403
    assert client.get("/studio/api/metrics/me").status_code in (401, 503)
    assert client.get("/studio/api/me", headers=login("ASHA@example.com")).json()["name"] == "Asha Rao"


def test_my_numbers_come_from_my_own_authorship(client):
    mine = client.get("/studio/api/metrics/me", headers=login("asha@example.com")).json()
    assert mine["mine"]["questions"] == 3 and mine["mine"]["mcq"] == 2 and mine["mine"]["coding"] == 1
    assert mine["mine"]["courses"] == 2 and mine["mine"]["tests"] == 1 and mine["mine"]["readings"] == 7
    assert mine["rank"] == {"questions": 1, "courses": 1, "of": 2}


def test_one_person_under_two_names_is_one_person(client):
    jai = client.get("/studio/api/metrics/me", headers=login("jai@example.com")).json()
    assert jai["fuzzy"] is False and jai["mine"]["questions"] == 1 and jai["mine"]["tests"] == 1 and jai["mine"]["courses"] == 1


def test_question_months_follow_the_creation_order_of_ids(client):
    mine = client.get("/studio/api/metrics/me", headers=login("asha@example.com")).json()
    assert sum(mine["mine"]["trend"]) == 3 and mine["mine"]["trend"][-1] == 3


def test_overall_lists_only_the_content_leads(client):
    data = client.get("/studio/api/metrics/overall", headers=login("manny@example.com")).json()
    assert [row["name"] for row in data["leads"]] == ["Asha Rao", "Jai Gupta"]


def test_each_sync_is_recorded_against_the_signed_in_email(client, tmp_path):
    import sync_ledger
    sync_ledger.save("Demo course", sync_ledger.empty("Demo course"), {"created": 2}, by="asha@example.com")
    assert studio.recent_syncs("asha@example.com")[0]["summary"] == {"created": 2}
    assert studio.recent_syncs("jai@example.com") == []


def test_preview_streams_its_steps_and_honours_the_editor_switch(client, monkeypatch):
    import json
    import course_package
    seen = {}

    async def fake_run(api, raw, reading_id, progress, selected=None, owner=None, **kw):
        seen.update(kw)
        course_package.activity("Comparing lessons")
        kw["report"].append(dict(stage="reading", title="Lesson", action="created", reason="New reading"))

    monkeypatch.setattr(course_package, "run", fake_run)
    zipped = open("packages/full.zip", "rb").read()
    res = client.post("/packages/preview", headers=login("asha@example.com"), files={"file": ("full.zip", zipped)}, data={"editors": "false"})
    events = [json.loads(line) for line in res.text.splitlines() if line]
    kinds = [e["kind"] for e in events]
    assert kinds[0] == "step" and "found" in kinds and kinds[-1] == "result"
    assert events[-1]["planned"] is True and events[-1]["items"][0]["title"] == "Lesson"
    assert seen["editors"] is False


def test_a_host_that_woke_up_answers_from_the_saved_numbers_and_the_saved_list(client, tmp_path, monkeypatch):
    import review_store
    review_store.use(review_store.LocalStore(tmp_path))
    try:
        built = studio.build_board()
        studio.save_snapshot(built)
        studio._cache.update(at=0.0, data=None)
        assert studio.load_snapshot() is True
        again = studio._cache["data"]
        assert again["totals"] == built["totals"] and again["people"]["u1"]["questions"] == 3
        assert again["people"]["u1"]["names"] == {"Asha Rao"} and dict(again["people"]["u1"]["months"]) == dict(built["people"]["u1"]["months"])
        # the saved numbers are served as they are: no 245 MB read is started for them
        monkeypatch.setattr(studio, "TTL_SECONDS", 10 ** 9)
        studio._cache["at"] = __import__("time").time()
        assert studio.board()["totals"]["questions"] == built["totals"]["questions"]
        # the course list: saved once, served at once on the next cold start, then replaced behind the scenes
        studio.clear_picker()
        studio._picker_fresh["skip"] = False
        studio._picker_build()
        studio._picker.update(at=0.0, data=None)
        got = studio.picker_lists()
        assert got[0] and isinstance(got[1], set) and isinstance(got[2], set)
    finally:
        studio._picker.update(at=0.0, data=None)
        review_store.use(None)


def test_an_expired_small_list_is_served_at_once_and_replaced_behind_it(monkeypatch):
    import threading
    import time
    server._LIST_CACHE.clear()
    calls, release = [], threading.Event()

    def build():
        calls.append(1)
        if len(calls) > 1:
            release.wait(5)
        return [len(calls)]
    assert server.cached_list(("series",), build, stale=True) == [1]
    server._LIST_CACHE[("series",)] = (time.time() - 10_000, [1])
    assert server.cached_list(("series",), build, stale=True) == [1]          # answered without waiting for the second download
    release.set()
    for _ in range(50):
        if server._LIST_CACHE[("series",)][1] == [2]:
            break
        time.sleep(0.02)
    assert server.cached_list(("series",), build, stale=True) == [2]
    # a big list is not kept once it expires
    server._LIST_CACHE[("big",)] = (time.time() - 10_000, ["x"])
    assert server.cached_list(("big",), lambda: ["fresh"]) == ["fresh"]


def test_a_cold_host_shows_the_small_lists_at_once_and_never_a_wrong_zero_for_questions(client, monkeypatch):
    studio._cache.update(at=0.0, data=None)
    started = []
    monkeypatch.setattr(studio, "refresh_in_background", lambda: started.append(1))   # the big read has not finished
    mine = client.get("/studio/api/metrics/me", headers=login("asha@example.com")).json()
    assert started == [1]
    assert mine["pending"] is True and mine["mine"]["questions"] is None and mine["mine"]["mcq"] is None
    assert mine["mine"]["tests"] == 1 and mine["mine"]["readings"] == 7 and mine["rank"]["questions"] is None
    overall = client.get("/studio/api/metrics/overall", headers=login("manny@example.com")).json()
    assert overall["pending"] is True and all(row["questions"] is None for row in overall["leads"])


def test_a_failed_read_is_reported_and_is_not_retried_in_a_loop(client, monkeypatch):
    studio._cache.update(at=0.0, data=None)
    monkeypatch.undo()
    calls = []

    def broken(path):
        calls.append(path)
        raise RuntimeError("proxy aborted")
    monkeypatch.setenv("STUDIO_DEV_LOGIN", "1")
    studio._refreshing.update(on=False, error="", failedAt=0)
    studio.configure(get=lambda p: [], stream=broken)
    studio.refresh_in_background()
    for _ in range(100):
        if not studio.is_refreshing():
            break
        __import__("time").sleep(0.02)
    assert "proxy aborted" in studio.last_error() and len(calls) == 1
    studio.ensure_building()                      # a build failed a moment ago: asking again does not start another
    assert not studio.is_refreshing() and len(calls) == 1
