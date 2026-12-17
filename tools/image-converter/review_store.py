"""Where submitted packages and their review records live.

GitHub (a private repository, free) when REVIEW_GITHUB_REPO and REVIEW_GITHUB_TOKEN are set; otherwise a local
folder, which is what tests and local runs use. Both expose the same calls (get, put, list, delete), so nothing else cares which one it is.
"""
import atexit
import base64
import collections
import logging
import os
import threading
import time
from pathlib import Path

import requests


class LocalStore:
    kind = "local"

    def __init__(self, root):
        self.root = Path(root).resolve()

    def _path(self, path):
        target = (self.root / path).resolve()
        if self.root not in target.parents:
            raise ValueError("Bad path")
        return target

    def get(self, path):
        target = self._path(path)
        return target.read_bytes() if target.is_file() else None

    def put(self, path, data, message=""):
        target = self._path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    def list(self, prefix):
        base = self._path(prefix)
        if not base.is_dir():
            return []
        return sorted(str(p.relative_to(self.root)) for p in base.rglob("*") if p.is_file())


    def delete(self, path):
        target = self._path(path)
        if target.is_file():
            target.unlink()


class GitHubStore:
    """A private GitHub repository as the store.

    Reads come from memory when this server has already seen the file, and writes are answered at once and sent to GitHub
    by a background thread (the newest version of a file wins). Waiting on GitHub for every comment, and downloading a 15 MB ZIP
    for every picture on a page, is what made the review screens slow."""
    kind = "github"
    CACHE_BYTES = 40_000_000    # the host has 512 MB in all; pictures not in memory are fetched again

    def __init__(self, repo, token, branch="main"):
        self.repo, self.branch = repo.strip("/"), branch
        self.http = requests.Session()
        self.http.headers.update({"Authorization": "Bearer " + token, "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "content-studio"})
        self.sha = {}
        self.lock = threading.Lock()
        self.cache = collections.OrderedDict()   # path -> bytes, oldest first
        self.size = 0
        self.pending = collections.OrderedDict()   # path -> (bytes, message) not yet on GitHub
        self.cv = threading.Condition()
        self.worker = None
        atexit.register(self.flush, 20)

    def _remember(self, path, data):
        with self.cv:
            self.size -= len(self.cache.pop(path, b""))
            self.cache[path] = data
            self.size += len(data)
            for old in list(self.cache):
                if self.size <= self.CACHE_BYTES:
                    break
                if old not in self.pending and old != path:
                    self.size -= len(self.cache.pop(old))

    def _drain(self):
        while True:
            with self.cv:
                while not self.pending:
                    self.cv.wait(30)
                    if not self.pending and self.worker is None:
                        return
                path = next(iter(self.pending))
                data, message = self.pending[path]
            try:
                self._put_now(path, data, message)
            except Exception as exc:
                logging.getLogger("review_store").warning("GitHub write for %s failed, retrying: %s", path, exc)
                time.sleep(5)
                continue
            with self.cv:
                if self.pending.get(path, (None,))[0] is data:
                    del self.pending[path]
                self.cv.notify_all()

    def flush(self, timeout=60):
        """Wait until everything written has reached GitHub."""
        end = time.time() + timeout
        with self.cv:
            while self.pending and time.time() < end:
                self.cv.wait(0.5)
            return not self.pending

    def _url(self, path):
        return f"https://api.github.com/repos/{self.repo}/contents/{path}"

    def _call(self, method, url, **kw):
        response = self.http.request(method, url, timeout=60, **kw)
        if response.status_code >= 500:
            response = self.http.request(method, url, timeout=60, **kw)
        return response

    def get(self, path):
        with self.cv:
            if path in self.pending:
                return self.pending[path][0]
            if path in self.cache:
                self.cache.move_to_end(path)
                return self.cache[path]
        response = self._call("GET", self._url(path), params={"ref": self.branch}, headers={"Accept": "application/vnd.github.raw+json"})
        if response.status_code == 404:
            return None
        if response.status_code != 200:
            raise RuntimeError(f"GitHub read failed ({response.status_code})")
        self._remember(path, response.content)
        return response.content

    def _current_sha(self, path):
        response = self._call("GET", self._url(path), params={"ref": self.branch})
        return response.json().get("sha") if response.status_code == 200 else None

    def put(self, path, data, message=""):
        self._remember(path, data)
        with self.cv:
            self.pending.pop(path, None)
            self.pending[path] = (data, message)
            if self.worker is None:
                self.worker = threading.Thread(target=self._drain, daemon=True, name="review-store-writer")
                self.worker.start()
            self.cv.notify_all()

    def _put_now(self, path, data, message=""):
        with self.lock:
            for attempt in range(3):
                body = {"message": message or "Update " + path, "branch": self.branch, "content": base64.b64encode(data).decode()}
                sha = self.sha.get(path) if attempt == 0 else None
                sha = sha or self._current_sha(path)
                if sha:
                    body["sha"] = sha
                response = self._call("PUT", self._url(path), json=body)
                if response.status_code in (200, 201):
                    try:
                        self.sha[path] = response.json()["content"]["sha"]
                    except Exception:
                        self.sha.pop(path, None)
                    return
                self.sha.pop(path, None)
                if response.status_code not in (409, 422):
                    raise RuntimeError(f"GitHub write failed ({response.status_code}): {response.text[:200]}")
            raise RuntimeError("GitHub write kept conflicting. Try again.")

    def delete(self, path, message=""):
        with self.cv:
            self.pending.pop(path, None)
            self.size -= len(self.cache.pop(path, b""))
        with self.lock:
            self.sha.pop(path, None)
            sha = self._current_sha(path)
            if not sha:
                return
            response = self._call("DELETE", self._url(path), json={"message": message or "Delete " + path, "branch": self.branch, "sha": sha})
            if response.status_code not in (200, 204):
                raise RuntimeError(f"GitHub delete failed ({response.status_code}): {response.text[:200]}")

    def list(self, prefix):
        with self.cv:
            queued = [p for p in self.pending if p.startswith(prefix)]
        return sorted(set(self._listed(prefix)) | set(queued))

    def _listed(self, prefix):
        response = self._call("GET", f"https://api.github.com/repos/{self.repo}/git/trees/{self.branch}", params={"recursive": "1"})
        if response.status_code == 404 or response.status_code == 409:
            return []
        if response.status_code != 200:
            raise RuntimeError(f"GitHub list failed ({response.status_code})")
        return sorted(e["path"] for e in response.json().get("tree", []) if e["type"] == "blob" and e["path"].startswith(prefix))


def read_many(paths):
    """The contents of several files, in order. On GitHub each read is a round trip, so they are done together
    (one wait instead of one per file); a local folder is instant and is read one by one."""
    s = store()
    if getattr(s, "kind", "") != "github" or len(paths) < 2:
        return [s.get(p) for p in paths]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(min(16, len(paths))) as pool:
        return list(pool.map(s.get, paths))


_store = {"s": None}


def store():
    if _store["s"] is None:
        repo, token = os.getenv("REVIEW_GITHUB_REPO", ""), os.getenv("REVIEW_GITHUB_TOKEN", "")
        if repo and token:
            _store["s"] = GitHubStore(repo, token, os.getenv("REVIEW_GITHUB_BRANCH", "main"))
        else:
            _store["s"] = LocalStore(os.getenv("PACKAGE_STORE_DIR") or Path(__file__).parent / "sync_state" / "package_store")
    return _store["s"]


def use(replacement):
    """Tests swap the store."""
    _store["s"] = replacement
