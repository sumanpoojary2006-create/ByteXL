"""Remember what each course upload already published so the next run only does the difference.

One small JSON file per course title. It stores fingerprints (never content), the ByteXL ids that
were created, and a short history of past runs. ByteXL stays the source of truth for existence:
the engine always re-checks the platform and treats this ledger only as "what did I last send".
"""
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def directory():
    return Path(os.environ.get("SYNC_STATE_DIR") or Path(__file__).parent / "sync_state")


def digest(value):
    """Short stable fingerprint of any JSON-able value."""
    blob = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def _path(title):
    key = re.sub(r"\s+", " ", str(title or "")).strip().casefold()
    return directory() / (hashlib.sha1(key.encode("utf-8")).hexdigest()[:20] + ".json")


def empty(title):
    return dict(title=title, readingId="", courseId="", lessons={}, questions={}, taxonomy="",
                tests={}, course="", history=[])


def load_path(path):
    return {**empty(""), **json.loads(Path(path).read_text(encoding="utf-8"))}


def _remote_name(title):
    return "ledger/" + _path(title).name


def _remote():
    """The private GitHub store, when one is configured. This server's own disk is wiped on every redeploy, so the ledger is kept there too."""
    try:
        import review_store
        found = review_store.store()
        return found if isinstance(found, review_store.GitHubStore) else None
    except Exception:
        return None


def load(title):
    try:
        data = json.loads(_path(title).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = None
        remote = _remote()
        if remote is not None:
            try:
                raw = remote.get(_remote_name(title))
                data = json.loads(raw.decode("utf-8")) if raw else None
            except Exception:
                data = None
        if data is None:
            return empty(title)
    return {**empty(title), **data}


def save(title, ledger, summary=None, by=""):
    ledger = {**ledger, "title": title}
    if summary is not None:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        ledger["history"] = (ledger.get("history", []) + [dict(at=stamp, summary=summary, by=by)])[-20:]
    folder = directory()
    folder.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(dir=folder, suffix=".tmp")
    with os.fdopen(handle, "w", encoding="utf-8") as stream:
        json.dump(ledger, stream, indent=1)
    os.replace(temp, _path(title))
    if summary is not None:   # the end of a run: remember it somewhere a redeploy cannot erase
        remote = _remote()
        if remote is not None:
            try:
                remote.put(_remote_name(title), json.dumps(ledger, indent=1).encode("utf-8"), f"{title}: sync ledger")
            except Exception:
                pass
    return ledger


def last_sync(ledger):
    history = ledger.get("history") or []
    return history[-1]["at"] if history else ""
