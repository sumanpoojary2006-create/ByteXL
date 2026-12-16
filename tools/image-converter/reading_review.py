"""Reviews that start from the platform: a reading series on ByteXL that no course page uses yet is Open.
A content lead sends it for review from here; the manager reviews it like any package; once approved, only the lessons
that changed are written back into the same series."""
import io
import re
import threading
import uuid
import zipfile
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

import package_review as pr
import review_notify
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
    import course_package
    return m.cached_list(("series",), lambda: course_package.listing(m.bytexl_get("/api/content/v2/list?pageSize=10000")))


def used_series(m):
    """The ids of every reading series some course page already links to."""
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


def creator_name(x):
    c = x.get("createdBy") or {}
    return c.get("name", "") if isinstance(c, dict) else ""


@router.get("/open")
def open_series(q: str = "", user=Depends(studio.who)):
    """Reading series on the platform that no course page uses: open, or already in a review."""
    m = platform()
    used = used_series(m) | published_through_review()
    words = re.findall(r"[a-z0-9]+", q.lower())
    rows = []
    for x in series_list(m):
        if x["_id"] in used:
            continue
        title = x.get("title") or ""
        if words and not all(w in title.lower() or w in creator_name(x).lower() for w in words):
            continue
        r = review_of(x["_id"])
        rows.append(dict(id=x["_id"], title=title, owner=creator_name(x), lessons=x.get("topicCount") or 0, chapters=x.get("chapterCount") or 0,
                         updated=x.get("lastUpdatedAt") or "", status=r["status"] if r else "Open", reviewId=r["id"] if r else "",
                         sentBy=r["ownerName"] if r else ""))
    rows.sort(key=lambda r: (r["status"] != "Open", r["title"].casefold()))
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
    texts = course_package.pmap(lambda sp: (m.fetch_content_page(sp[1]["_id"]).get("markdown") or ""), pages)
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
        number = order.setdefault(sec, len(order) + 1)
        folder = f"reading/{number:02d} - {safe(sec)}"
        path = f"{folder}/{sum(1 for p in files if p.startswith(folder)) + 1:02d} - {safe(page['title'])}.md"
        files[path] = text
        book["Course outline"].append([sec, sec, sec, page["title"], path, None])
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
    if series_id in used_series(m) | published_through_review():
        raise HTTPException(409, "This series is already published: a course page uses it, or its review was uploaded.")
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
