"""Dashboard data for the signed-in Content Studio: a person's own numbers and the team leaderboards."""
import bisect
import os
import threading
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Request

import review_auth
import sync_ledger

router = APIRouter(prefix="/studio/api")
_fetch = {}
_lock = threading.Lock()
_cache = {"at": 0.0, "data": None}
TTL_SECONDS = 300


def configure(**functions):
    _fetch.update(functions)


def dev_enabled():
    """Local testing only. Never set on a deployed host: it lets a roster email sign in without proof."""
    return os.getenv("STUDIO_DEV_LOGIN") == "1"


def auth_required():
    return dev_enabled() or review_auth.public_config()["ready"]


def who(request: Request):
    if dev_enabled() and request.headers.get("x-studio-email"):
        email = request.headers["x-studio-email"].strip().lower()
        person = next((p for p in review_auth.team() if p["email"] == email), None)
        if not person:
            raise HTTPException(403, "This email is not on the team.")
        return dict(person, id="dev")
    return review_auth.identity(request)


def actor(request: Request):
    """The signed-in email for upload endpoints. Empty only while no sign-in is configured at all."""
    return who(request)["email"] if auth_required() else ""


def listing(response):
    if isinstance(response, list):
        return [x for x in response if isinstance(x, dict)]
    if isinstance(response, dict):
        return [x for x in (response.get("items") or response.get("data") or []) if isinstance(x, dict)]
    return []


def recent_months(count=12):
    now = datetime.now(timezone.utc)
    year, month = now.year, now.month
    months = []
    for _ in range(count):
        months.append(f"{year:04d}-{month:02d}")
        month -= 1
        if month == 0:
            year, month = year - 1, 12
    return months[::-1]


def blank():
    return dict(names=set(), questions=0, mcq=0, coding=0, tests=0, courses=0, readings=0, series=0, months=Counter())


def id_key(value):
    """ByteXL ids grow with time, so shorter-then-alphabetical order is creation order."""
    return (len(value), value)


def build_board():
    """Everyone's figures, keyed by ByteXL user id. Uses the light list endpoints that answer in seconds."""
    people = defaultdict(blank)
    tests = listing(_fetch["get"]("/api/tests?builderListView=true"))
    anchors = sorted((id_key(t["_id"]), str(t["created"])[:7]) for t in tests if t.get("_id") and t.get("created"))
    keys = [a[0] for a in anchors]

    def month_of(identifier):
        if not anchors:
            return ""
        at = min(bisect.bisect_left(keys, id_key(identifier)), len(anchors) - 1)
        return anchors[at][1]

    def person(creator):
        creator = creator if isinstance(creator, dict) else {}
        entry = people[creator.get("_id") or "unattributed"]
        if creator.get("name"):
            entry["names"].add(creator["name"])
        return entry

    question_total = 0
    kinds, levels, subjects, by_month = Counter(), Counter(), Counter(), Counter()
    for question in _fetch["stream"]("/api/questions?status=published&summaryScreen=true"):
        question_total += 1
        entry = person(question.get("createdBy"))
        entry["questions"] += 1
        if question.get("type") == "multipleChoice":
            entry["mcq"] += 1
        elif question.get("type") == "coding":
            entry["coding"] += 1
        kinds[question.get("type") or "other"] += 1
        levels[question.get("difficulty") or "unspecified"] += 1
        for name in (question.get("subjects") or ["(no subject)"]):
            subjects[str(name)] += 1
        if question.get("_id"):
            entry["months"][month_of(question["_id"])] += 1
            by_month[month_of(question["_id"])] += 1
    for test in tests:
        person(test.get("createdBy"))["tests"] += 1
    series = listing(_fetch["get"]("/api/content/v2/list?pageSize=10000"))
    readings = 0
    for item in series:
        entry = person(item.get("createdBy"))
        entry["series"] += 1
        entry["readings"] += int(item.get("topicCount") or 0)
        readings += int(item.get("topicCount") or 0)
    courses = listing(_fetch["get"]("/api/courses"))
    for course in courses:
        creator = course.get("createdBy")
        entry = people[(creator.get("_id") if isinstance(creator, dict) else creator) or "unattributed"]
        entry["courses"] += 1
    return dict(people=people, totals=dict(questions=question_total, courses=len(courses), tests=len(tests), readings=readings),
                qbank=dict(kinds=dict(kinds), levels=dict(levels), subjects=dict(subjects), months=dict(by_month)),
                builtAt=time.time(), asOf=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))


def quick_questions():
    """The question-bank figures from the numbers already warmed for the dashboard, or None before they exist."""
    with _lock:
        data, at = _cache["data"], _cache["at"]
    q = (data or {}).get("qbank")
    if not q:
        return None
    kinds, levels, subjects = q["kinds"], q["levels"], q["subjects"]
    total = sum(kinds.values())
    months = sorted(q["months"])[-12:]
    return dict(total=total, archived=None, mcq=kinds.get("multipleChoice", 0), coding=kinds.get("coding", 0), descriptive=kinds.get("descriptive", 0),
                difficulty=[dict(label=k, value=levels.get(k, 0)) for k in ("easy", "medium", "hard", "unspecified")],
                subjects=[dict(label=k, value=v) for k, v in sorted(subjects.items(), key=lambda kv: -kv[1])[:12]], subjectCount=len(subjects),
                months=[dict(label=m, value=q["months"][m]) for m in months if m], explained=None,
                generatedAt=data.get("asOf"), cached=True, ageSeconds=int(time.time() - at), quick=True)


_refreshing = {"on": False}


def is_refreshing():
    return _refreshing["on"]


def refresh_seconds():
    return int(time.time() - _refreshing.get("since", time.time())) if _refreshing["on"] else 0


def refresh_in_background():
    def work():
        try:
            with _build_lock:
                fresh = build_board()
            with _lock:
                _cache.update(data=fresh, at=time.time())
        except Exception:
            pass
        finally:
            _refreshing["on"] = False
    if not _refreshing["on"]:
        _refreshing["on"] = True
        _refreshing["since"] = time.time()
        threading.Thread(target=work, daemon=True).start()


_build_lock = threading.Lock()


def board(force=False):
    """Instant from cache. Stale numbers are served at once while a fresh build runs behind them."""
    with _lock:
        data, age = _cache["data"], time.time() - _cache["at"]
        if data and not force and age <= TTL_SECONDS:
            return data
        if data:
            refresh_in_background()
            return data
    with _build_lock:  # one build at a time: two at once would double the memory
        with _lock:
            if _cache["data"]:
                return _cache["data"]
        fresh = build_board()
        with _lock:
            _cache.update(data=fresh, at=time.time())
            return fresh


def _safe(fn):
    try:
        fn()
    except Exception:
        pass


def warm():
    """Start building fresh numbers when the server starts, so nobody opens a dashboard that is weeks old."""
    threading.Thread(target=lambda: _safe(picker_lists), daemon=True).start()
    refresh_in_background()


def freshness(data):
    return dict(asOf=data.get("asOf", ""), refreshing=_refreshing["on"])


def match(name, names):
    """Pick the ByteXL name a roster name refers to: exact, else a first name only one author has."""
    lowered = {n.casefold(): n for n in names}
    if name.casefold() in lowered:
        return lowered[name.casefold()], False
    first = name.split()[0].casefold()
    hits = [n for n in names if n.split() and n.split()[0].casefold() == first]
    return (hits[0], True) if len(hits) == 1 else (None, False)


def resolve(person, data):
    """Find the ByteXL user a roster person is. An explicit byteXLName in the roster wins; otherwise an exact
    name match on any name that user has appeared under, then a first name that only one user has."""
    wanted = (person.get("byteXLName") or person["name"]).casefold()
    named = [(key, entry) for key, entry in data["people"].items() if key != "unattributed" and entry["names"]]
    exact = [key for key, entry in named if wanted in {n.casefold() for n in entry["names"]}]
    if exact:
        return max(exact, key=lambda k: data["people"][k]["questions"] + data["people"][k]["tests"]), False
    first = wanted.split()[0]
    hits = [key for key, entry in named if any(n.split() and n.split()[0].casefold() == first for n in entry["names"])]
    return (hits[0], True) if len(hits) == 1 else (None, False)


def figures(entry, months):
    return dict(questions=entry["questions"], mcq=entry["mcq"], coding=entry["coding"], tests=entry["tests"],
                courses=entry["courses"], readings=entry["readings"],
                trend=[entry["months"].get(m, 0) for m in months])


def recent_syncs(email, limit=4):
    rows = []
    for path in sync_ledger.directory().glob("*.json"):
        try:
            ledger = sync_ledger.load_path(path)
        except (OSError, ValueError):
            continue
        for run in ledger.get("history", []):
            if run.get("by") == email:
                rows.append(dict(at=run["at"], course=ledger.get("title", ""), summary=run.get("summary", {})))
    return sorted(rows, key=lambda r: r["at"], reverse=True)[:limit]


@router.get("/config")
def config():
    return dict(review_auth.public_config(), dev=dev_enabled())


@router.get("/me")
def me(user=Depends(who)):
    return dict(name=user["name"], email=user["email"], role=user["role"])


@router.get("/metrics/me")
def my_metrics(refresh: bool = False, user=Depends(who)):
    data = board(refresh)
    months = recent_months()
    key, fuzzy = resolve(user, data)
    name = sorted(data["people"][key]["names"])[0] if key else None
    mine = figures(data["people"][key] if key else blank(), months)
    leads = [p for p in review_auth.team() if p["role"] == "author"]
    standings = []
    for person in leads:
        found, _ = resolve(person, data)
        standings.append((person["email"], data["people"][found] if found else None))
    def rank(field):
        order = sorted(standings, key=lambda row: -(row[1][field] if row[1] else 0))
        return next((i + 1 for i, row in enumerate(order) if row[0] == user["email"]), None)
    return dict(freshness(data), name=user["name"], matchedAs=name, fuzzy=fuzzy, months=months, mine=mine,
                rank=dict(questions=rank("questions"), courses=rank("courses"), of=len(leads)),
                syncs=recent_syncs(user["email"]))


@router.get("/metrics/overall")
def overall(refresh: bool = False, user=Depends(who)):
    data = board(refresh)
    months = recent_months()
    leads, trend = [], [0] * len(months)
    for person in review_auth.team():
        if person["role"] != "author":
            continue
        found, _ = resolve(person, data)
        row = figures(data["people"][found], months) if found else None
        leads.append(dict(name=person["name"], **(row or dict(questions=0, mcq=0, coding=0, tests=0, courses=0, readings=0, trend=[0] * len(months)))))
        if row:
            trend = [a + b for a, b in zip(trend, row["trend"])]
    return dict(freshness(data), totals=data["totals"], months=months, leads=leads, trend=trend)


_picker = {"at": 0.0, "data": None}
_picker_lock = threading.Lock()


def picker_lists():
    """The reading series and course titles behind the picker, fetched together and kept for a few minutes."""
    with _picker_lock:
        if _picker["data"] and time.time() - _picker["at"] < 300:
            return _picker["data"]
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(2) as pool:
            a = pool.submit(lambda: listing(_fetch["get"]("/api/content/v2/list?pageSize=10000")))
            b = pool.submit(lambda: listing(_fetch["get"]("/api/courses")))
            series, courses = a.result(), b.result()
        titles = {" ".join(str(c.get("title") or "").split()).casefold() for c in courses}
        _picker.update(at=time.time(), data=(series, titles))
        return _picker["data"]


def clear_picker():
    with _picker_lock:
        _picker["data"] = None


@router.get("/courses")
def courses_for_picker(scope: str = "mine", user=Depends(who)):
    """Reading series a person can sync into. 'mine' is the ones they authored on ByteXL."""
    series, titles = picker_lists()
    creators = {(i.get("createdBy") or {}).get("name") for i in series}
    for item in series:
        creators.update(a.get("name") for a in item.get("authors") or [])
    mine, _ = match(user.get("byteXLName") or user["name"], [c for c in creators if c])
    rows = []
    for item in series:
        if not item.get("_id") or not item.get("title"):
            continue
        names = {(item.get("createdBy") or {}).get("name")} | {a.get("name") for a in item.get("authors") or []}
        if scope != "all" and not (mine and mine in names):
            continue
        rows.append(dict(id=item["_id"], title=item["title"], topics=int(item.get("topicCount") or 0),
                         chapters=int(item.get("chapterCount") or 0), updated=item.get("lastUpdatedAt") or "",
                         course=" ".join(item["title"].split()).casefold() in titles))
    return dict(items=sorted(rows, key=lambda r: r["updated"], reverse=True), matchedAs=mine)
