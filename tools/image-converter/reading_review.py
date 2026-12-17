"""Reviews that start from the platform: a reading series on ByteXL that no course page uses yet is Open.
A content lead sends it for review from here; the manager reviews it like any package; once approved, only the lessons
that changed are written back into the same series."""
import io
import json
import re
import threading
import uuid
import zipfile
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

import package_review as pr
import review_auth
import review_notify
import review_store
import studio

router = APIRouter(prefix="/studio/api/reading")
_api = {"m": None}
_lock = threading.RLock()
LINK = re.compile(r"/(?:reading|content)/([A-Za-z0-9]+)/")


def configure(module):
    _api["m"] = module


def platform():
    if _api["m"] is None:
        raise HTTPException(500, "The platform connection is not set up on this server.")
    return _api["m"]


def series_list(m):
    shared = getattr(m, "platform_lists", None)
    if shared:                       # the one saved copy of the platform lists: it answers at once, even right after the host woke up
        return shared()[0]
    import course_package
    return m.cached_list(("series",), lambda: course_package.listing(m.bytexl_get("/api/content/v2/list?pageSize=10000")), stale=True)


def used_series(m):
    """The ids of every reading series some course page already links to."""
    shared = getattr(m, "platform_lists", None)
    if shared:
        return shared()[2]
    used = set()
    for course in m.courses_cached():
        for module in course.get("modules") or []:
            for topic in module.get("topics") or []:
                for sub in topic.get("subTopics") or []:
                    if sub.get("topicType") == "readingMaterial":
                        hit = LINK.search(sub.get("data") or "")
                        if hit:
                            used.add(hit.group(1))
    return used


def review_of(series_id):
    """The review that is still running for this series, if any."""
    found = [r for r in pr.records().values() if r.get("source") == "platform" and r.get("readingId") == series_id and r["status"] != pr.PUBLISHED]
    return max(found, key=lambda r: r["updated"], default=None)


def published_through_review():
    return {r.get("readingId") for r in pr.records().values() if r.get("source") == "platform" and r["status"] == pr.PUBLISHED}


_claims = {"data": None}


def claims():
    """Series a lead took over from someone else: {series id: {email, name}}. Kept in memory: the list is only ever changed here."""
    if _claims["data"] is None:
        out = {}
        paths = review_store.store().list("claims/")
        for raw in review_store.read_many(paths):
            if raw:
                c = json.loads(raw)
                out[c["id"]] = c
        _claims["data"] = out
    return dict(_claims["data"])


def bytexl_id(user):
    try:
        return str(next((p for p in review_auth.team() if p["email"] == user["email"]), {}).get("bytexlId") or "")
    except Exception:
        return ""


def made_by(x, uid):
    """Created by this ByteXL user, or listed among the series' authors."""
    if not uid:
        return False
    c = x.get("createdBy") or {}
    return (c.get("_id") if isinstance(c, dict) else c) == uid or any((a or {}).get("_id") == uid for a in x.get("authors") or [] if isinstance(a, dict))


def series_row(x, r=None, claimed=False, in_course=False, reviewed=False):
    return dict(inCourse=in_course, reviewed=reviewed, id=x["_id"], title=x.get("title") or "", owner=creator_name(x), lessons=x.get("topicCount") or 0, chapters=x.get("chapterCount") or 0,
                updated=x.get("lastUpdatedAt") or "", status=r["status"] if r else "Open", reviewId=r["id"] if r else "",
                sentBy=r["ownerName"] if r else "", claimed=claimed)


@router.get("/mine")
def my_open_series(user=Depends(studio.who)):
    """The lead's own Open list: every series they created or took over that is not in a review right now. Ones a course page already uses are marked."""
    if pr.is_manager(user):
        return dict(rows=[])
    m = platform()
    used, done = used_series(m), published_through_review()
    uid, taken = bytexl_id(user), claims()
    rows = []
    for x in series_list(m):
        sid = x["_id"]
        if review_of(sid):
            continue
        claim = taken.get(sid)
        if claim:
            if claim["email"] == user["email"]:
                rows.append(series_row(x, claimed=True, in_course=sid in used, reviewed=sid in done))
        elif made_by(x, uid):
            rows.append(series_row(x, in_course=sid in used, reviewed=sid in done))
    rows.sort(key=lambda r: (r["inCourse"], r["title"].casefold()))   # ones no course page uses yet come first
    return dict(rows=rows)


@router.post("/{series_id}/claim")
def take_over(series_id: str, user=Depends(studio.who)):
    """Take a series someone else made into your own Open list."""
    if pr.is_manager(user):
        raise HTTPException(403, "Only content leads take over reading material.")
    m = platform()
    series = next((x for x in series_list(m) if x["_id"] == series_id), None)
    if not series:
        raise HTTPException(404, "That series is not on the platform.")
    r = review_of(series_id)
    if r and r["ownerEmail"] != user["email"]:
        raise HTTPException(409, f"{r['ownerName']} already has this series in review.")
    _claims["data"] = None
    review_store.store().put(f"claims/{series_id}.json", json.dumps(dict(id=series_id, email=user["email"], name=user["name"], at=pr.now())).encode(), f"{user['name']} took over {series.get('title')}")
    return series_row(series, claimed=True)


@router.delete("/{series_id}/claim")
def release(series_id: str, user=Depends(studio.who)):
    c = claims().get(series_id)
    if not c or c["email"] != user["email"]:
        raise HTTPException(404, "You have not taken this series over.")
    _claims["data"] = None
    review_store.store().delete(f"claims/{series_id}.json")
    return dict(ok=True)


def creator_name(x):
    c = x.get("createdBy") or {}
    return c.get("name", "") if isinstance(c, dict) else ""


@router.get("/open")
def open_series(q: str = "", user=Depends(studio.who)):
    """Every reading series on the platform, the lead's own first, with whether it is in a review or a course page."""
    m = platform()
    used, done = used_series(m), published_through_review()
    words = re.findall(r"[a-z0-9]+", q.lower())
    uid, taken = bytexl_id(user), claims()
    rows = []
    for x in series_list(m):
        title = x.get("title") or ""
        if words and not all(w in title.lower() or w in creator_name(x).lower() for w in words):
            continue
        r = review_of(x["_id"])
        claim = taken.get(x["_id"])
        rows.append(dict(series_row(x, r, in_course=x["_id"] in used, reviewed=x["_id"] in done), mine=(claim["email"] == user["email"]) if claim else made_by(x, uid)))
    rows.sort(key=lambda r: (not r["mine"], r["status"] != "Open", r["inCourse"], r["title"].casefold()))
    return dict(total=len(rows), rows=rows[:60])


def safe(name):
    return re.sub(r"[\\/:*?\"<>|\r\n]+", "-", name or "").strip() or "Untitled"


def snapshot(m, series_id):
    """The series as it is on the platform, written as a Template ZIP with the reading folder. Returns (title, zip bytes)."""
    import course_package
    from openpyxl import load_workbook
    content = m.fetch_content(series_id)
    title = content.get("title") or "Reading series"
    pages = [(s, p) for s in content.get("contentSections") or [] for p in s.get("contentPages") or [] if (p.get("title") or "").strip()]
    if not pages:
        raise HTTPException(409, "This series has no lessons yet, so there is nothing to review.")
    texts = course_package.pmap(lambda sp: (m.fetch_content_page(sp[1]["_id"]).get("markdown") or ""), pages, workers=24)   # the page reads are waiting on the platform, so many at once
    with zipfile.ZipFile(Path(__file__).parent / "packages" / "full.zip") as z:
        book = load_workbook(io.BytesIO(z.read("course.xlsx")))
    for row in book["Setup"].iter_rows(min_row=2):
        if row[0].value == "courseTitle":
            row[1].value = title
        if row[0].value == "testPrefix":
            row[1].value = title
        if row[0].value == "buildCourse":
            row[1].value = "FALSE"
    for name in ("Taxonomy", "MCQs", "Coding", "Tests", "Course outline"):
        if book[name].max_row > 1:
            book[name].delete_rows(2, book[name].max_row)
    out = io.BytesIO()
    files = {}
    order = {}
    for (section, page), text in zip(pages, texts):
        sec = section.get("title") or "Lessons"
        unit_no = re.match(r"\s*(\d+)\s*[.\-:–]", sec)
        unit = f"Unit {unit_no.group(1)}" if unit_no else sec   # the platform numbers sections 1.1, 1.2, 2.1 …: the first number is the unit
        number = order.setdefault(sec, len(order) + 1)
        folder = f"reading/{number:02d} - {safe(sec)}"
        path = f"{folder}/{sum(1 for p in files if p.startswith(folder)) + 1:02d} - {safe(page['title'])}.md"
        files[path] = text
        book["Course outline"].append([unit, sec, sec, page["title"], path, None])
    book.save(out)
    wrapped = io.BytesIO()
    with zipfile.ZipFile(wrapped, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("course.xlsx", out.getvalue())
        for path, text in files.items():
            z.writestr(path, text)
    return title, wrapped.getvalue()


def digests(r, version):
    return {i["path"]: i["digest"] for i in pr.items_for(r, version)[1] if i["type"] == "reading" and i.get("digest")}


@router.post("/{series_id}/review", status_code=201)
def send_for_review(series_id: str, user=Depends(studio.who)):
    """A content lead sends a series for review: the lessons are copied from the platform as they stand now."""
    if pr.is_manager(user):
        raise HTTPException(403, "Only content leads send reading material for review.")
    m = platform()
    with _lock:
        r = review_of(series_id)
        if r and r["ownerEmail"] != user["email"]:
            raise HTTPException(409, f"{r['ownerName']} already has this series in review.")
        if r and r["status"] == pr.OPEN:
            raise HTTPException(409, "This series is already with the manager.")
    title, raw = snapshot(m, series_id)
    with _lock:
        r = review_of(series_id)
        if r and r["status"] == pr.OPEN:
            raise HTTPException(409, "This series is already with the manager.")
        if r:
            edited = [p for p, d in digests(r, r["version"]).items() if r.get("baseline", {}).get(p) != d]
            if edited:
                raise HTTPException(409, f"{len(edited)} lesson(s) were edited in this review and are not on the platform. Use Send back for review, or the new text on the platform is lost.")
            pr.add_version(r, user, raw, f"{safe(title)}.zip")
            r["status"] = pr.OPEN
            r.pop("approvedVersion", None)
            r.pop("approvedSha256", None)
            pr.history(r, user, "Sent for review", f"Version {r['version']}, copied from the platform")
        else:
            r = dict(id=uuid.uuid4().hex[:12], title=title[:140], kind="", status=pr.OPEN, due="", version=0, versions=[], comments=[], history=[],
                     ownerEmail=user["email"], ownerName=user["name"], updated=pr.now(), source="platform", readingId=series_id)
            pr.add_version(r, user, raw, f"{safe(title)}.zip")
            pr.history(r, user, "Created", "Copied from the platform")
            pr.history(r, user, "Sent for review", "Version 1")
        r["baseline"] = digests(r, r["version"])
        pr.save(r, f"{r['title']}: sent for review from the platform")
        review_notify.notify("sent", r, user)
    return pr.row(r)
