"""Where submitted packages and their review records live.

GitHub (a private repository, free) when REVIEW_GITHUB_REPO and REVIEW_GITHUB_TOKEN are set; otherwise a local
folder, which is what tests and local runs use. Both expose the same calls (get, put, list, delete), so nothing else cares which one it is.
"""
import base64
import os
import threading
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
    kind = "github"

    def __init__(self, repo, token, branch="main"):
        self.repo, self.branch = repo.strip("/"), branch
        self.http = requests.Session()
        self.http.headers.update({"Authorization": "Bearer " + token, "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "content-studio"})
        self.sha = {}
        self.lock = threading.Lock()

    def _url(self, path):
        return f"https://api.github.com/repos/{self.repo}/contents/{path}"

    def _call(self, method, url, **kw):
        response = self.http.request(method, url, timeout=60, **kw)
        if response.status_code >= 500:
            response = self.http.request(method, url, timeout=60, **kw)
        return response

    def get(self, path):
        response = self._call("GET", self._url(path), params={"ref": self.branch}, headers={"Accept": "application/vnd.github.raw+json"})
        if response.status_code == 404:
            return None
        if response.status_code != 200:
            raise RuntimeError(f"GitHub read failed ({response.status_code})")
        return response.content

    def _current_sha(self, path):
        response = self._call("GET", self._url(path), params={"ref": self.branch})
        return response.json().get("sha") if response.status_code == 200 else None

    def put(self, path, data, message=""):
        with self.lock:
            for attempt in range(3):
                body = {"message": message or "Update " + path, "branch": self.branch, "content": base64.b64encode(data).decode()}
                sha = self._current_sha(path)
                if sha:
                    body["sha"] = sha
                response = self._call("PUT", self._url(path), json=body)
                if response.status_code in (200, 201):
                    return
                if response.status_code not in (409, 422):
                    raise RuntimeError(f"GitHub write failed ({response.status_code}): {response.text[:200]}")
            raise RuntimeError("GitHub write kept conflicting. Try again.")

    def delete(self, path, message=""):
        with self.lock:
            sha = self._current_sha(path)
            if not sha:
                return
            response = self._call("DELETE", self._url(path), json={"message": message or "Delete " + path, "branch": self.branch, "sha": sha})
            if response.status_code not in (200, 204):
                raise RuntimeError(f"GitHub delete failed ({response.status_code}): {response.text[:200]}")

    def list(self, prefix):
        response = self._call("GET", f"https://api.github.com/repos/{self.repo}/git/trees/{self.branch}", params={"recursive": "1"})
        if response.status_code == 404 or response.status_code == 409:
            return []
        if response.status_code != 200:
            raise RuntimeError(f"GitHub list failed ({response.status_code})")
        return sorted(e["path"] for e in response.json().get("tree", []) if e["type"] == "blob" and e["path"].startswith(prefix))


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
