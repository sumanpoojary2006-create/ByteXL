import io
import zlib
import hashlib
import contextvars
import json
import os
import posixpath
import re
import sys
import threading
import time
import zipfile
from difflib import SequenceMatcher
from pathlib import Path, PurePosixPath
from typing import Any, Optional
from urllib.parse import unquote

import ijson
import requests
from fastapi import Body, FastAPI, File, Form, HTTPException, Request, Response, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, StreamingResponse

import analytics
from course_package import activity
import coursebuilder
import reviews
import review_source
import studio
import course_package

app = FastAPI()
app.include_router(review_source.router)
app.include_router(reviews.router)
app.include_router(studio.router)
import question_bank
app.include_router(question_bank.router)
import package_review
app.include_router(package_review.router)
import course_add
app.include_router(course_add.router)
import course_plan
app.include_router(course_plan.router)
import reading_review
app.include_router(reading_review.router)
question_bank.configure(sys.modules[__name__])
package_review.configure(sys.modules[__name__])
course_add.configure(sys.modules[__name__])
reading_review.configure(sys.modules[__name__])
studio.configure(get=lambda path: bytexl_get(path), stream=lambda path: bytexl_stream_large(path))   # the 245 MB question read must not go through the proxy that aborts at 45 s


@app.on_event("startup")
def warm_studio_numbers():
    if os.getenv("STUDIO_WARM", "1") == "1" and not os.getenv("PYTEST_CURRENT_TEST"):
        studio.warm()
        # the review records and claims are read from GitHub on first use: do it now, so the first person to open Reviews does not wait for it
        threading.Thread(target=lambda: [studio._safe(f) for f in (package_review.records, reading_review.claims)], daemon=True).start()
        # what a ZIP check reads from ByteXL (questions, tests, courses, series, who the token is): ready before anyone drops a ZIP
        def warm_sync_lists():
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(4) as pool:
                for f in (build_question_index, published_tests_cached, courses_cached, package_uploader):
                    pool.submit(studio._safe, f)
        threading.Thread(target=warm_sync_lists, daemon=True).start()

@app.middleware("http")
async def review_cache_control(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/reviews/api"):
        response.headers["Cache-Control"] = "private, no-store"
    return response

# The analytics fact table is ~6 MB of JSON and compresses to a fraction of that.
app.add_middleware(GZipMiddleware, minimum_size=8192)
frontend_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "https://image-converter-pi-rouge.vercel.app,http://127.0.0.1:8000,http://localhost:8000",
    ).split(",")
    if origin.strip()
]
MAX_DECOMPRESSED_JSON_BYTES = 25 * 1024 * 1024


def decompress_gzip_json_body(body: bytes) -> bytes:
    """Inflate a gzip request while enforcing a hard output-size limit."""
    inflater = zlib.decompressobj(16 + zlib.MAX_WBITS)
    inflated = inflater.decompress(body, MAX_DECOMPRESSED_JSON_BYTES + 1)
    if len(inflated) > MAX_DECOMPRESSED_JSON_BYTES or inflater.unconsumed_tail:
        raise ValueError("Compressed request expands beyond the 25 MB limit")
    inflated += inflater.flush(MAX_DECOMPRESSED_JSON_BYTES + 1 - len(inflated))
    if len(inflated) > MAX_DECOMPRESSED_JSON_BYTES or not inflater.eof:
        raise ValueError("Invalid or oversized gzip request")
    return inflated


class GZipRequestMiddleware:
    """Let large browser JSON requests cross the hosting edge as gzip."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        if headers.get(b"content-encoding", b"").strip().lower() != b"gzip":
            await self.app(scope, receive, send)
            return

        chunks = []
        while True:
            message = await receive()
            if message.get("type") == "http.disconnect":
                return
            chunks.append(message.get("body", b""))
            if not message.get("more_body", False):
                break

        try:
            body = decompress_gzip_json_body(b"".join(chunks))
        except (ValueError, zlib.error):
            response = JSONResponse(status_code=400, content={"detail": "Invalid compressed request body"})
            await response(scope, receive, send)
            return

        decoded_scope = dict(scope)
        decoded_scope["headers"] = [
            (name, value)
            for name, value in scope.get("headers", [])
            if name.lower() not in (b"content-encoding", b"content-length")
        ] + [(b"content-length", str(len(body)).encode("ascii"))]
        delivered = False

        async def decoded_receive():
            nonlocal delivered
            if delivered:
                return {"type": "http.request", "body": b"", "more_body": False}
            delivered = True
            return {"type": "http.request", "body": body, "more_body": False}

        await self.app(decoded_scope, decoded_receive, send)


app.add_middleware(GZipRequestMiddleware)
# Registered last so CORS wraps the gzip decoder: a rejected compressed body
# has to come back with the CORS headers, or the browser reports the readable
# 400 as an opaque "Failed to fetch".
app.add_middleware(
    CORSMiddleware,
    allow_origins=frontend_origins,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition", "X-Stats"],
)

def canonical_bytexl_url(url: str) -> str:
    """Move legacy bytexl.app URLs to the current API host.

    The legacy host returns HTTP 301 for API calls. HTTP clients commonly turn a
    redirected POST into a GET, which drops image multipart bodies and JSON payloads.
    Normalize even explicitly configured legacy URLs so existing deployments recover
    without requiring an environment-variable change first.
    """
    return re.sub(
        r"^https://(?:www\.)?bytexl\.app(?=/|$)",
        "https://app.bytexl.ai",
        str(url or "").strip(),
        flags=re.IGNORECASE,
    )


BYTEXL_UPLOAD_URL = canonical_bytexl_url(
    os.getenv("BYTEXL_UPLOAD_URL", "https://app.bytexl.ai/api/upload/s3")
)
BYTEXL_API_BASE = canonical_bytexl_url(
    os.getenv("BYTEXL_API_BASE", "https://app.bytexl.ai")
).rstrip("/")
# Analytics reads bypass BYTEXL_API_BASE: deployments route that through the
# Vercel proxy, which cannot carry a 245 MB, ~60s response. See bytexl_stream_large.
BYTEXL_BULK_BASE = canonical_bytexl_url(
    os.getenv("BYTEXL_BULK_BASE", "https://app.bytexl.ai")
).rstrip("/")
DEFAULT_READING_ID = os.getenv("BYTEXL_READING_ID", "44sqshkgw")
ONECOMPILER_WEB_BASE = os.getenv("ONECOMPILER_WEB_BASE", "https://onecompiler.com").rstrip("/")
SUPPORTED = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
SKIP_ZIP_PARTS = {"__macosx", ".git", ".onecompiler_build", "node_modules", "sem2-image"}

MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
}

ONECOMPILER_EDITOR_LANGUAGES = {
    "ada": "ada",
    "assembly": "assembly",
    "awk": "awk",
    "bash": "bash",
    "basic": "basic",
    "c": "c",
    "clojure": "clojure",
    "cobol": "cobol",
    "coffeescript": "coffeescript",
    "commonlisp": "commonlisp",
    "cpp": "cpp",
    "crystal": "crystal",
    "csharp": "csharp",
    "d": "d",
    "dart": "dart",
    "deno": "deno",
    "elixir": "elixir",
    "erlang": "erlang",
    "forth": "forth",
    "fortran": "fortran",
    "fsharp": "fsharp",
    "go": "golang",
    "groovy": "groovy",
    "haskell": "haskell",
    "haxe": "haxe",
    "html": "html",
    "java": "java",
    "javascript": "nodejs",
    "jshell": "jshell",
    "julia": "julia",
    "kotlin": "kotlin",
    "lua": "lua",
    "matplotlib": "matplotlib",
    "mongodb": "mongodb",
    "mysql": "mysql",
    "nim": "nim",
    "nodejs": "nodejs",
    "objectivec": "objectivec",
    "ocaml": "ocaml",
    "octave": "octave",
    "pascal": "pascal",
    "perl": "perl",
    "php": "php",
    "postgresql": "postgresql",
    "prolog": "prolog",
    "pygame": "pygame",
    "python": "python",
    "python2": "python",
    "r": "r",
    "racket": "racket",
    "ruby": "ruby",
    "rust": "rust",
    "scala": "scala",
    "scheme": "scheme",
    "seaborn": "seaborn",
    "sh": "sh",
    "sqlite": "sqlite",
    "swift": "swift",
    "tcl": "tcl",
    "tkinter": "tkinter",
    "typescript": "typescript",
    "v": "v",
    "vb": "vb",
    "zig": "zig",
}

SQL_LANGUAGES = {"mysql", "postgresql", "sqlite"}
POSTGRESQL_QUERY_MARKER = re.compile(r"(?im)^--\s*Query\s*$")


def normalize_zip_path(path: str) -> str:
    normalized = posixpath.normpath(path.replace("\\", "/"))
    return "" if normalized == "." else normalized.lstrip("./")


def split_markdown_target(target: str) -> tuple[str, str]:
    target = target.strip()
    if target.startswith("<") and ">" in target:
        end = target.find(">")
        return target[1:end], target[end + 1 :].strip()

    match = re.match(r'^(.*?)(\s+(?:"[^"]*"|\'[^\']*\'|\([^)]*\)))$', target)
    if match:
        return match.group(1).strip(), match.group(2).strip()

    return target, ""


def has_url_scheme(path: str) -> bool:
    return bool(re.match(r"^[a-z][a-z0-9+.-]*:", path, re.IGNORECASE))


def resolve_markdown_image_path(markdown_path: str, image_path: str) -> str:
    decoded_path = unquote(image_path)
    markdown_dir = posixpath.dirname(markdown_path)
    return normalize_zip_path(posixpath.join(markdown_dir, decoded_path))


def get_upload_token() -> str:
    return os.getenv("BYTEXL_UPLOAD_TOKEN", "")


def get_content_token() -> str:
    return os.getenv("BYTEXL_CONTENT_TOKEN") or get_upload_token()


def auth_headers() -> dict[str, str]:
    token = get_content_token()
    if not token:
        raise HTTPException(500, "ByteXL token is not configured on the server")
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


PYTHON_EDITOR_LANGUAGES = {"python", "python2"}
# Pure-stdlib stand-ins shipped beside a snippet so lesson code that imports these can
# still run in the sandbox. Injected only when the snippet actually imports them.
SANDBOX_SHIM_DIR = Path(__file__).parent / "sandbox"
SANDBOX_SHIMS = {"fastapi": "fastapi.py", "pydantic": "pydantic.py"}


def sandbox_shim_files(code: str) -> list[dict[str, str]]:
    """The shim modules a snippet needs, including any the shims need themselves."""
    roots = set(python_import_roots(code))
    if not roots & set(SANDBOX_SHIMS):
        return []
    needed = ["pydantic", "fastapi"] if "fastapi" in roots else ["pydantic"]
    files = []
    for module in needed:
        source = SANDBOX_SHIM_DIR / SANDBOX_SHIMS[module]
        if source.is_file():
            files.append({"name": SANDBOX_SHIMS[module], "content": source.read_text()})
    return files
# Verified against the live OneCompiler sandbox (Python 3.12.3): these are the only
# non-stdlib imports available. It has no outbound network and pip refuses to install
# under PEP 668, so anything else fails on the import line.
PYTHON_SANDBOX_EXTRA_PACKAGES = {"requests", "numpy", "pandas"}
PYTHON_IMPORT_RE = re.compile(
    r"^(?:from\s+([A-Za-z_][\w.]*)\s+import\s|import\s+(.+))", re.MULTILINE
)


def python_import_roots(code: str) -> list[str]:
    roots: list[str] = []
    # Lines inside a triple-quoted string are data, not imports (the browser screen ignores them too).
    code = re.sub(r"'''[\s\S]*?'''|\"\"\"[\s\S]*?\"\"\"", "", str(code or ""))
    for line in code.splitlines():
        if line[:1] in (" ", "\t"):
            continue
        match = PYTHON_IMPORT_RE.match(line.split("#", 1)[0].strip())
        if not match:
            continue
        if match.group(1):
            roots.append(match.group(1).split(".")[0])
            continue
        for part in (match.group(2) or "").split(","):
            name = part.strip().split(" as ")[0].strip()
            if re.fullmatch(r"[A-Za-z_][\w.]*", name or ""):
                roots.append(name.split(".")[0])
    return list(dict.fromkeys(roots))


def local_module_names(fixture_names: Any) -> set[str]:
    """Modules a lesson ships beside the snippet are present in the workspace."""
    modules: set[str] = set()
    for name in fixture_names or []:
        clean = str(name or "").lstrip("./")
        if clean:
            modules.add(clean.split("/")[0].removesuffix(".py"))
    return modules


def missing_sandbox_packages(language: str, code: str, local_modules: Any = None) -> list[str]:
    if str(language or "").lower() not in PYTHON_EDITOR_LANGUAGES:
        return []
    available = (
        set(sys.stdlib_module_names)
        | PYTHON_SANDBOX_EXTRA_PACKAGES
        | set(SANDBOX_SHIMS)
        | local_module_names(local_modules)
    )
    return [root for root in python_import_roots(code) if root not in available]


SHELL_EDITOR_LANGUAGES = {"bash", "sh"}
# Verified against the live sandbox: bash 5.2 with coreutils, but no uv, git, docker,
# wget or zip. The second set is installed yet still unusable, because the sandbox has
# no network and runs no services, so curl, pip and npm fail whatever the block says.
SHELL_SANDBOX_COMMANDS = {
    "bash", "sh", "echo", "printf", "ls", "tac", "cat", "head", "tail", "wc", "sort", "uniq",
    "grep", "sed", "awk", "cut", "tr", "paste", "join", "comm", "find", "xargs", "mkdir", "rmdir",
    "cp", "mv", "rm", "touch", "ln", "chmod", "pwd", "basename", "dirname", "date", "sleep", "seq",
    "env", "tee", "diff", "cmp", "md5sum", "sha256sum", "tar", "gzip", "gunzip", "unzip", "python3",
    "node", "sqlite3", "make", "nl", "rev", "shuf", "split", "stat", "du", "df", "ps", "expr",
    "test", "true", "false", "yes",
}
SHELL_KEYWORDS = {
    "if", "then", "else", "elif", "fi", "for", "while", "until", "do", "done", "case", "esac", "in",
    "function", "select", "time", "cd", "read", "export", "local", "return", "exit", "source", ".",
    ":", "set", "unset", "shift", "declare", "typeset", "readonly", "eval", "exec", "trap", "wait",
    "break", "continue", "let", "alias", "[", "[[",
}
SHELL_UNAVAILABLE_COMMANDS = {
    "curl", "wget", "pip", "pip3", "npm", "npx", "ssh", "scp", "rsync", "git", "apt", "apt-get",
    "yum", "dnf", "brew", "docker", "docker-compose", "kubectl", "uv", "uvx", "poetry", "pipenv",
    "conda", "uvicorn", "fastapi", "gunicorn", "alembic", "psql", "mysql", "mongo", "mongosh",
    "redis-cli", "celery", "pytest", "ruff", "mypy", "systemctl", "nc", "ping",
}
SHELL_ASSIGNMENT_RE = re.compile(r"^[A-Za-z_]\w*=")


def shell_command_names(code: str) -> list[str]:
    names: list[str] = []
    # Quoted spans are collapsed first so separators inside a JSON argument are not
    # mistaken for the start of another command.
    cleaned = re.sub(r"\\\r?\n", " ", str(code or ""))
    cleaned = re.sub(r"'[^']*'", "''", cleaned)
    cleaned = re.sub(r'"[^"]*"', '""', cleaned)
    for raw_line in cleaned.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        for statement in re.split(r"\|\||&&|[|;&]", line):
            tokens = statement.split()
            for token in tokens:
                stripped = token.lstrip("(\"'`$")
                if not stripped:
                    continue
                if SHELL_ASSIGNMENT_RE.match(stripped):
                    continue
                if stripped in {"sudo", "command", "env"}:
                    continue
                name = stripped.rsplit("/", 1)[-1]
                # Redirections (2>&1, >out.txt) and argument fragments are not commands.
                if not re.fullmatch(r"[A-Za-z_][\w.+-]*", name):
                    break
                if name not in SHELL_KEYWORDS:
                    names.append(name)
                break
    return list(dict.fromkeys(names))


def undefined_top_level_names(language: str, code: str) -> list[str]:
    """Names a snippet reaches into at statement level but never defines.

    An illustrative fragment such as a bare `@app.get(...)` is valid Python that cannot
    run, so it must not become an editor that raises NameError in the published lesson.
    """
    if str(language or "").lower() not in PYTHON_EDITOR_LANGUAGES:
        return []
    defined = {"self", "cls"}
    needed: list[str] = []
    for raw_line in str(code or "").splitlines():
        bare = raw_line.split("#", 1)[0]
        trimmed = bare.strip()
        if not trimmed:
            continue
        for pattern in (
            r"^([A-Za-z_]\w*)\s*(?::[^=]+)?=[^=]",
            r"^(?:async\s+)?def\s+([A-Za-z_]\w*)",
            r"^class\s+([A-Za-z_]\w*)",
        ):
            match = re.match(pattern, trimmed)
            if match:
                defined.add(match.group(1))
        match = re.match(r"^for\s+([A-Za-z_][\w, ]*)\s+in\s", trimmed)
        if match:
            defined.update(name.strip() for name in match.group(1).split(","))
        match = re.search(r"\bas\s+([A-Za-z_]\w*)", trimmed)
        if match:
            defined.add(match.group(1))
        match = re.match(r"^import\s+(.+)$", trimmed)
        if match:
            for part in match.group(1).split(","):
                defined.add(part.strip().split(" as ")[-1].split(".")[0].strip())
        match = re.match(r"^from\s+[\w.]+\s+import\s+(.+)$", trimmed)
        if match:
            for part in match.group(1).split(","):
                defined.add(part.strip().split(" as ")[-1].replace("(", "").replace(")", "").strip())
        for pattern in (r"^@([A-Za-z_]\w*)", r"^([A-Za-z_]\w*)\.[A-Za-z_]"):
            match = re.match(pattern, bare)
            if match and match.group(1) not in needed:
                needed.append(match.group(1))
    return [name for name in needed if name not in defined]


def unavailable_shell_commands(language: str, code: str) -> list[str]:
    if str(language or "").lower() not in SHELL_EDITOR_LANGUAGES:
        return []
    return [
        name
        for name in shell_command_names(code)
        if name in SHELL_UNAVAILABLE_COMMANDS or name not in SHELL_SANDBOX_COMMANDS
    ]


def onecompiler_editor_language_for(language: str) -> str:
    editor_language = ONECOMPILER_EDITOR_LANGUAGES.get(str(language or "").lower())
    if not editor_language:
        raise HTTPException(400, f"No OneCompiler editor is configured for language: {language}")
    return editor_language


ONECOMPILER_IPV4_LITERAL = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
ONECOMPILER_URL_LITERAL = re.compile(r"""https?://[^\s"'`)]*\.[^\s"'`)]*""", re.IGNORECASE)


def onecompiler_rejected_literals(*texts: str) -> list[str]:
    """What OneCompiler refuses to keep in an anonymous snippet.

    A dotted IPv4 address or an http(s) URL with a dotted host makes the save call answer 200
    with a fresh id and ``stderr: "URLs found in the code! You must login to run this program."``
    while storing nothing. The embed then shows "Not Found". Such code can never run for a
    learner, so it has to stay a static code block.
    """
    joined = "\n".join(texts)
    found = []
    if ONECOMPILER_IPV4_LITERAL.search(joined):
        found.append("ip-address")
    if ONECOMPILER_URL_LITERAL.search(joined):
        found.append("url")
    return found


def onecompiler_post_exists(code_id: str) -> bool:
    try:
        resp = requests.get(f"{ONECOMPILER_WEB_BASE}/api/posts/{code_id}", timeout=30)
    except requests.RequestException:
        return False
    return resp.status_code == 200


def onecompiler_save(payload: dict[str, Any]) -> Any:
    try:
        resp = requests.post(
            f"{ONECOMPILER_WEB_BASE}/api/editorx/save",
            json=payload,
            headers={"Content-Type": "application/json", "User-Agent": "ByteXL Content Converter"},
            timeout=90,
        )
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        raise HTTPException(502, f"OneCompiler API request failed: {exc}") from exc
    except ValueError as exc:
        raise HTTPException(502, "OneCompiler returned an invalid response") from exc


def split_postgresql_code(code: str) -> tuple[str, str]:
    match = POSTGRESQL_QUERY_MARKER.search(code)
    if not match:
        return "", code.rstrip()

    setup = code[: match.start()].rstrip()
    commands = code[match.end() :].lstrip().rstrip()
    return setup, commands or code.rstrip()


def postgresql_files(code: str, extra_files: Any) -> list[dict[str, str]]:
    setup_parts: list[str] = []
    if isinstance(extra_files, list):
        for extra in extra_files:
            if not isinstance(extra, dict):
                continue
            content = str(extra.get("content") or "").rstrip()
            if content:
                setup_parts.append(content)

    setup, commands = split_postgresql_code(code)
    setup_parts.append(setup)
    files = [{"name": "commands.sql", "content": commands}]
    init_sql = "\n\n".join(part for part in setup_parts if part).strip()
    if init_sql:
        files.append({"name": "init.sql", "content": init_sql})
    return files


def bytexl_stream_items(path: str):
    """Yield list items one at a time, so a 125k-row answer never sits in memory all at once."""
    import ijson

    class Chunks:
        """A file-like view of the streamed body, reading it in small pieces."""
        def __init__(self, chunks):
            self.chunks, self.rest = chunks, b""

        def read(self, size=-1):
            while len(self.rest) < max(size, 1):
                piece = next(self.chunks, b"")
                if not piece:
                    break
                self.rest += piece
            out, self.rest = (self.rest, b"") if size < 0 else (self.rest[:size], self.rest[size:])
            return out

    try:
        with requests.get(f"{BYTEXL_API_BASE}{path}", headers=auth_headers(), timeout=(15, 120), stream=True) as resp:
            resp.raise_for_status()
            body = Chunks(resp.iter_content(chunk_size=1 << 16))
            head = body.read(64)
            body.rest = head + body.rest
            prefix = "item" if head.lstrip()[:1] == b"[" else "items.item"
            for item in ijson.items(body, prefix, use_float=True):
                if isinstance(item, dict):
                    yield item
    except requests.RequestException as exc:
        raise HTTPException(502, f"ByteXL read failed: {exc}") from exc


def bytexl_get(path: str) -> Any:
    try:
        resp = requests.get(f"{BYTEXL_API_BASE}{path}", headers=auth_headers(), timeout=60)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        raise HTTPException(502, f"ByteXL read failed: {exc}") from exc
    except ValueError as exc:
        raise HTTPException(502, "ByteXL returned an invalid response") from exc


review_source.configure(bytexl_get)


author_override = contextvars.ContextVar("author_override", default="")   # set while a review push runs: new items are credited to this ByteXL user
AUTHORED_PATHS = ("/api/content", "/api/content-page", "/api/questions/batch", "/api/tests", "/api/courses")


def with_author(path: str, payload: Any) -> Any:
    """New items (no _id yet) get the pushing lead as creator; existing items keep whoever made them."""
    who = author_override.get()
    if not who or path not in AUTHORED_PATHS:
        return payload
    def stamp(item):
        return {**item, "createdBy": {"_id": who}} if isinstance(item, dict) and not item.get("_id") and not item.get("createdBy") else item
    return [stamp(x) for x in payload] if isinstance(payload, list) else stamp(payload)


def bytexl_post(path: str, payload: Any) -> Any:
    try:
        resp = requests.post(f"{BYTEXL_API_BASE}{path}", json=with_author(path, payload), headers=auth_headers(), timeout=90)
        resp.raise_for_status()
        result = resp.json()
        if path == "/api/questions/batch":
            remember_created_questions(payload, result)
        return result
    except requests.RequestException as exc:
        raise HTTPException(502, f"ByteXL update failed: {exc}") from exc
    except ValueError as exc:
        raise HTTPException(502, "ByteXL returned an invalid response") from exc


def remember_created_questions(sent, result):
    """Questions just created are known to the saved question index at once."""
    try:
        by_title = {q.get("title"): q for q in sent if isinstance(q, dict)} if isinstance(sent, list) else {}
        saved = result.get("data", result) if isinstance(result, dict) else result
        for item in saved if isinstance(saved, list) else []:
            if isinstance(item, dict) and item.get("_id"):
                question_index_add({**by_title.get(item.get("title"), {}), **item})
    except Exception:
        pass


def validate_questions_with_bytexl(questions: list[dict[str, Any]]) -> tuple[Any, Optional[str]]:
    """Validate questions upstream, falling back only when the validator is unavailable.

    ByteXL's batch validator is an advisory preflight check. Question creation uses a
    separate endpoint, so a server-side failure in the validator must not make the
    uploader unusable after the sheet has passed its local checks.
    """
    try:
        resp = requests.post(
            f"{BYTEXL_API_BASE}/api/questions/batch-validate",
            json=questions,
            headers=auth_headers(),
            timeout=90,
        )
        resp.raise_for_status()
        return resp.json(), None
    except requests.RequestException as exc:
        upstream_response = getattr(exc, "response", None)
        upstream_status = getattr(upstream_response, "status_code", None)
        if upstream_status is not None and upstream_status < 500:
            raise HTTPException(502, f"ByteXL validation failed: {exc}") from exc

        warning = (
            "ByteXL validation is temporarily unavailable; "
            "the sheet passed local validation and upload can continue."
        )
        return [{"errors": []} for _ in questions], warning
    except ValueError:
        warning = (
            "ByteXL validation returned an invalid response; "
            "the sheet passed local validation and upload can continue."
        )
        return [{"errors": []} for _ in questions], warning


def duplicate_question_id(result: Any) -> Optional[str]:
    if not isinstance(result, dict):
        return None
    message = str(result.get("message") or "")
    match = re.search(r"Duplicate:\s*question:\s*id:\s*([A-Za-z0-9_-]+)", message, re.IGNORECASE)
    return match.group(1) if match else None


def validation_results_for_upsert(result: Any) -> Any:
    if not isinstance(result, list):
        return result

    cleaned = []
    for item in result:
        if not isinstance(item, dict):
            cleaned.append(item)
            continue

        duplicate_id = None
        remaining_errors = []
        for error in item.get("errors") or []:
            if not isinstance(error, dict):
                remaining_errors.append(error)
                continue
            is_duplicate = str(error.get("code") or "").lower() == "duplicate"
            is_question = str(error.get("field") or "").lower() == "question"
            match = re.search(r"\bid:\s*([A-Za-z0-9_-]+)", str(error.get("message") or ""), re.IGNORECASE)
            if is_duplicate and is_question and match:
                duplicate_id = match.group(1)
            else:
                remaining_errors.append(error)

        cleaned.append(
            {
                **item,
                "errors": remaining_errors,
                **({"duplicateQuestionId": duplicate_id, "uploadAction": "update"} if duplicate_id else {}),
            }
        )
    return cleaned


def has_non_duplicate_error(result: Any) -> bool:
    if not isinstance(result, dict):
        return True
    message = str(result.get("message") or "")
    remaining = re.sub(
        r"Duplicate:\s*question:\s*id:\s*[A-Za-z0-9_-]+\s*,?",
        "",
        message,
        flags=re.IGNORECASE,
    ).strip(" ,")
    return bool(remaining)


def update_duplicate_question(question_id: str, question: dict[str, Any]) -> dict[str, Any]:
    response = bytexl_get(f"/api/questions/_edit/{question_id}")
    existing = response.get("data") if isinstance(response, dict) else None
    if not isinstance(existing, dict) or not existing:
        raise HTTPException(502, f"ByteXL duplicate question {question_id} could not be loaded")

    if existing.get("status") == "archived":
        bytexl_post(f"/api/questions-vault/restore/{question_id}", {})

    merged = {**existing, **question, "_id": question_id}
    updated = bytexl_post("/api/questions", merged)
    item = updated.get("data") if isinstance(updated, dict) and isinstance(updated.get("data"), dict) else updated
    if not isinstance(item, dict):
        item = {}
    return {**item, "_id": item.get("_id") or question_id, "uploadAction": "updated"}


UPDATE_CONTROL_FIELDS = {"questionId", "expectedRevision"}


def assessment_update_question_id(question: Any) -> str:
    if not isinstance(question, dict):
        return ""
    return str(question.get("questionId") or "").strip()


def assessment_update_payload(question: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in question.items() if key not in UPDATE_CONTROL_FIELDS and key != "_id"}


def assessment_question_revision(question: dict[str, Any]) -> str:
    canonical = json.dumps(question, sort_keys=True, separators=(",", ":"), default=str, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def assessment_changed_fields(existing: dict[str, Any], incoming: dict[str, Any]) -> list[str]:
    return sorted(key for key, value in incoming.items() if existing.get(key) != value)


def load_assessment_question(question_id: str) -> dict[str, Any]:
    response = bytexl_get(f"/api/questions/_edit/{question_id}")
    existing = response.get("data") if isinstance(response, dict) else None
    if not isinstance(existing, dict) or not existing:
        raise HTTPException(404, f"ByteXL question {question_id} was not found")
    return existing


def assessment_update_identity_errors(
    question_id: str,
    existing: dict[str, Any],
    incoming: dict[str, Any],
) -> list[str]:
    errors: list[str] = []
    incoming_title = str(incoming.get("title") or "").strip()
    existing_title = str(existing.get("title") or "").strip()
    if incoming_title != existing_title:
        errors.append(
            f'Title mismatch for {question_id}: ByteXL has "{existing_title}" but the sheet has "{incoming_title}".'
        )
    incoming_type = str(incoming.get("type") or "").strip()
    existing_type = str(existing.get("type") or "").strip()
    if incoming_type and existing_type and incoming_type != existing_type:
        errors.append(
            f"Type mismatch for {question_id}: ByteXL has {existing_type} but the sheet has {incoming_type}."
        )
    if str(existing.get("status") or "").lower() == "archived":
        errors.append(f"Question {question_id} is archived. Restore it in ByteXL before updating it.")
    return errors


def validate_existing_assessment_updates(questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for question in questions:
        question_id = assessment_update_question_id(question)
        errors: list[str] = []
        if not question_id:
            errors.append("questionId is required in update mode.")
        elif not re.fullmatch(r"[A-Za-z0-9_-]+", question_id):
            errors.append("questionId contains unsupported characters.")
        elif question_id in seen_ids:
            errors.append(f"Duplicate questionId in this sheet: {question_id}.")
        if question_id:
            seen_ids.add(question_id)

        if errors:
            results.append({"questionId": question_id, "errors": errors, "changedFields": []})
            continue

        try:
            existing = load_assessment_question(question_id)
        except HTTPException as exc:
            results.append(
                {"questionId": question_id, "errors": [str(exc.detail)], "changedFields": []}
            )
            continue

        incoming = assessment_update_payload(question)
        errors.extend(assessment_update_identity_errors(question_id, existing, incoming))
        changed_fields = assessment_changed_fields(existing, incoming)
        results.append(
            {
                "questionId": question_id,
                "currentTitle": existing.get("title") or "",
                "changedFields": changed_fields,
                "expectedRevision": assessment_question_revision(existing),
                "uploadAction": "update" if changed_fields else "unchanged",
                "errors": errors,
            }
        )
    return results


def update_existing_assessment_questions(questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for question in questions:
        question_id = assessment_update_question_id(question)
        if not question_id:
            results.append({"status": "failed", "message": "questionId is required in update mode."})
            continue
        if question_id in seen_ids:
            results.append(
                {"status": "failed", "questionId": question_id, "message": f"Duplicate questionId: {question_id}."}
            )
            continue
        seen_ids.add(question_id)

        try:
            existing = load_assessment_question(question_id)
            incoming = assessment_update_payload(question)
            identity_errors = assessment_update_identity_errors(question_id, existing, incoming)
            if identity_errors:
                results.append(
                    {"status": "failed", "questionId": question_id, "message": " ".join(identity_errors)}
                )
                continue

            expected_revision = str(question.get("expectedRevision") or "").strip()
            current_revision = assessment_question_revision(existing)
            if not expected_revision or expected_revision != current_revision:
                results.append(
                    {
                        "status": "conflict",
                        "questionId": question_id,
                        "message": "Question changed after validation. Validate the sheet again before updating.",
                    }
                )
                continue

            changed_fields = assessment_changed_fields(existing, incoming)
            if not changed_fields:
                results.append(
                    {
                        "_id": question_id,
                        "uploadAction": "unchanged",
                        "changedFields": [],
                    }
                )
                continue

            merged = {**existing, **incoming, "_id": question_id}
            updated = bytexl_post("/api/questions", merged)
            item = updated.get("data") if isinstance(updated, dict) and isinstance(updated.get("data"), dict) else updated
            if not isinstance(item, dict):
                item = {}
            updated_id = item.get("_id") or question_id
            if updated_id != question_id:
                results.append(
                    {
                        "status": "failed",
                        "questionId": question_id,
                        "message": "ByteXL returned a different question ID; update was not accepted.",
                    }
                )
                continue
            results.append(
                {
                    **item,
                    "_id": question_id,
                    "uploadAction": "updated",
                    "changedFields": changed_fields,
                }
            )
        except HTTPException as exc:
            results.append(
                {"status": "failed", "questionId": question_id, "message": str(exc.detail)}
            )
    return results


def upsert_assessment_questions(questions: list[dict[str, Any]]) -> list[Any]:
    results = bytexl_post("/api/questions/batch", questions)
    if not isinstance(results, list):
        raise HTTPException(502, "ByteXL returned an unexpected batch upload response")

    upserted: list[Any] = []
    for index, result in enumerate(results):
        if isinstance(result, dict) and result.get("_id"):
            upserted.append({**result, "uploadAction": "created"})
            continue

        duplicate_id = duplicate_question_id(result)
        if duplicate_id and not has_non_duplicate_error(result) and index < len(questions):
            try:
                upserted.append(update_duplicate_question(duplicate_id, questions[index]))
            except HTTPException as exc:
                upserted.append({"status": "failed", "message": str(exc.detail)})
            continue

        upserted.append(result)
    return upserted


SET_TAG_PATTERNS: dict[int, re.Pattern[str]] = {
    number: re.compile(rf"(?:^|[^a-z0-9])set\s*[-_]?\s*{number}(?:$|[^a-z0-9])", re.IGNORECASE)
    for number in (1, 2)
}


def is_set_question(question: Any, set_number: int) -> bool:
    """Match a question's tags against "set N" regardless of exact wording.

    Tag text is inconsistent across courses ("python - set 2", "ai - Set 1",
    "Security and Reliability - Set 1", "cloud security - set 1"), but every
    variant contains the literal "set N" substring somewhere, so a loose
    regex search is more robust than trying to match a canonical tag format.
    """
    if not isinstance(question, dict):
        return False
    pattern = SET_TAG_PATTERNS.get(set_number)
    if pattern is None:
        return False
    tags = question.get("tags")
    values = tags if isinstance(tags, list) else [tags]
    return any(pattern.search(str(value or "")) for value in values)


def is_set_two_question(question: Any) -> bool:
    return is_set_question(question, 2)


def normalize_assessment_question_title(value: Any) -> str:
    return " ".join(str(value or "").split()).casefold()


_LIST_CACHE: dict = {}
_LIST_LOCK = threading.Lock()
_LIST_GATES: dict = {}
LIST_TTL = 300


def clear_list_cache():
    """Forget the remembered ByteXL lists; called after anything is written so the next check sees it."""
    with _LIST_LOCK:
        _LIST_CACHE.clear()
    studio.clear_picker()


_STALE_KEYS = {("series",), ("tests",), ("courses",)}
LIST_STALE = 6 * 3600     # an expired list is still served, at once, while a new one is fetched behind it


def cached_list(key, build, stale=False):
    """Remember a big ByteXL list for a few minutes. One download per list at a time; others wait and reuse it.
    After the few minutes the old copy is still answered immediately and replaced in the background, so a tab never
    waits on a 20-second download just because someone last looked a while ago. Only for small lists (stale=True): the big ones
    are dropped when they expire, because the host has 512 MB."""
    with _LIST_LOCK:
        hit = _LIST_CACHE.get(key)
        if hit and time.time() - hit[0] < LIST_TTL:
            return hit[1]
        gate = _LIST_GATES.setdefault(key, threading.Lock())
    if stale and hit and time.time() - hit[0] < LIST_STALE:
        if gate.acquire(blocking=False):
            def again():
                try:
                    _cached_list_build(key, build)
                except Exception:
                    pass
                finally:
                    gate.release()
            threading.Thread(target=again, daemon=True).start()
        return hit[1]
    with gate:
        with _LIST_LOCK:
            hit = _LIST_CACHE.get(key)
            if hit and time.time() - hit[0] < LIST_TTL:
                return hit[1]
        return _cached_list_build(key, build)


def _cached_list_build(key, build):
    value = build()
    with _LIST_LOCK:
        now = time.time()
        for old in [k for k, (at, _) in _LIST_CACHE.items() if now - at >= (LIST_STALE if k in _STALE_KEYS else LIST_TTL)]:
            del _LIST_CACHE[old]                       # an expired list is only dead weight in memory
        while len(_LIST_CACHE) >= 3:                   # and never keep more than a few of the big ones
            del _LIST_CACHE[min(_LIST_CACHE, key=lambda k: _LIST_CACHE[k][0])]
        _LIST_CACHE[key] = (now, value)
    course_package.release_memory()
    return value


QUESTIONS_PATH = "/api/questions?status=published&summaryScreen=true"
QI_FRESH = 15 * 60          # a saved question index younger than this is used as it is; older is used at once and renewed behind
_QI = {"at": 0.0, "title": {}, "dups": set(), "id": {}, "lock": threading.Lock(), "build": threading.Lock(), "running": False, "error": ""}


def _qi_pack(item):
    return (item.get("_id"), item.get("title"), item.get("type"), tuple(item.get("tags") or ()), item.get("status"))


def _qi_unpack(rec):
    return {"_id": rec[0], "title": rec[1], "type": rec[2], "tags": list(rec[3]), "status": rec[4]}


def question_index_state():
    return dict(at=_QI["at"], size=len(_QI["id"]), building=_QI["running"], error=_QI["error"])


def build_question_index():
    """One pass over ByteXL's published questions, kept as a title and id lookup. About ten seconds on a good connection, so it runs
    behind the scenes and a check reads the saved copy instead of scanning 245 MB each time."""
    with _QI["build"]:
        if time.time() - _QI["at"] < 60:          # someone just finished one
            return
        _QI["running"], _QI["error"] = True, ""
        try:
            by_title, dups, by_id = {}, set(), {}
            for item in bytexl_stream_large(QUESTIONS_PATH):
                rec = _qi_pack(item)
                if not rec[0] or not rec[1]:
                    continue
                if rec[1] in by_title:
                    dups.add(rec[1])
                by_title[rec[1]] = rec
                by_id[rec[0]] = rec
            with _QI["lock"]:
                _QI.update(at=time.time(), title=by_title, dups=dups, id=by_id)
        except Exception as exc:
            _QI["error"] = str(getattr(exc, "detail", exc))
            raise
        finally:
            _QI["running"] = False
            course_package.release_memory()


def question_index_ready(refresh=True):
    """The index, built now if there is none yet. An older one is used at once and renewed in the background."""
    if not _QI["id"]:
        build_question_index()
    elif refresh and time.time() - _QI["at"] > QI_FRESH and not _QI["running"]:
        threading.Thread(target=_renew_question_index, daemon=True).start()


def _renew_question_index():
    try:
        _QI["at"] = min(_QI["at"], time.time() - 61)      # so the "just finished" guard lets this one run
        build_question_index()
    except Exception:
        pass


def question_index_add(item):
    """A question this server has just created is known at once, so a second check does not think it is new."""
    rec = _qi_pack({"status": "published", **{k: v for k, v in item.items() if v is not None}})
    if not rec[0] or not rec[1]:
        return
    with _QI["lock"]:
        if rec[1] in _QI["title"] and _QI["title"][rec[1]][0] != rec[0]:
            _QI["dups"].add(rec[1])
        _QI["title"][rec[1]] = rec
        _QI["id"][rec[0]] = rec


def published_questions_named(titles) -> list[dict[str, Any]]:
    """The published questions whose title is in `titles`, from the saved index (a title used twice comes back twice)."""
    question_index_ready()
    out = []
    with _QI["lock"]:
        for title in titles:
            rec = _QI["title"].get(title)
            if rec:
                out.append(_qi_unpack(rec))
                if title in _QI["dups"]:
                    out.append(_qi_unpack(rec))
    return out


def published_questions_by_id(ids) -> list[dict[str, Any]]:
    question_index_ready()
    with _QI["lock"]:
        return [_qi_unpack(_QI["id"][i]) for i in ids if i in _QI["id"]]


def _slim(keys):
    return lambda item: {k: item[k] for k in keys if k in item}


def published_tests_cached() -> list[dict[str, Any]]:
    slim = _slim(("_id", "title"))
    return cached_list(("tests",), lambda: [slim(t) for t in bytexl_stream_large("/api/tests?builderListView=true")], stale=True)


def platform_lists():
    """(series, course titles, ids of series a course page uses): one download shared by Reviews and Add to course, saved between wake-ups."""
    return studio.picker_lists()


def courses_cached() -> list[dict[str, Any]]:
    slim = _slim(("_id", "title", "createdBy", "authors"))
    return cached_list(("courses",), lambda: [slim(c) for c in bytexl_stream_large("/api/courses")], stale=True)


def published_question_items() -> list[dict[str, Any]]:
    response = bytexl_get("/api/questions?status=published&summaryScreen=true")
    if isinstance(response, list):
        items = response
    elif isinstance(response, dict):
        items = response.get("items") or response.get("data") or []
    else:
        items = []
    if not isinstance(items, list):
        raise HTTPException(502, "ByteXL returned an unexpected question list")
    return [item for item in items if isinstance(item, dict)]


def published_test_items() -> list[dict[str, Any]]:
    response = bytexl_get("/api/tests?builderListView=true")
    if isinstance(response, list):
        items = response
    elif isinstance(response, dict):
        items = response.get("items") or response.get("data") or []
    else:
        items = []
    if not isinstance(items, list):
        raise HTTPException(502, "ByteXL returned an unexpected test list")
    return [item for item in items if isinstance(item, dict)]


STRUCTURED_TITLE_RE = re.compile(
    r"^(?P<course>.+?)\s+-\s+(?P<kind>MCQ|Coding(?:\s+Question)?s?)\s*(?:-\s*)?"
    r"(?P<unit>\d+)\.(?P<set>\d+)\.(?P<order>\d+)\s*$",
    re.IGNORECASE,
)


def parse_structured_question_title(question: dict[str, Any], set_number: int) -> Optional[dict[str, Any]]:
    if not is_set_question(question, set_number):
        return None
    title = " ".join(str(question.get("title") or "").split())
    match = STRUCTURED_TITLE_RE.fullmatch(title)
    if not match or int(match.group("set")) != set_number:
        return None
    return {
        "course": match.group("course").strip(),
        "unit": int(match.group("unit")),
        "order": int(match.group("order")),
        "kind": "coding" if match.group("kind").lower().startswith("coding") else "mcq",
    }


def parse_set_two_question_title(question: dict[str, Any]) -> Optional[dict[str, Any]]:
    return parse_structured_question_title(question, 2)


def assessment_title_for_group(course: str, unit: int, set_number: int) -> str:
    display_course = re.sub(
        r"^Introduction to Artificial Intelligence$",
        "Intro to Artificial Intelligence",
        course,
        flags=re.IGNORECASE,
    )
    # Set 2 titles are unchanged from before this was generalized, since
    # production already has tests and dedup logic keyed on that exact form.
    suffix = "" if set_number == 2 else f" (Set {set_number})"
    return f"{display_course} - Assessment {unit}{suffix}"


def normalize_assessment_test_title(value: Any) -> str:
    title = " ".join(str(value or "").split()).casefold()
    title = title.replace("introduction to artificial intelligence", "intro to artificial intelligence")
    title = re.sub(r"\(\s*v\d+\s*\)", " ", title, flags=re.IGNORECASE)
    return re.sub(r"[^a-z0-9]+", " ", title).strip()


def assessment_group_key(course: str, unit: int, set_number: int) -> str:
    canonical = f"{course.casefold()}|{unit}|set{set_number}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def fetch_test_question_ids(test_id: str) -> frozenset[str]:
    detail = bytexl_get(f"/api/tests/{test_id}")
    data = detail.get("data") if isinstance(detail, dict) else None
    data = data if isinstance(data, dict) else (detail if isinstance(detail, dict) else {})
    questions = data.get("questions") if isinstance(data, dict) else None
    if not isinstance(questions, list):
        return frozenset()
    return frozenset(str(question["_id"]) for question in questions if isinstance(question, dict) and question.get("_id"))


def find_existing_test_by_question_ids(
    question_ids: list[str],
    tests: list[dict[str, Any]],
    detail_cache: dict[str, frozenset[str]],
) -> Optional[dict[str, Any]]:
    """Fall back to matching by exact question-set when titles disagree.

    ByteXL's existing Set 2 assessments use inconsistent naming per course
    ("Introduction to AI" vs "Introduction to Artificial Intelligence",
    "(v1)" suffixes, hyphen spacing) so exact-title matching alone misses
    real duplicates. Tests created by this tool (standardized assessments
    and quizzes) are rare platform-wide (dozens, not thousands), so checking
    their actual question ids is cheap and unambiguous: a hash-id collision
    across an entire question set is not something that happens by chance.
    """
    wanted = frozenset(question_ids)
    for test in tests:
        if test.get("testIntent") not in ("standardizedAssessment", "quiz"):
            continue
        if test.get("questionsCount") != len(wanted):
            continue
        test_id = str(test.get("_id") or "")
        if not test_id:
            continue
        if test_id not in detail_cache:
            try:
                detail_cache[test_id] = fetch_test_question_ids(test_id)
            except HTTPException:
                detail_cache[test_id] = frozenset()
        if detail_cache[test_id] and detail_cache[test_id] == wanted:
            return test
    return None


def set_assessment_candidates(
    questions: list[dict[str, Any]],
    tests: list[dict[str, Any]],
    set_number: int,
) -> dict[str, Any]:
    groups: dict[tuple[str, int], list[dict[str, Any]]] = {}
    structured_count = 0
    set_count = 0
    for question in questions:
        if not is_set_question(question, set_number):
            continue
        set_count += 1
        parsed = parse_structured_question_title(question, set_number)
        if not parsed or not question.get("_id"):
            continue
        structured_count += 1
        key = (parsed["course"], parsed["unit"])
        groups.setdefault(key, []).append({**question, "_setInfo": parsed})

    existing_by_title: dict[str, dict[str, Any]] = {}
    for test in tests:
        key = normalize_assessment_test_title(test.get("title"))
        if key and test.get("_id"):
            existing_by_title.setdefault(key, test)

    detail_cache: dict[str, frozenset[str]] = {}
    candidates: list[dict[str, Any]] = []
    for (course, unit), items in groups.items():
        items.sort(key=lambda question: (question["_setInfo"]["order"], str(question.get("_id"))))
        orders = [question["_setInfo"]["order"] for question in items]
        duplicate_orders = sorted({order for order in orders if orders.count(order) > 1})
        title = assessment_title_for_group(course, unit, set_number)
        question_ids = [str(question["_id"]) for question in items]
        existing = existing_by_title.get(normalize_assessment_test_title(title))
        if not existing:
            existing = find_existing_test_by_question_ids(question_ids, tests, detail_cache)
        kinds = sorted({question["_setInfo"]["kind"] for question in items})
        duration = 60 if "coding" in kinds else 30
        candidates.append(
            {
                "groupKey": assessment_group_key(course, unit, set_number),
                "course": course,
                "unit": unit,
                "set": set_number,
                "title": title,
                "duration": duration,
                "questionCount": len(items),
                "questionTypes": kinds,
                "firstQuestion": items[0].get("title") or "",
                "lastQuestion": items[-1].get("title") or "",
                "questionIds": question_ids,
                "ready": not duplicate_orders,
                "issues": ([f"Duplicate question numbers: {', '.join(map(str, duplicate_orders))}"] if duplicate_orders else []),
                "existingTest": (
                    {
                        "_id": existing.get("_id"),
                        "title": existing.get("title"),
                        "status": existing.get("status"),
                        "editUrl": f'{BYTEXL_API_BASE}/tests/_edit/{existing.get("_id")}/{assessment_url_slug(existing.get("title") or title)}',
                    }
                    if existing
                    else None
                ),
            }
        )

    candidates.sort(key=lambda candidate: (candidate["course"].casefold(), candidate["unit"]))
    return {
        "candidates": candidates,
        "set": set_number,
        "setQuestionCount": set_count,
        "structuredQuestionCount": structured_count,
        "unstructuredQuestionCount": set_count - structured_count,
        "candidateCount": len(candidates),
        "readyCount": sum(candidate["ready"] and not candidate["existingTest"] for candidate in candidates),
        "existingCount": sum(bool(candidate["existingTest"]) for candidate in candidates),
    }


def assessment_url_slug(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", str(title or "").lower()).strip("-")
    return slug or "assessment"


def subject_set_pool(subject: str, set_number: int, questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    subject_key = subject.strip().casefold()
    return [
        question
        for question in questions
        if is_set_question(question, set_number)
        and subject_key in [str(item).casefold() for item in (question.get("subjects") or [])]
    ]


def blueprint_order_key(question: dict[str, Any]) -> tuple[int, str]:
    title = str(question.get("title") or "")
    match = re.search(r"\.\d+\.(\d+)", title)
    return (int(match.group(1)) if match else 10**6, title)


def normalize_blueprint_difficulties(value: Any) -> set[str]:
    if not value:
        return set()
    values = value if isinstance(value, list) else [value]
    return {str(item).strip().casefold() for item in values if str(item).strip()}


def blueprint_pool_by_topic(
    pool: list[dict[str, Any]],
    topics: list[str],
    question_type: str,
    difficulties: set[str],
) -> dict[str, list[dict[str, Any]]]:
    pools: dict[str, list[dict[str, Any]]] = {}
    for topic in topics:
        matched = [
            question
            for question in pool
            if question.get("type") == question_type
            and topic in (question.get("topics") or [])
            and (not difficulties or str(question.get("difficulty") or "").casefold() in difficulties)
        ]
        matched.sort(key=blueprint_order_key)
        pools[topic] = matched
    return pools


def blueprint_round_robin(
    pools: dict[str, list[dict[str, Any]]], topics: list[str], count: int
) -> list[dict[str, Any]]:
    """Spread the pick evenly across topics instead of draining the first one.

    A blueprint row can merge several curriculum topics into one assessment
    (e.g. OOP + modules + standard library). Taking the requested count
    straight off the first topic's pool would make the test lopsided, so
    this takes one question per topic per pass until the count is met or
    every pool is exhausted.
    """
    taken: list[dict[str, Any]] = []
    cursors = {topic: 0 for topic in topics}
    while len(taken) < count:
        progressed = False
        for topic in topics:
            if len(taken) >= count:
                break
            pool = pools[topic]
            idx = cursors[topic]
            if idx < len(pool):
                taken.append(pool[idx])
                cursors[topic] += 1
                progressed = True
        if not progressed:
            break
    return taken


VALID_TEST_INTENTS = {"standardizedAssessment", "quiz"}


def resolve_blueprint_row(
    pool: list[dict[str, Any]],
    row: dict[str, Any],
    tests: list[dict[str, Any]],
    detail_cache: Optional[dict[str, frozenset[str]]] = None,
) -> dict[str, Any]:
    title = " ".join(str(row.get("title") or "").split())
    topics = [str(topic).strip() for topic in (row.get("topics") or []) if str(topic).strip()]
    mcq_count = int(row.get("mcqCount") or 0)
    coding_count = int(row.get("codingCount") or 0)
    # `row.get("duration") or 30` would silently turn an explicit 0 (e.g. an
    # untimed quiz) into 30, since 0 is falsy — check for absence instead.
    raw_duration = row.get("duration")
    duration = int(raw_duration) if raw_duration is not None else 30
    difficulties = normalize_blueprint_difficulties(row.get("difficulty"))

    test_intent = str(row.get("testIntent") or "standardizedAssessment").strip()
    if test_intent not in VALID_TEST_INTENTS:
        raise HTTPException(400, f'testIntent must be one of {sorted(VALID_TEST_INTENTS)}, got "{test_intent}"')
    lab_mode = row.get("labMode")
    lab_mode = bool(lab_mode) if lab_mode is not None else test_intent == "quiz"

    mcq_pools = blueprint_pool_by_topic(pool, topics, "multipleChoice", difficulties)
    coding_pools = blueprint_pool_by_topic(pool, topics, "coding", difficulties)
    mcq_selected = blueprint_round_robin(mcq_pools, topics, mcq_count)
    coding_selected = blueprint_round_robin(coding_pools, topics, coding_count)

    mcq_available = sum(len(items) for items in mcq_pools.values())
    coding_available = sum(len(items) for items in coding_pools.values())

    question_ids = [str(question["_id"]) for question in mcq_selected + coding_selected]
    if detail_cache is None:
        detail_cache = {}
    existing = find_existing_test_by_question_ids(question_ids, tests, detail_cache) if question_ids else None

    difficulty_note = f" at difficulty {'/'.join(sorted(difficulties))}" if difficulties else ""
    issues: list[str] = []
    if len(mcq_selected) < mcq_count:
        issues.append(f"Needs {mcq_count} MCQs{difficulty_note}, only {mcq_available} available")
    if len(coding_selected) < coding_count:
        issues.append(f"Needs {coding_count} coding problems{difficulty_note}, only {coding_available} available")

    return {
        "title": title,
        "topics": topics,
        "difficulty": sorted(difficulties),
        "duration": duration,
        "testIntent": test_intent,
        "labMode": lab_mode,
        "mcqRequested": mcq_count,
        "codingRequested": coding_count,
        "mcqAvailable": mcq_available,
        "codingAvailable": coding_available,
        "mcqSelectedCount": len(mcq_selected),
        "codingSelectedCount": len(coding_selected),
        "questionIds": question_ids,
        "ready": not issues and not existing,
        "issues": issues,
        "existingTest": (
            {
                "_id": existing.get("_id"),
                "title": existing.get("title"),
                "editUrl": f'{BYTEXL_API_BASE}/tests/_edit/{existing.get("_id")}/{assessment_url_slug(existing.get("title") or title)}',
            }
            if existing
            else None
        ),
    }


def build_standardized_assessment_payload(
    title: str,
    duration: int,
    status: str,
    shuffle_questions: bool,
    question_ids: list[str],
    test_intent: str = "standardizedAssessment",
    lab_mode: bool = False,
) -> dict[str, Any]:
    return {
        "title": title,
        "name": "",
        "description": "",
        "tags": [],
        "status": status,
        "testIntent": test_intent,
        "labMode": lab_mode,
        "timeLimit": duration,
        "showInstructionsOnStart": False,
        "shuffleQuestions": shuffle_questions,
        "captureUserImages": False,
        "recordSession": False,
        "forceFullScreen": False,
        "captureTabSwitches": False,
        "closeAfterNumberOfTabSwitches": 0,
        "showReportAfterTest": False,
        "sendReportViaEmail": False,
        "showReportAfter": "",
        "questions": question_ids,
        "enableSections": False,
        "sections": [],
    }


def get_bytexl_id() -> str:
    """Fetch a section ID without making a brief upstream outage fatal.

    Product uploads only call this endpoint when they need to create a missing
    section.  The endpoint is small but external, and a cold connection or a
    transient 5xx previously aborted the entire upload on the first attempt.
    """
    token = get_content_token()
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    last_error = ""

    for attempt in range(3):
        try:
            resp = requests.get(
                f"{BYTEXL_API_BASE}/api/getId",
                headers=headers,
                timeout=30,
            )
            resp.raise_for_status()
            result = resp.json()
            value = result.get("id") if isinstance(result, dict) else None
            if value:
                return str(value)
            last_error = "ByteXL returned a response without an id"
        except requests.RequestException as exc:
            upstream_response = getattr(exc, "response", None)
            if upstream_response is not None:
                last_error = f"ByteXL returned HTTP {upstream_response.status_code}"
            else:
                last_error = str(exc)
        except ValueError:
            last_error = "ByteXL returned an invalid response"

        if attempt < 2:
            time.sleep(0.25 * (attempt + 1))

    detail = last_error or "ByteXL did not return an id"
    raise HTTPException(502, f"Could not create a ByteXL id after 3 attempts: {detail}")


def svg_to_png(data: bytes, width: int = 1200) -> Optional[bytes]:
    """Rasterise an SVG to PNG; None when no rasteriser is installed or it fails."""
    try:
        import resvg_py
    except ImportError:
        return None
    try:
        out = resvg_py.svg_to_bytes(svg_string=data.decode("utf-8", "replace"), width=width)
        out = bytes(out)
        return out if out.startswith(b"\x89PNG") else None
    except Exception:
        return None


_IMAGE_LOCK = threading.Lock()


def _image_cache_file() -> Path:
    return Path(os.environ.get("SYNC_STATE_DIR") or Path(__file__).parent / "sync_state") / "image_urls.json"


def image_cache_get(key: str) -> Optional[str]:
    """URL of an identical image already uploaded, so a retried sync never repeats finished work."""
    try:
        with _IMAGE_LOCK:
            return json.loads(_image_cache_file().read_text()).get(key)
    except Exception:
        return None


def image_cache_put(key: str, url: str) -> None:
    try:
        with _IMAGE_LOCK:
            path = _image_cache_file()
            try:
                table = json.loads(path.read_text())
            except Exception:
                table = {}
            table[key] = url
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(table))
    except Exception:
        pass


def upload_to_s3(filename: str, data: bytes, subtype: str) -> str:
    token = get_upload_token()
    if not token:
        raise RuntimeError("BYTEXL_UPLOAD_TOKEN is not configured")

    ext = Path(filename).suffix.lower()
    cache_key = hashlib.sha256(subtype.encode() + b"|" + filename.encode() + b"|" + data).hexdigest()
    cached = image_cache_get(cache_key)
    if cached:
        return cached
    try:
        resp = None
        for attempt in range(4):
            try:
                resp = requests.post(
                    BYTEXL_UPLOAD_URL,
                    data={"upload_file_type": "content", "upload_file_subtype": subtype},
                    files={"upload_file": (filename, io.BytesIO(data), MIME.get(ext, "application/octet-stream"))},
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=(10, 90),
                )
                if resp.status_code < 500 and resp.status_code != 429:
                    break
            except (requests.Timeout, requests.ConnectionError):
                if attempt == 3:
                    raise
            time.sleep(1.5 * (attempt + 1))
        resp.raise_for_status()
        result = resp.json()
    except requests.RequestException as exc:
        upstream_response = getattr(exc, "response", None)
        detail = ""
        if upstream_response is not None:
            detail = str(getattr(upstream_response, "text", "") or "").strip()[:300]
            if detail.lower().startswith(("<!doctype html", "<html")):
                detail = f"upstream returned HTTP {upstream_response.status_code}"
        suffix = f": {detail}" if detail else f": {exc}"
        raise HTTPException(502, f"ByteXL image upload failed{suffix}") from exc
    except ValueError as exc:
        raise HTTPException(502, "ByteXL image upload returned an invalid response") from exc

    if not isinstance(result, dict):
        raise HTTPException(502, "ByteXL image upload returned an invalid response")
    url = result.get("url")
    if result.get("status") != "success" or not url:
        message = result.get("message") or result.get("error") or "no image URL was returned"
        raise HTTPException(502, f"ByteXL image upload failed: {message}")
    image_cache_put(cache_key, url)
    return url


def content_addressed_image_name(filename: str, data: bytes) -> str:
    """Return a stable S3 name that cannot collide with a different image.

    Course ZIPs commonly repeat names such as ``01_intro.png`` in every unit.
    ByteXL stores uploads by subtype and filename, so sending only that basename
    allows a later unit to overwrite an earlier unit's image.  Key the stored
    name by the actual uploaded bytes while retaining a readable stem.
    """
    path = Path(filename or "image")
    ext = path.suffix.lower()
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", path.stem).strip("-._")[:80] or "image"
    digest = hashlib.sha256(data).hexdigest()[:16]
    return f"{stem}-{digest}{ext}"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40] or "content"


def normalize_match_text(text: str) -> str:
    text = unquote(str(text or "")).lower()
    text = re.sub(r"\.(md|markdown)$", "", text)
    text = re.sub(r"^[\s_-]*(unit|chapter)?\s*\d+\s*[-_:.)]*\s*", "", text)
    text = text.replace("&", " and ")
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def similarity(left: str, right: str) -> float:
    left_norm = normalize_match_text(left)
    right_norm = normalize_match_text(right)
    if not left_norm or not right_norm:
        return 0
    if left_norm == right_norm:
        return 1
    if left_norm in right_norm or right_norm in left_norm:
        return 0.92
    return SequenceMatcher(None, left_norm, right_norm).ratio()


def extract_unit(path: str) -> dict[str, Any]:
    parts = [part for part in normalize_zip_path(path).split("/") if part]
    for part in parts[:-1]:
        match = re.match(r"^\s*Unit\s+(\d+)\s*[-:]\s*(.+?)\s*$", part, re.IGNORECASE)
        if match:
            return {"number": int(match.group(1)), "title": match.group(2).strip(), "folder": part}
    folder = parts[-2] if len(parts) > 1 else ""
    return {"number": None, "title": folder.strip(), "folder": folder}


def extract_topic_number(path: str) -> Optional[int]:
    stem = PurePosixPath(path).stem
    match = re.match(r"^\s*(\d{1,3})(?:[\s_.-]+|$)", stem)
    if match:
        return int(match.group(1))

    match = re.match(r"^\s*(?:topic|lesson|page|module)\s*(\d{1,3})(?:[\s_.:-]+|$)", stem, re.IGNORECASE)
    return int(match.group(1)) if match else None


def natural_sort_key(text: str) -> tuple[tuple[int, Any], ...]:
    parts = re.split(r"(\d+)", normalize_zip_path(text).lower())
    return tuple((0, int(part)) if part.isdigit() else (1, part) for part in parts)


def fallback_topic_title(path: str) -> str:
    stem = re.sub(r"^\s*\d{1,3}(?:[\s_.-]+|$)", "", PurePosixPath(path).stem)
    stem = re.sub(r"^\s*(?:topic|lesson|page|module)\s*\d{1,3}(?:[\s_.:-]+|$)", "", stem, flags=re.IGNORECASE)
    words = re.sub(r"[_-]+", " ", stem).strip()
    return words[:1].upper() + words[1:] if words else PurePosixPath(path).stem


def parse_readme_topics(files: list[dict[str, str]]) -> dict[str, str]:
    """Return explicit topic titles declared by README tables.

    A README title is authoritative. Filenames are deliberately kept short for
    portability and therefore cannot preserve punctuation, acronyms, symbols,
    or the end of long titles.
    """
    topic_titles: dict[str, str] = {}
    for item in files:
        path = normalize_zip_path(item.get("path", ""))
        if PurePosixPath(path).name.lower() != "readme.md":
            continue
        folder = PurePosixPath(path).parent.as_posix()
        for line in item.get("markdown", "").splitlines():
            if "|" not in line or ".md" not in line:
                continue
            cols = [col.strip() for col in line.strip().strip("|").split("|")]
            if len(cols) < 3 or not re.match(r"^\d+$", cols[0]):
                continue
            link_match = re.search(r"\(([^)]+\.md)\)", cols[1], re.IGNORECASE)
            if not link_match:
                continue
            linked = normalize_zip_path(posixpath.join(folder, unquote(link_match.group(1))))
            title = re.sub(r"`", "", cols[2]).strip()
            if title:
                topic_titles[linked] = title
    return topic_titles


def markdown_records(files: list[dict[str, str]]) -> list[dict[str, Any]]:
    titles = parse_readme_topics(files)
    records = []
    for index, item in enumerate(files):
        path = normalize_zip_path(item.get("path", ""))
        if any(part.lower() in SKIP_ZIP_PARTS for part in path.split("/")):
            continue
        name = PurePosixPath(path).name.lower()
        if not path.lower().endswith((".md", ".markdown")):
            continue
        if name == "readme.md" or name.startswith("onecompiler-"):
            continue
        unit = extract_unit(path)
        records.append(
            {
                "path": path,
                "markdown": item.get("markdown", ""),
                "unitNumber": unit["number"],
                "unitTitle": unit["title"] or "Imported Content",
                "topicNumber": extract_topic_number(path),
                "topicTitle": titles.get(path) or fallback_topic_title(path),
                "zipIndex": index,
            }
        )
    # Sort numerically when filenames expose an order, and otherwise preserve
    # the uploaded ZIP order instead of falling back to lexicographic order
    # where Topic 10 would appear before Topic 2.
    records.sort(
        key=lambda r: (
            r["unitNumber"] if r["unitNumber"] is not None else 9999,
            r["topicNumber"] if r["topicNumber"] is not None else r["zipIndex"],
            natural_sort_key(r["path"]),
        )
    )
    return records


def find_section(content: dict[str, Any], record: dict[str, Any]) -> tuple[Optional[dict[str, Any]], float]:
    best = (None, 0.0)
    for section in content.get("contentSections", []) or []:
        score = similarity(record["unitTitle"], section.get("title", ""))
        if score > best[1]:
            best = (section, score)
    return best


def find_page(section: dict[str, Any], record: dict[str, Any]) -> tuple[Optional[dict[str, Any]], float, str]:
    pages = section.get("contentPages", []) or []
    best = (None, 0.0, "title")
    for page in pages:
        score = similarity(record["topicTitle"], page.get("title", ""))
        if score > best[1]:
            best = (page, score, "title")
    topic_number = record.get("topicNumber")
    if topic_number and 1 <= topic_number <= len(pages):
        by_position = pages[topic_number - 1]
        position_score = similarity(record["topicTitle"], by_position.get("title", ""))
        if position_score >= 0.5 and position_score >= best[1] - 0.1:
            return by_position, max(position_score, 0.75), "position"
    return best


def find_page_anywhere(content: dict[str, Any], record: dict[str, Any]) -> tuple[Optional[dict[str, Any]], Optional[dict[str, Any]], float]:
    """The same lesson wherever it already sits in the series, matched by its title. A unit that was named differently the first time
    ("Unit 1" against "01 - Unit I - Data Representation...") must not make the lesson look new. If it is in two places, the one whose
    unit title is closer wins."""
    best, key = (None, None, 0.0), (0.0, 0.0)
    for section in content.get("contentSections", []) or []:
        unit_score = similarity(record["unitTitle"], section.get("title", ""))
        for page in section.get("contentPages", []) or []:
            score = similarity(record["topicTitle"], page.get("title", ""))
            if score >= 0.9 and (score, unit_score) > key:
                best, key = (section, page, score), (score, unit_score)
    return best


def build_upload_plan(
    content: dict[str, Any],
    records: list[dict[str, Any]],
    create_missing: bool,
) -> dict[str, Any]:
    plan = []
    unmatched = []
    updates = creates = 0
    seen_targets: set[str] = set()

    for record in records:
        section, section_score = find_section(content, record)
        section_action = "update"
        anywhere = None
        if not section or section_score < 0.72:
            anywhere = find_page_anywhere(content, record)
            if anywhere[1] is not None:                 # the lesson is already in the series, under a unit with another name
                section, section_score = anywhere[0], 0.72
            elif not create_missing:
                unmatched.append({**record, "reason": "No matching unit/chapter"})
                continue
            else:
                section = None
                section_action = "create"

        page = None
        page_score = 0.0
        page_match = "new"
        page_action = "create"
        if section:
            if anywhere is not None and anywhere[1] is not None:
                page, page_score, page_match = anywhere[1], anywhere[2], "title"
            else:
                page, page_score, page_match = find_page(section, record)
            if (not page or page_score < 0.62) and anywhere is None:
                found = find_page_anywhere(content, record)       # not in this unit, but in another one
                if found[1] is not None:
                    section, section_score = found[0], max(section_score, 0.72)
                    page, page_score, page_match = found[1], found[2], "title"
            if page and page_score >= 0.62:
                page_action = "update"
            elif not create_missing:
                unmatched.append({**record, "reason": "No matching topic"})
                continue
            else:
                page = None

        target_key = page.get("_id") if page else f"new:{record['unitTitle']}:{record['topicNumber']}:{record['topicTitle']}"
        if target_key in seen_targets:
            unmatched.append({**record, "reason": "Duplicate target topic"})
            continue
        seen_targets.add(target_key)

        if page_action == "update":
            updates += 1
        else:
            creates += 1

        plan.append(
            {
                "path": record["path"],
                "unitTitle": record["unitTitle"],
                "topicTitle": record["topicTitle"],
                "topicNumber": record.get("topicNumber"),
                "sectionAction": section_action,
                "sectionId": section.get("_id") if section else None,
                "matchedSectionTitle": section.get("title") if section else None,
                "sectionScore": round(section_score, 3) if section else 0,
                "pageAction": page_action,
                "pageId": page.get("_id") if page else None,
                "matchedPageTitle": page.get("title") if page else None,
                "pageScore": round(page_score, 3) if page else 0,
                "pageMatch": page_match,
            }
        )

    return {
        "readingId": content.get("_id"),
        "readingTitle": content.get("title"),
        "records": len(records),
        "matched": len(plan),
        "updates": updates,
        "creates": creates,
        "unmatched": unmatched,
        "items": plan,
        "canUpload": len(plan) > 0 and len(unmatched) == 0,
    }


def fetch_content(reading_id: str) -> dict[str, Any]:
    result = bytexl_get(f"/api/content/{reading_id}")
    if result.get("status") == "failed" or not result.get("data"):
        raise HTTPException(404, result.get("message") or "Reading material not found")
    return result["data"]


def fetch_content_page(page_id: str) -> dict[str, Any]:
    result = bytexl_get(f"/api/content-page/{page_id}")
    if result.get("status") == "failed" or not result.get("data"):
        raise HTTPException(404, result.get("message") or f"Topic not found: {page_id}")
    return result["data"]


def save_content_page(page: dict[str, Any]) -> dict[str, Any]:
    result = bytexl_post("/api/content-page", page)
    if result.get("status") == "failed" or not result.get("data"):
        raise HTTPException(502, result.get("message") or "ByteXL topic save failed")
    return result["data"]


review_source.configure_writer(save_content_page)


def save_content(content: dict[str, Any]) -> dict[str, Any]:
    result = bytexl_post("/api/content", content)
    if result.get("status") == "failed":
        raise HTTPException(502, result.get("message") or "ByteXL content save failed")
    return result.get("data") or content


def content_page_ref(page: dict[str, Any], fallback_title: str) -> dict[str, Any]:
    return {
        "_id": page.get("_id"),
        "title": page.get("title") or fallback_title,
        "publishStatus": page.get("publishStatus") or "published",
    }


def reorder_section_pages(
    section: dict[str, Any],
    ordered_page_ids: list[str],
    saved_page_refs: dict[str, dict[str, Any]],
    replace_all: bool,
) -> None:
    pages = section.get("contentPages", []) or []
    pages_by_id = {page.get("_id"): page for page in pages if page.get("_id")}
    ordered_pages = []
    seen_page_ids: set[str] = set()

    for page_id in ordered_page_ids:
        if not page_id or page_id in seen_page_ids:
            continue
        page_ref = pages_by_id.get(page_id) or saved_page_refs.get(page_id)
        if not page_ref:
            continue
        if page_id in saved_page_refs:
            page_ref = {**page_ref, **saved_page_refs[page_id]}
        ordered_pages.append(page_ref)
        seen_page_ids.add(page_id)

    if replace_all:
        section["contentPages"] = ordered_pages
    else:
        section["contentPages"] = ordered_pages + [
            page for page in pages if page.get("_id") not in seen_page_ids
        ]


def read_index() -> str:
    return (Path(__file__).parent / "index.html").read_text(encoding="utf-8")


def read_workflow() -> str:
    return (Path(__file__).parent / "workflow.html").read_text(encoding="utf-8")


def read_embed() -> str:
    return (Path(__file__).parent / "embed.html").read_text(encoding="utf-8")


def read_assessment() -> str:
    return (Path(__file__).parent / "assessment.html").read_text(encoding="utf-8")


def read_assessment_js() -> str:
    return (Path(__file__).parent / "assessment.js").read_text(encoding="utf-8")


def read_assessment_builder() -> str:
    return (Path(__file__).parent / "assessment-builder.html").read_text(encoding="utf-8")


def read_assessment_builder_js() -> str:
    return (Path(__file__).parent / "assessment-builder.js").read_text(encoding="utf-8")


def read_analytics() -> str:
    return (Path(__file__).parent / "analytics.html").read_text(encoding="utf-8")


def read_analytics_js() -> str:
    return (Path(__file__).parent / "analytics.js").read_text(encoding="utf-8")


def read_course_builder() -> str:
    return (Path(__file__).parent / "course-builder.html").read_text(encoding="utf-8")


def read_course_builder_js() -> str:
    return (Path(__file__).parent / "course-builder.js").read_text(encoding="utf-8")


def bytexl_stream_large(path: str):
    """Yield the items of a bulk ByteXL collection one at a time.

    Deliberately different from :func:`bytexl_get` on two counts.

    It streams rather than buffering: ``/api/questions`` is ~245 MB, and holding
    the parsed document in memory peaks around 2.8 GB, which no small dyno
    survives. Parsing incrementally keeps the working set to one question plus
    the fact table being built.

    It also goes straight to ByteXL rather than through ``BYTEXL_API_BASE``.
    Deployments point that at the Vercel proxy, which buffers whole responses
    and aborts at 45s — fine for the small reads it was built for, fatal for a
    245 MB one that takes about a minute.

    ByteXL's own edge occasionally answers these large reads with a bare 502
    (seen in production on ``/api/questions-vault``), same as the 5xx blips
    :func:`get_bytexl_id` retries around. Retry the connection itself before
    starting the stream — a status-code failure surfaces on ``raise_for_status``
    well within the connect timeout, so a retry costs a couple of seconds against
    a build that already takes about a minute, not the risk of losing a
    partially-read 245 MB stream.
    """
    url = f"{BYTEXL_BULK_BASE}{path}"
    last_error = ""
    resp = None
    for attempt in range(3):
        try:
            resp = requests.get(url, headers=auth_headers(), timeout=(30, 420), stream=True)
            resp.raise_for_status()
            break
        except requests.RequestException as exc:
            if resp is not None:
                resp.close()
            resp = None
            upstream_response = getattr(exc, "response", None)
            last_error = f"ByteXL returned HTTP {upstream_response.status_code}" if upstream_response is not None else str(exc)
            if attempt < 2:
                time.sleep(2 * (attempt + 1))
    if resp is None:
        raise HTTPException(502, f"ByteXL bulk read of {path} failed after 3 attempts: {last_error}")

    try:
        resp.raw.decode_content = True
        for item in ijson.items(resp.raw, "item"):
            yield item
    except requests.RequestException as exc:
        raise HTTPException(502, f"ByteXL bulk read failed: {exc}") from exc
    except ijson.JSONError as exc:
        raise HTTPException(502, f"ByteXL returned an invalid bulk response: {exc}") from exc
    finally:
        resp.close()


@app.get("/save-token", response_class=HTMLResponse)
async def save_token_page(t: str = ""):
    if t:
        env_path = Path(__file__).parent / ".env"
        existing = env_path.read_text() if env_path.exists() else ""
        lines = [l for l in existing.splitlines() if not l.startswith("BYTEXL_UPLOAD_TOKEN=")]
        lines.append(f"BYTEXL_UPLOAD_TOKEN={t}")
        env_path.write_text("\n".join(lines) + "\n")
        return HTMLResponse("<html><body style='font-family:sans-serif;padding:40px'><h2>✅ Token saved!</h2><p>You can close this tab and return to ByteXL.</p><script>window.name=''</script></body></html>")
    return HTMLResponse("<html><body style='font-family:sans-serif;padding:40px'><h2>⚠️ No token provided.</h2></body></html>")


@app.get("/", response_class=HTMLResponse)
async def index():
    return read_workflow()


@app.get("/workflow", response_class=HTMLResponse)
async def workflow_page():
    return read_workflow()


@app.get("/sample-course.zip")
def sample_course():
    return FileResponse(Path(__file__).parent / "packages" / "full.zip", filename="course-template.zip")


@app.get("/sample-question-bank.zip")
def sample_question_bank():
    return FileResponse(Path(__file__).parent / "studio-deploy" / "sample-question-bank.zip", filename="sample-question-bank.zip")


@app.get("/workflow/guide", response_class=HTMLResponse)
async def workflow_guide_page():
    return (Path(__file__).parent / "workflow-guide.html").read_text(encoding="utf-8")


@app.get("/content-upload", response_class=HTMLResponse)
async def content_upload_page():
    return read_index()


@app.get("/convert", response_class=HTMLResponse)
async def convert_page():
    return read_index()


@app.get("/config.js")
async def config_js(request: Request):
    origin = f"{request.url.scheme}://{request.headers.get('host', 'localhost:8000')}"
    return Response(
        f'window.IMAGE_CONVERTER_CONFIG = Object.freeze({{ apiBase: "{origin}" }});',
        media_type="application/javascript",
    )


@app.get("/reviews/manager", response_class=HTMLResponse)
@app.get("/reviews/content-lead", response_class=HTMLResponse)
@app.get("/reviews", response_class=HTMLResponse)
async def reviews_page():
    return (Path(__file__).parent / "reviews.html").read_text(encoding="utf-8")


@app.get("/reviews.js")
async def reviews_script():
    return FileResponse(Path(__file__).parent / "reviews.js", media_type="application/javascript")


@app.get("/reviews.css")
async def reviews_styles():
    return FileResponse(Path(__file__).parent / "reviews.css", media_type="text/css")


@app.get("/assessment", response_class=HTMLResponse)
async def assessment_page():
    return read_assessment()


@app.get("/assessment.js")
async def assessment_js():
    return Response(read_assessment_js(), media_type="application/javascript; charset=utf-8")


@app.get("/assessment-builder", response_class=HTMLResponse)
async def assessment_builder_page():
    return read_assessment_builder()


@app.get("/assessment-builder.js")
async def assessment_builder_js():
    return Response(read_assessment_builder_js(), media_type="application/javascript; charset=utf-8")


@app.get("/question-bank-analytics", response_class=HTMLResponse)
async def analytics_page():
    return read_analytics()


@app.get("/analytics.js")
async def analytics_js():
    return Response(read_analytics_js(), media_type="application/javascript; charset=utf-8")


@app.get("/analytics/snapshot")
async def analytics_snapshot(refresh: bool = False):
    """The question-bank fact table the dashboard pivots client-side."""
    return analytics.load_snapshot(bytexl_stream_large, force=refresh)


@app.get("/course-builder", response_class=HTMLResponse)
async def course_builder_page():
    return read_course_builder()


@app.get("/course-builder.js")
async def course_builder_js():
    return Response(read_course_builder_js(), media_type="application/javascript; charset=utf-8")


@app.get("/course-builder/blueprints")
async def course_builder_blueprints():
    return {"status": "success", "items": coursebuilder.list_blueprints()}


def build_course_plan(slug: str, refresh: bool = False) -> dict[str, Any]:
    """Resolve a blueprint against the live donor products."""
    try:
        blueprint = coursebuilder.load_blueprint(slug)
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc

    product_ids = {
        str(source.get("productId"))
        for source in blueprint.get("sources") or []
        if source.get("productId")
    }
    trees = {product_id: fetch_content(product_id) for product_id in sorted(product_ids)}

    pinned_page_ids = [
        (topic.get("source") or {}).get("pageId")
        for unit in blueprint.get("units") or []
        for chapter in unit.get("chapters") or []
        for topic in chapter.get("topics") or []
    ]
    stats = coursebuilder.collect_page_stats(
        [page_id for page_id in pinned_page_ids if page_id],
        fetch_content_page,
        refresh=refresh,
    )
    return coursebuilder.build_plan(blueprint, trees, stats)


@app.get("/course-builder/plan")
async def course_builder_plan(slug: str, refresh: bool = False):
    plan = build_course_plan(slug, refresh)
    existing = bytexl_get("/api/content/v2/list?pageSize=10000")
    wanted = coursebuilder.normalize_title(plan.get("title") or "")
    plan["existingProduct"] = next(
        (
            {"_id": item.get("_id"), "title": item.get("title"),
             "topicCount": item.get("topicCount")}
            for item in (existing.get("items") or [])
            if coursebuilder.normalize_title(item.get("title") or "") == wanted
        ),
        None,
    )
    return {"status": "success", "plan": plan}


@app.post("/course-builder/create")
async def course_builder_create(payload: dict[str, Any] = Body(...)):
    """Create the tactical product on ByteXL from a reviewed plan.

    Topics are cloned bodies, not references: ByteXL has no way to share one page
    between products, so each donor body is copied into a new page. The clone is
    read back from the donor at this moment rather than from the plan, so a page
    edited since the preview ships in its current state.
    """
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Preview the plan first, then confirm the creation")

    slug = str(payload.get("slug") or "").strip()
    plan = build_course_plan(slug)
    if not plan["canCreate"]:
        raise HTTPException(400, "Creation blocked: one or more topics could not be resolved")

    title = str(payload.get("title") or plan.get("title") or "").strip()
    if not title:
        raise HTTPException(400, "A course title is required")

    existing = bytexl_get("/api/content/v2/list?pageSize=10000")
    wanted = coursebuilder.normalize_title(title)
    clash = next(
        (item for item in (existing.get("items") or [])
         if coursebuilder.normalize_title(item.get("title") or "") == wanted),
        None,
    )
    if clash and not payload.get("allowDuplicateTitle"):
        raise HTTPException(
            409,
            f"A product titled '{clash.get('title')}' already exists ({clash.get('_id')}). "
            "Rename the course or set allowDuplicateTitle.",
        )

    # Register the empty product before writing any topic. Creating ~90 pages and
    # only then discovering the product itself would not save leaves that many
    # orphan content-pages behind, invisible in every listing and impossible to
    # reach. An empty shell costs one call and makes that failure free.
    product_id = get_bytexl_id()
    save_content({
        "_id": product_id,
        "title": title,
        "description": str(payload.get("description") or plan.get("description") or ""),
        "reportSkip": bool(payload.get("reportSkip", True)),
        "contentSections": [],
    })
    try:
        shell = fetch_content(product_id)
    except HTTPException as exc:
        raise HTTPException(
            502, f"ByteXL accepted the new product but it did not register ({product_id}); "
                 "nothing else was created."
        ) from exc

    # A topic with no donor can either ship as a visible placeholder or be left
    # out entirely for the author to add later. Leaving it out must not leave an
    # empty section behind, so chapters that lose every topic are dropped too.
    skip_author_new = bool(payload.get("skipAuthorNew"))

    sections: list[dict[str, Any]] = []
    cloned = 0
    authored = 0
    skipped: list[str] = []

    for unit in plan["units"]:
        for chapter in unit["chapters"]:
            pages = []
            for topic in chapter["topics"]:
                source = topic.get("source")
                if source:
                    donor = fetch_content_page(source["pageId"])
                    markdown = donor.get("markdown") or ""
                    if not markdown.strip():
                        raise HTTPException(
                            502,
                            f"Donor page {source['pageId']} for '{topic['title']}' read back "
                            "empty; nothing was created.",
                        )
                    cloned += 1
                elif skip_author_new:
                    skipped.append(f"{chapter['sectionTitle']} · {topic['title']}")
                    continue
                else:
                    markdown = coursebuilder.placeholder_markdown(
                        topic["title"], plan, topic.get("note") or ""
                    )
                    authored += 1
                saved = save_content_page(
                    {"title": topic["title"], "markdown": markdown, "publishStatus": "published"}
                )
                pages.append(content_page_ref(saved, topic["title"]))
            if not pages:
                continue
            sections.append({
                "_id": get_bytexl_id(),
                "title": chapter["sectionTitle"],
                "contentPages": pages,
            })

    if not sections:
        raise HTTPException(400, "Nothing to create: every topic was skipped")

    shell["contentSections"] = sections
    save_content(shell)

    # Read the product back rather than trusting the write. A section list that
    # saved short is the difference between a delivered course and a broken one.
    written = fetch_content(product_id)
    written_topics = sum(
        len(section.get("contentPages") or [])
        for section in written.get("contentSections") or []
    )
    expected_topics = sum(len(section["contentPages"]) for section in sections)
    if len(written.get("contentSections") or []) != len(sections) or written_topics != expected_topics:
        raise HTTPException(
            502,
            f"Product {product_id} saved with {len(written.get('contentSections') or [])} sections "
            f"and {written_topics} topics, expected {len(sections)} and {expected_topics}.",
        )

    return {
        "status": "success",
        "readingId": product_id,
        "title": title,
        "createdSections": len(sections),
        "clonedTopics": cloned,
        "placeholderTopics": authored,
        "skippedTopics": skipped,
        "verifiedTopics": written_topics,
    }


def bytexl_courses_get(course_id: str) -> dict[str, Any]:
    result = bytexl_get(f"/api/courses/{course_id}")
    if not isinstance(result, dict) or not result.get("_id"):
        raise HTTPException(404, f"Course {course_id} not found")
    return result


def bytexl_courses_save(course: dict[str, Any]) -> dict[str, Any]:
    result = bytexl_post("/api/courses", course)
    if not isinstance(result, dict) or not result.get("_id"):
        raise HTTPException(502, "ByteXL course save failed")
    return result


def load_blueprint_by_slug_or_title(slug: str, title: str) -> dict[str, Any]:
    """Resolve a blueprint from an explicit slug, else by matching its title."""
    if slug:
        try:
            return coursebuilder.load_blueprint(slug)
        except FileNotFoundError as exc:
            raise HTTPException(404, str(exc)) from exc
    wanted = coursebuilder.normalize_title(title)
    for path in sorted((Path(__file__).parent / "blueprints").glob("*.json")):
        candidate = json.loads(path.read_text(encoding="utf-8"))
        if coursebuilder.normalize_title(candidate.get("title") or "") == wanted:
            return candidate
    raise HTTPException(404, f"No blueprint matching '{title}'")


def build_donor_course(blueprint: dict[str, Any], make_id):
    """Resolve a blueprint into a course tree linked to the live donor products."""
    product_ids = sorted({
        str(source.get("productId"))
        for source in blueprint.get("sources") or []
        if source.get("productId")
    })
    trees = {product_id: fetch_content(product_id) for product_id in product_ids}
    return coursebuilder.build_course_from_donors(blueprint, trees, make_id)


@app.get("/course-builder/course-plan")
async def course_builder_course_plan(slug: str):
    """Preview the course tree, linked straight into the donor reading material.

    Distinct from ``/course-builder/plan``, which plans a *cloned*
    reading-material product. This one creates no content: it maps each
    syllabus topic onto the lesson that already exists in a strategic course.
    """
    blueprint = load_blueprint_by_slug_or_title(slug, "")
    structure = build_donor_course(blueprint, lambda: "preview")

    existing = bytexl_get("/api/courses")
    wanted = coursebuilder.normalize_title(blueprint.get("title") or "")
    existing_course = next(
        (
            {"_id": c.get("_id"), "title": c.get("title")}
            for c in existing
            if coursebuilder.normalize_title(c.get("title") or "") == wanted
        ),
        None,
    )

    return {
        "status": "success",
        "slug": blueprint.get("slug"),
        "title": blueprint.get("title"),
        "courseDescription": blueprint.get("courseDescription") or "",
        "syllabus": blueprint.get("syllabus") or {},
        "existingCourse": existing_course,
        "modules": structure["modules"],
        "sources": structure["sources"],
        "included": structure["included"],
        "excluded": structure["excluded"],
        "blocked": structure["blocked"],
        "totals": structure["totals"],
        "canCreate": structure["canCreate"],
    }


@app.post("/course-builder/create-course")
async def course_builder_create_course(payload: dict[str, Any] = Body(...)):
    """Create or rebuild the platform course that shows in ByteXL's Course Builder.

    Writes no lesson content: every chapter links into reading material that
    already exists in the donor products, so nothing is duplicated. A syllabus
    topic with no donor is simply absent, which is what makes the two unwritten
    NHCE topics disappear from the course until someone authors them.
    """
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Preview the course plan first, then confirm creation")

    blueprint = load_blueprint_by_slug_or_title(
        str(payload.get("slug") or "").strip(), str(payload.get("title") or "").strip()
    )
    structure = build_donor_course(blueprint, get_bytexl_id)
    if structure["blocked"]:
        raise HTTPException(
            400,
            "Creation blocked: "
            + "; ".join(f"{b['title']} ({b['detail']})" for b in structure["blocked"][:5]),
        )
    if not structure["modules"]:
        raise HTTPException(400, "Nothing to create: no chapter resolved to a donor lesson")

    title = str(payload.get("title") or blueprint.get("title") or "").strip()
    if not title:
        raise HTTPException(400, "A course title is required")

    existing = bytexl_get("/api/courses")
    wanted = coursebuilder.normalize_title(title)
    clash = next(
        (c for c in existing if coursebuilder.normalize_title(c.get("title") or "") == wanted), None
    )
    # POST /api/courses upserts on _id, so a rebuild targets the existing course
    # instead of leaving a duplicate behind. Without an explicit update the
    # clash is still refused, so a rebuild can never be accidental.
    update_id = str(payload.get("courseId") or "").strip()
    if clash and not update_id and not payload.get("allowDuplicateTitle"):
        raise HTTPException(
            409,
            f"A course titled '{clash.get('title')}' already exists ({clash.get('_id')}). "
            "Pass courseId to rebuild it in place, or set allowDuplicateTitle.",
        )
    # Rebuilding replaces the module tree, but everything an admin may have set
    # on the course since it was created -- batch and branch assignments,
    # grading, FAQs, sort order -- has to survive. Start from the stored record
    # and overwrite only what this builder owns.
    current: dict[str, Any] = {}
    if update_id:
        # Fail loudly if the id does not exist rather than silently creating one.
        current = bytexl_courses_get(update_id)

    # A course page is client-facing, so it carries the blueprint's prospectus
    # blurb rather than the terse internal note the reading material uses.
    description = str(payload.get("description") or blueprint.get("courseDescription") or "")

    defaults = {
        "courseCombo": [],
        "tracks": [],
        "faqs": [],
        "isCourseGraded": False,
        "grades": [],
        "gradeTotal": "0.00",
        "metadataStructure": {"selectedSubjects": [], "selectedTopics": [], "selectedSubtopics": []},
        "units": [],
        "disableChapters": False,
        "permission": {
            "organizations": [], "branches": [], "batches": [], "userGroups": [],
            "schedules": [], "_scheduleMinStartsAt": None, "_scheduleMaxEndsAt": None,
        },
    }
    course = {key: current.get(key, value) for key, value in defaults.items()}
    # FAQs are client-facing copy the blueprint owns, so a blueprint that
    # declares them wins over whatever the course carries. Without one, an
    # existing course keeps the FAQs someone wrote in the UI.
    faqs = payload.get("faqs") or blueprint.get("courseFaqs")
    if faqs:
        course["faqs"] = faqs
    course.update({
        "title": title,
        "description": description,
        "courseType": str(payload.get("courseType") or current.get("courseType") or "pbl"),
        "viewStyle": "v2",
        "status": str(payload.get("status") or current.get("status") or "published"),
        "programLevel": str(
            payload.get("programLevel") or current.get("programLevel") or "undergraduate"
        ),
        "department": str(payload.get("department") or current.get("department") or "computing"),
        "modules": structure["modules"],
    })
    # Anything added by hand in the ByteXL UI -- labs, quizzes, projects -- is not
    # in the blueprint and would be wiped by replacing the module tree. Re-attach
    # it before writing, and refuse the write outright if a chapter rename would
    # strand some of it.
    carry = coursebuilder.carry_over_manual_items(
        structure["modules"], current.get("modules") or []
    )
    if carry["orphaned"] and not payload.get("dropOrphanedItems"):
        listed = "; ".join(
            f"{o['title']} (was in '{o['chapter']}')" for o in carry["orphaned"][:8]
        )
        raise HTTPException(
            409,
            f"{len(carry['orphaned'])} hand-added item(s) sit in chapters this rebuild "
            f"does not produce, so they would be lost: {listed}. Re-point them first, "
            "or set dropOrphanedItems to proceed without them.",
        )

    if update_id:
        course["_id"] = update_id
    saved = bytexl_courses_save(course)
    course_id = saved.get("_id")
    if not course_id:
        raise HTTPException(502, "ByteXL did not return a course id")
    if update_id and course_id != update_id:
        raise HTTPException(
            502, f"Asked to rebuild course {update_id} but ByteXL wrote {course_id}."
        )

    # Read the course back rather than trusting the write.
    written = bytexl_courses_get(course_id)
    written_subtopics = sum(
        len(topic.get("subTopics") or [])
        for module in written.get("modules") or []
        for topic in module.get("topics") or []
    )
    expected_items = (
        structure["totals"]["lessons"]
        + structure["totals"]["extras"]
        + len(carry["carried"])
    )
    if written_subtopics != expected_items:
        raise HTTPException(
            502,
            f"Course {course_id} saved with {written_subtopics} items, expected "
            f"{expected_items}.",
        )

    return {
        "status": "success",
        "courseId": course_id,
        "title": title,
        "action": "updated" if update_id else "created",
        "modules": structure["totals"]["modules"],
        "chapters": structure["totals"]["chapters"],
        "lessons": structure["totals"]["lessons"],
        "labs": structure["totals"]["extras"],
        "carriedOver": carry["carried"],
        "faqs": len(course.get("faqs") or []),
        "totalItems": written_subtopics,
        "sources": structure["sources"],
        "excluded": structure["excluded"],
    }


@app.get("/xlsx.full.min.js")
async def xlsx_vendor():
    return FileResponse(Path(__file__).parent / "xlsx.full.min.js", media_type="application/javascript")


@app.get("/embed.html", response_class=HTMLResponse)
async def embed_page():
    return read_embed()


@app.head("/")
@app.head("/convert")
@app.head("/assessment")
@app.head("/assessment-builder")
@app.head("/course-builder")
@app.head("/embed.html")
async def page_head():
    return Response(status_code=200)


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


_UPLOADER = {}


def series_listing():
    """Every reading series, from the one saved copy that Reviews and Add to course share."""
    return cached_list(("series",), lambda: course_package.listing(bytexl_get("/api/content/v2/list?pageSize=10000")), stale=True)


def package_uploader():
    # Identity is derived from the configured credential, never from a client-supplied name.
    import base64
    try:
        payload = get_upload_token().split(".")[1]
        identity = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        user_id = identity["_id"]
    except Exception as exc:
        raise HTTPException(400, "Connect a valid ByteXL upload token first.") from exc
    if user_id in _UPLOADER:               # who a token belongs to does not change
        return dict(_UPLOADER[user_id])
    for item in series_listing():
        for author in [item.get("createdBy") or {}, *(item.get("authors") or [])]:
            if author.get("_id") == user_id and author.get("name"):
                _UPLOADER[user_id] = {"_id": user_id, "name": author["name"]}
                return dict(_UPLOADER[user_id])
    raise HTTPException(400, "Could not confirm the uploader name for this token.")


@app.get("/packages/uploaders")
def package_uploaders():
    return {"items": [package_uploader()]}


@app.get("/reading-materials")
async def reading_materials():
    result = bytexl_get("/api/content/v2/list?pageSize=10000")
    items = result.get("items") or result.get("data") or []
    return {
        "status": "success",
        "defaultReadingId": DEFAULT_READING_ID,
        "items": [
            {
                "_id": item.get("_id"),
                "title": item.get("title"),
                "authors": item.get("authors") or [item.get("createdBy") or {}],
                "createdBy": item.get("createdBy"),
                "lastUpdatedAt": item.get("lastUpdatedAt"),
                "chapterCount": item.get("chapterCount"),
                "topicCount": item.get("topicCount"),
            }
            for item in items
            if item.get("_id") and item.get("title")
        ],
    }


@app.get("/content-tree")
async def content_tree(reading_id: str = DEFAULT_READING_ID):
    content = fetch_content(reading_id)
    return {
        "status": "success",
        "reading": {
            "_id": content.get("_id"),
            "title": content.get("title"),
            "sections": [
                {
                    "_id": section.get("_id"),
                    "title": section.get("title"),
                    "topics": [
                        {
                            "_id": page.get("_id"),
                            "title": page.get("title"),
                            "publishStatus": page.get("publishStatus"),
                        }
                        for page in section.get("contentPages", []) or []
                    ],
                }
                for section in content.get("contentSections", []) or []
            ],
        },
    }


@app.post("/onecompiler/workspace")
async def create_onecompiler_workspace(payload: dict[str, Any] = Body(...)):
    language = str(payload.get("language") or "").strip().lower()
    title = str(payload.get("title") or "ByteXL code editor").strip()[:120]
    filename = normalize_zip_path(str(payload.get("filename") or "main.py")).lstrip("/")
    code = str(payload.get("code") or "")
    source_file = normalize_zip_path(str(payload.get("sourceFile") or ""))
    snippet_id = str(payload.get("snippetId") or "").strip()
    extra_files = payload.get("extraFiles") or []

    if not language:
        raise HTTPException(400, "Language is required")
    if not filename or filename.endswith("/"):
        raise HTTPException(400, "A valid filename is required")
    if not code.strip():
        raise HTTPException(400, "Code is required")

    editor_language = onecompiler_editor_language_for(language)

    # Refuse an editor that is certain to fail on its import line. The browser
    # already screens these out; this is the backstop for direct API callers.
    fixture_names = [
        str(extra.get("name") or "")
        for extra in (extra_files if isinstance(extra_files, list) else [])
        if isinstance(extra, dict)
    ]
    missing = missing_sandbox_packages(language, code, fixture_names)
    if missing:
        raise HTTPException(
            400,
            "The OneCompiler Python sandbox cannot import "
            f"{', '.join(missing)}. It has no network access and pip is blocked, so this "
            "block must stay a static code block.",
        )

    undefined = undefined_top_level_names(language, code)
    if undefined:
        raise HTTPException(
            400,
            f"This snippet uses {', '.join(undefined)} without defining it, so an editor "
            "would raise NameError. It must stay a static code block.",
        )

    unavailable = unavailable_shell_commands(language, code)
    if unavailable:
        raise HTTPException(
            400,
            "The OneCompiler shell sandbox cannot run "
            f"{', '.join(unavailable)}. It has no network access and no services running, so this "
            "block must stay a static code block.",
        )

    rejected = onecompiler_rejected_literals(
        code, *[str(extra.get("content") or "") for extra in (extra_files if isinstance(extra_files, list) else []) if isinstance(extra, dict)]
    )
    if rejected:
        raise HTTPException(
            400,
            f"OneCompiler does not keep snippets that contain {' or '.join(rejected)} literals "
            "(it answers \"URLs found in the code\" and stores nothing), so this block must stay "
            "a static code block.",
        )

    tags = ["bytexl", "reading-material"]
    if snippet_id:
        tags.append(snippet_id[:40])

    if language == "postgresql":
        files = postgresql_files(code, extra_files)
        extra_files = []
    elif language in SQL_LANGUAGES:
        setup_parts: list[str] = []
        if isinstance(extra_files, list):
            for extra in extra_files:
                if not isinstance(extra, dict):
                    continue
                content = str(extra.get("content") or "").rstrip()
                if content:
                    setup_parts.append(content)
        if setup_parts:
            query = code.rstrip()
            code = "\n\n".join([*setup_parts, "-- Query\n" + query]).strip()
        filename = "main_001.sql"
        extra_files = []
        files = [{"name": filename, "content": code}]
    else:
        # The main runnable file is always file 0 (the active tab). Non-SQL
        # fixtures declared with `with=` are added beside it so file-reading
        # examples still have their inputs available.
        files = [{"name": filename, "content": code}]
        seen_names = {filename}
        # Stand-in modules go in before the lesson's own fixtures, so `import fastapi`
        # resolves inside the workspace instead of failing.
        for shim in sandbox_shim_files(code):
            if shim["name"] not in seen_names:
                files.append(shim)
                seen_names.add(shim["name"])
        if isinstance(extra_files, list):
            for extra in extra_files:
                if not isinstance(extra, dict):
                    continue
                extra_name = normalize_zip_path(str(extra.get("name") or "")).lstrip("/")
                if not extra_name or extra_name.endswith("/") or extra_name in seen_names:
                    continue
                files.append({"name": extra_name, "content": str(extra.get("content") or "")})
                seen_names.add(extra_name)

    properties: dict[str, Any] = {
        "language": editor_language,
        "files": files,
        "stdin": "",
        "source": "bytexl-reading-material",
    }
    if source_file:
        properties["sourceFile"] = source_file
    if snippet_id:
        properties["snippetId"] = snippet_id

    save_payload: dict[str, Any] = {
        "title": title,
        "description": f"Generated from ByteXL reading material: {source_file}" if source_file else "Generated from ByteXL reading material",
        "tags": tags,
        "visibility": "public",
        "properties": properties,
    }

    saved = onecompiler_save(save_payload)
    code_id = saved.get("_id") or saved.get("codeId") or saved.get("id")
    if not code_id:
        raise HTTPException(502, "OneCompiler did not return a code id")

    # The save call can answer 200 with an id and an error in `stderr` and keep nothing. Read it
    # back so a lesson is never published with an embed that shows "Not Found".
    save_error = str(saved.get("stderr") or "").strip()
    if save_error or not onecompiler_post_exists(str(code_id)):
        raise HTTPException(
            502,
            "OneCompiler did not keep this snippet"
            + (f": {save_error}" if save_error else " (the saved id does not resolve)")
            + ". The block must stay a static code block.",
        )

    code_url = f"{ONECOMPILER_WEB_BASE}/{editor_language}/{code_id}"
    embed_url = f"{ONECOMPILER_WEB_BASE}/embed/{editor_language}/{code_id}"

    return {
        "status": "success",
        "codeId": code_id,
        "workspaceId": code_id,
        "language": editor_language,
        "templateId": editor_language,
        "url": code_url,
        "embedUrl": embed_url,
    }


@app.post("/preview-product-upload")
async def preview_product_upload(payload: dict[str, Any] = Body(...)):
    reading_id = payload.get("readingId") or DEFAULT_READING_ID
    files = payload.get("files") or []
    if not isinstance(files, list) or not files:
        raise HTTPException(400, "No markdown files were provided")

    content = fetch_content(reading_id)
    records = markdown_records(files)
    if not records:
        raise HTTPException(400, "No lesson markdown files found for upload")

    plan = build_upload_plan(content, records, bool(payload.get("createMissing", True)))
    return {"status": "success", "plan": plan}


def merge_sections(existing, plan_ordered):
    """Sections already on the series stay exactly where they are (they were updated in place); a section that is new
    goes where its number says, so editing one lesson never sends its unit to the bottom."""
    existing_ids = {s.get("_id") for s in existing}
    merged = list(existing)

    def number_of(title, fallback=None):
        m = re.match(r"\s*(\d+)(?:\.(\d+))?", str(title or ""))
        if m:
            return (int(m.group(1)), int(m.group(2) or 0))
        return (fallback, 0) if fallback is not None else None

    for section in plan_ordered:
        unit = section.get("_unitNumber")
        want = number_of(section.get("title"), unit if unit not in (None, 9999) else None)
        if section.get("_id") in existing_ids:
            if want is None:
                continue                      # an unnumbered unit stays where it is
            merged = [x for x in merged if x.get("_id") != section.get("_id")]
        at = len(merged)
        if want is not None:
            after = [i for i, other in enumerate(merged) if (number_of(other.get("title")) or (10**9, 0)) <= want]
            before = [i for i, other in enumerate(merged) if number_of(other.get("title")) is not None and number_of(other.get("title")) > want]
            at = (after[-1] + 1) if after else (before[0] if before else len(merged))
        merged.insert(at, section)
    return merged


@app.post("/upload-to-product")
async def upload_to_product(payload: dict[str, Any] = Body(...)):
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Preview first, then confirm the upload")

    reading_id = payload.get("readingId") or DEFAULT_READING_ID
    files = payload.get("files") or []
    create_missing = bool(payload.get("createMissing", True))
    replace_all = bool(payload.get("replaceAll", False))
    content = fetch_content(reading_id)
    records = markdown_records(files)
    record_by_path = {record["path"]: record for record in records}
    plan = build_upload_plan(content, records, create_missing)
    # Lessons marked keep are already published and unchanged: they stay as they are and only hold their place in the order.
    keep_paths = {normalize_zip_path(f.get("path", "")) for f in files if f.get("keep")}
    kept_topics = 0

    if not plan["canUpload"]:
        raise HTTPException(400, "Upload blocked because one or more files could not be mapped")

    sections_by_id = {section.get("_id"): section for section in content.get("contentSections", []) or []}
    created_sections: dict[str, dict[str, Any]] = {}
    saved_page_refs: dict[str, dict[str, Any]] = {}
    updated_topics = 0
    created_topics = 0
    jobs: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []

    for item in plan["items"]:
        record = record_by_path[item["path"]]

        if item["sectionAction"] == "create":
            section_key = normalize_match_text(item["unitTitle"])
            section = created_sections.get(section_key)
            if not section:
                section = {"_id": get_bytexl_id(), "title": item["unitTitle"], "contentPages": []}
                created_sections[section_key] = section
                # Insert in numeric unit order rather than always appending
                plan_unit_num = record.get("unitNumber") or 9999
                sections = content.setdefault("contentSections", [])
                insert_at = len(sections)
                for idx, sec in enumerate(sections):
                    # Find the position just after all sections with a lower unit number
                    # We tag newly-created sections with their unit number for comparison
                    sec_unit = sec.get("_unitNumber", 9999)
                    if sec_unit > plan_unit_num:
                        insert_at = idx
                        break
                section["_unitNumber"] = plan_unit_num
                sections.insert(insert_at, section)
            item["sectionId"] = section["_id"]
        else:
            section = sections_by_id.get(item["sectionId"])
            if not section:
                raise HTTPException(400, f"Mapped section was not found for {item['path']}")

        if item["path"] in keep_paths and item["pageAction"] == "update":
            kept_topics += 1
            continue
        jobs.append((item, record, section))

    def save_page(job):
        item, record, _ = job
        activity("Saving lesson · " + item["topicTitle"])
        course_package.tick("readings", item["topicTitle"], "start")
        if item["pageAction"] == "update":
            page = fetch_content_page(item["pageId"])
            page["title"] = item["topicTitle"]
            page["markdown"] = record["markdown"]
            page["publishStatus"] = page.get("publishStatus") or "published"
            saved = save_content_page(page)
        else:
            saved = save_content_page({"title": item["topicTitle"], "markdown": record["markdown"], "publishStatus": "published"})
        course_package.tick("readings", item["topicTitle"], "done")
        activity("Lesson saved · " + item["topicTitle"], advance=1)
        return saved

    # Lessons are independent pages, so they are saved several at a time; the series is wired up afterwards in order.
    for (item, record, section), page in zip(jobs, course_package.pmap(save_page, jobs)):
        page_ref = content_page_ref(page, item["topicTitle"])
        if item["pageAction"] == "update":
            if page_ref["_id"]:
                saved_page_refs[page_ref["_id"]] = page_ref
            updated_topics += 1
        else:
            if page_ref["_id"]:
                item["pageId"] = page_ref["_id"]
                saved_page_refs[page_ref["_id"]] = page_ref
            section.setdefault("contentPages", []).append(page_ref)
            created_topics += 1

    activity("Saving reading series and lesson order")
    # Build a lookup of every section we know about.
    all_sections_by_id = {s["_id"]: s for s in content.get("contentSections", [])}
    all_sections_by_id.update({s["_id"]: s for s in created_sections.values()})

    ordered_page_ids_by_section: dict[str, list[str]] = {}
    for item in plan["items"]:
        section_id = item.get("sectionId")
        page_id = item.get("pageId")
        if section_id and page_id:
            ordered_page_ids_by_section.setdefault(section_id, []).append(page_id)

    for section_id, page_ids in ordered_page_ids_by_section.items():
        section = all_sections_by_id.get(section_id)
        if section:
            reorder_section_pages(section, page_ids, saved_page_refs, replace_all)

    # Collect the plan sections in ZIP order (already sorted by unit number).
    seen_ids: set[str] = set()
    plan_ordered: list[dict[str, Any]] = []
    for item in plan["items"]:
        sid = item.get("sectionId")
        if sid and sid not in seen_ids:
            seen_ids.add(sid)
            if sid in all_sections_by_id:
                plan_ordered.append(all_sections_by_id[sid])

    if replace_all:
        # Replace mode: only keep what is in the ZIP. Ghost sections and content
        # from other semesters are removed. Order follows the ZIP exactly.
        content["contentSections"] = plan_ordered
    else:
        # Merge mode: preserve existing sections that are NOT in this upload
        # (e.g. other semester units), then append new sections in ZIP order.
        content["contentSections"] = merge_sections(content.get("contentSections", []), plan_ordered)

    for section in content.get("contentSections", []) or []:
        section.pop("_unitNumber", None)

    save_content(content)

    return {
        "status": "success",
        "readingId": reading_id,
        "readingTitle": content.get("title"),
        "updatedTopics": updated_topics,
        "createdTopics": created_topics,
        "keptTopics": kept_topics,
        "createdUnits": len(created_sections),
    }


@app.post("/assessment/validate")
async def assessment_validate(payload: dict[str, Any] = Body(...)):
    questions = payload.get("questions") or []
    if not isinstance(questions, list) or not questions:
        raise HTTPException(400, "No assessment questions were provided")

    result, warning = validate_questions_with_bytexl(questions)
    return {
        "status": "success",
        "result": validation_results_for_upsert(result),
        "validationMode": "local-fallback" if warning else "bytexl",
        "warning": warning,
    }


@app.post("/assessment/upload")
async def assessment_upload(payload: dict[str, Any] = Body(...)):
    questions = payload.get("questions") or []
    if not isinstance(questions, list) or not questions:
        raise HTTPException(400, "No assessment questions were provided")

    result = upsert_assessment_questions(questions)
    return {"status": "success", "result": result}


@app.post("/assessment/update/validate")
async def assessment_update_validate(payload: dict[str, Any] = Body(...)):
    questions = payload.get("questions") or []
    if not isinstance(questions, list) or not questions:
        raise HTTPException(400, "No assessment questions were provided")
    if not all(isinstance(question, dict) for question in questions):
        raise HTTPException(400, "Every assessment question must be an object")

    result = validate_existing_assessment_updates(questions)
    return {"status": "success", "result": result, "created": 0}


@app.post("/assessment/update")
async def assessment_update(payload: dict[str, Any] = Body(...)):
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Validate first, then confirm the update")
    questions = payload.get("questions") or []
    if not isinstance(questions, list) or not questions:
        raise HTTPException(400, "No assessment questions were provided")
    if not all(isinstance(question, dict) for question in questions):
        raise HTTPException(400, "Every assessment question must be an object")

    result = update_existing_assessment_questions(questions)
    return {"status": "success", "result": result, "created": 0}


@app.post("/assessment/upload-one")
async def assessment_upload_one(payload: dict[str, Any] = Body(...)):
    question = payload.get("question")
    if not isinstance(question, dict) or not question:
        raise HTTPException(400, "No assessment question was provided")

    result = upsert_assessment_questions([question])
    return {"status": "success", "result": result}


def parse_set_number(value: Any) -> int:
    if value is None or value == "":
        return 2
    try:
        set_number = int(value)
    except (TypeError, ValueError):
        raise HTTPException(400, "set must be 1 or 2")
    if set_number not in (1, 2):
        raise HTTPException(400, "set must be 1 or 2")
    return set_number


@app.get("/test-assessment/candidates")
async def test_assessment_candidates(set: str = "2"):
    set_number = parse_set_number(set)
    result = set_assessment_candidates(published_question_items(), published_test_items(), set_number)
    return {"status": "success", **result}


@app.post("/test-assessment/create")
async def test_assessment_create(payload: dict[str, Any] = Body(...)):
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Review the detected groups, then confirm assessment creation")

    set_number = parse_set_number(payload.get("set"))
    requested_keys = payload.get("groupKeys") or []
    if not isinstance(requested_keys, list) or not requested_keys:
        raise HTTPException(400, "Choose at least one detected group")
    requested_keys = [str(key or "").strip() for key in requested_keys]
    if len(requested_keys) > 100:
        raise HTTPException(400, "A maximum of 100 assessments can be created at once")
    if len(set(requested_keys)) != len(requested_keys):
        raise HTTPException(400, "The same group was selected more than once")

    overrides_payload = payload.get("overrides") or {}
    if not isinstance(overrides_payload, dict):
        raise HTTPException(400, "overrides must be an object keyed by group key")

    discovery = set_assessment_candidates(published_question_items(), published_test_items(), set_number)
    by_key = {candidate["groupKey"]: candidate for candidate in discovery["candidates"]}
    missing_keys = [key for key in requested_keys if key not in by_key]
    if missing_keys:
        raise HTTPException(409, "Groups changed after discovery. Refresh the list and try again.")

    selected = [by_key[key] for key in requested_keys]
    blocked = [candidate for candidate in selected if not candidate["ready"] or candidate["existingTest"]]
    if blocked:
        titles = ", ".join(candidate["title"] for candidate in blocked[:5])
        raise HTTPException(409, f"These assessments are not eligible for creation: {titles}")

    prepared: list[dict[str, Any]] = []
    for candidate in selected:
        override = overrides_payload.get(candidate["groupKey"])
        override = override if isinstance(override, dict) else {}

        title = candidate["title"]
        if "title" in override:
            title = " ".join(str(override.get("title") or "").split())
            if not title:
                raise HTTPException(400, f'Title is required for "{candidate["title"]}"')
            if len(title) > 180:
                raise HTTPException(400, f'Title must be 180 characters or fewer for "{candidate["title"]}"')

        duration = candidate["duration"]
        if "duration" in override:
            duration = override.get("duration")
            if isinstance(duration, bool) or not isinstance(duration, int) or not 0 <= duration <= 1440:
                raise HTTPException(400, f'Duration must be a whole number from 0 to 1440 minutes for "{candidate["title"]}"')

        prepared.append({**candidate, "title": title, "duration": duration})

    results: list[dict[str, Any]] = []
    for candidate in prepared:
        test_payload = build_standardized_assessment_payload(
            title=candidate["title"],
            duration=candidate["duration"],
            status="published",
            shuffle_questions=False,
            question_ids=candidate["questionIds"],
        )
        try:
            response = bytexl_post("/api/tests", test_payload)
            created = response.get("data") if isinstance(response, dict) and isinstance(response.get("data"), dict) else response
            if not isinstance(created, dict) or not created.get("_id"):
                results.append({"status": "failed", "title": candidate["title"], "message": "ByteXL did not return the created assessment"})
                continue
            test_id = str(created["_id"])
            created_title = str(created.get("title") or candidate["title"])
            slug = assessment_url_slug(created_title)
            results.append(
                {
                    "status": "created",
                    "testId": test_id,
                    "title": created_title,
                    "questionCount": candidate["questionCount"],
                    "editUrl": f"{BYTEXL_API_BASE}/tests/_edit/{test_id}/{slug}",
                    "previewUrl": f"{BYTEXL_API_BASE}/test/{test_id}/{slug}",
                }
            )
        except HTTPException as exc:
            results.append({"status": "failed", "title": candidate["title"], "message": str(exc.detail)})

    return {
        "status": "success",
        "createdCount": sum(result["status"] == "created" for result in results),
        "failedCount": sum(result["status"] == "failed" for result in results),
        "results": results,
    }


def parse_blueprint_rows(payload: dict[str, Any]) -> tuple[str, list[dict[str, Any]]]:
    subject = str(payload.get("subject") or "").strip()
    if not subject:
        raise HTTPException(400, "subject is required")
    rows = payload.get("rows")
    if not isinstance(rows, list) or not rows:
        raise HTTPException(400, "At least one blueprint row is required")
    if len(rows) > 50:
        raise HTTPException(400, "A maximum of 50 blueprint rows can be used at once")
    if not all(isinstance(row, dict) for row in rows):
        raise HTTPException(400, "Every blueprint row must be an object")
    return subject, rows


@app.post("/test-assessment/blueprint/preview")
async def test_assessment_blueprint_preview(payload: dict[str, Any] = Body(...)):
    subject, rows = parse_blueprint_rows(payload)
    set_number = parse_set_number(payload.get("set"))
    pool = subject_set_pool(subject, set_number, published_question_items())
    tests = published_test_items()
    detail_cache: dict[str, frozenset[str]] = {}
    resolved = [resolve_blueprint_row(pool, row, tests, detail_cache) for row in rows]
    return {
        "status": "success",
        "subject": subject,
        "set": set_number,
        "poolSize": len(pool),
        "rows": resolved,
        "readyCount": sum(row["ready"] for row in resolved),
    }


@app.post("/test-assessment/blueprint/create")
async def test_assessment_blueprint_create(payload: dict[str, Any] = Body(...)):
    if payload.get("confirm") is not True:
        raise HTTPException(400, "Preview the blueprint, then confirm assessment creation")
    subject, rows = parse_blueprint_rows(payload)
    set_number = parse_set_number(payload.get("set"))

    pool = subject_set_pool(subject, set_number, published_question_items())
    tests = published_test_items()
    detail_cache: dict[str, frozenset[str]] = {}
    resolved = [resolve_blueprint_row(pool, row, tests, detail_cache) for row in rows]
    blocked = [row for row in resolved if not row["ready"]]
    if blocked:
        titles = ", ".join(row["title"] for row in blocked[:5])
        raise HTTPException(409, f"These blueprint rows are not eligible for creation: {titles}")

    results: list[dict[str, Any]] = []
    for row in resolved:
        test_payload = build_standardized_assessment_payload(
            title=row["title"],
            duration=row["duration"],
            status="published",
            shuffle_questions=False,
            question_ids=row["questionIds"],
            test_intent=row["testIntent"],
            lab_mode=row["labMode"],
        )
        try:
            response = bytexl_post("/api/tests", test_payload)
            created = response.get("data") if isinstance(response, dict) and isinstance(response.get("data"), dict) else response
            if not isinstance(created, dict) or not created.get("_id"):
                results.append({"status": "failed", "title": row["title"], "message": "ByteXL did not return the created assessment"})
                continue
            test_id = str(created["_id"])
            created_title = str(created.get("title") or row["title"])
            slug = assessment_url_slug(created_title)
            results.append(
                {
                    "status": "created",
                    "testId": test_id,
                    "title": created_title,
                    "questionCount": len(row["questionIds"]),
                    "editUrl": f"{BYTEXL_API_BASE}/tests/_edit/{test_id}/{slug}",
                    "previewUrl": f"{BYTEXL_API_BASE}/test/{test_id}/{slug}",
                }
            )
        except HTTPException as exc:
            results.append({"status": "failed", "title": row["title"], "message": str(exc.detail)})

    return {
        "status": "success",
        "createdCount": sum(result["status"] == "created" for result in results),
        "failedCount": sum(result["status"] == "failed" for result in results),
        "results": results,
    }


@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...), subtype: str = Form("content")):
    ext = Path(file.filename or "").suffix.lower()
    if ext not in SUPPORTED:
        raise HTTPException(400, "Unsupported image type")

    if not get_upload_token():
        raise HTTPException(500, "BYTEXL_UPLOAD_TOKEN is not configured on the server")

    data = await file.read()
    upload_name = content_addressed_image_name(Path(file.filename).name, data)
    url = upload_to_s3(upload_name, data, slugify(subtype))
    if not url:
        raise HTTPException(502, "ByteXL image upload failed")

    return {"status": "success", "url": url}


@app.post("/convert")
async def convert(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".zip"):
        raise HTTPException(400, "Please upload a .zip file")

    raw = await file.read()

    try:
        src = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        raise HTTPException(400, "Invalid ZIP file")

    names = src.namelist()
    md_files = [n for n in names if n.lower().endswith(".md")]
    img_files = [n for n in names if not n.endswith("/") and PurePosixPath(n).suffix.lower() in SUPPORTED]

    if not md_files:
        raise HTTPException(400, "No markdown files found in the ZIP")

    if img_files and not get_upload_token():
        raise HTTPException(500, "BYTEXL_UPLOAD_TOKEN is not configured on the server")

    url_map: dict[str, str] = {}
    stats = {"uploaded": 0, "failed": 0, "missing": 0}

    def send_image(img_path):
        activity("Uploading image · " + img_path)
        course_package.tick("images", PurePosixPath(img_path).name, "start")
        img_data = src.read(img_path)
        parts = PurePosixPath(img_path).parts
        subtype = slugify(parts[-2]) if len(parts) >= 2 else "content"
        name = PurePosixPath(img_path).name
        if name.lower().endswith(".svg"):
            # ByteXL stores every SVG as application/octet-stream, which browsers
            # refuse to draw in <img>. A PNG renders everywhere, so send that.
            png = svg_to_png(img_data)
            if png:
                img_data, name = png, name[:-4] + "-svg.png"
        try:
            url = upload_to_s3(name, img_data, subtype)
        except Exception:
            course_package.tick("images", PurePosixPath(img_path).name, "fail")
            raise
        course_package.tick("images", PurePosixPath(img_path).name, "done" if url else "fail")
        return img_path, url

    # Images are independent, so they go up several at a time.
    course_package.tally("images", len(img_files))
    for img_path, url in course_package.pmap(send_image, img_files, course_package.WORKERS):
        if url:
            url_map[normalize_zip_path(img_path)] = url
            stats["uploaded"] += 1
        else:
            stats["failed"] += 1

    filename_map: dict[str, Optional[str]] = {}
    for img_path, url in url_map.items():
        filename = PurePosixPath(img_path).name
        filename_map[filename] = None if filename in filename_map else url

    out_buf = io.BytesIO()
    with zipfile.ZipFile(out_buf, "w", zipfile.ZIP_DEFLATED) as dst:
        for name in names:
            data = src.read(name)

            if name.lower().endswith(".md"):
                text = data.decode("utf-8", errors="replace")

                def replace_img(m):
                    alt, target = m.group(1), m.group(2)
                    local_path, title = split_markdown_target(target)
                    if has_url_scheme(local_path):
                        return m.group(0)

                    resolved = resolve_markdown_image_path(name, local_path)
                    filename = PurePosixPath(unquote(local_path)).name
                    s3 = url_map.get(resolved) or filename_map.get(filename)
                    if s3:
                        title_suffix = f" {title}" if title else ""
                        return f"![{alt}]({s3}{title_suffix})"

                    stats["missing"] += 1
                    return m.group(0)

                text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", replace_img, text)
                data = text.encode("utf-8")

            dst.writestr(name, data)

    src.close()
    out_buf.seek(0)

    out_name = Path(file.filename).stem + "_converted.zip"
    return StreamingResponse(
        out_buf,
        media_type="application/zip",
        headers={
            "Content-Disposition": f'attachment; filename="{out_name}"',
            "X-Stats": f"uploaded={stats['uploaded']},failed={stats['failed']},missing={stats['missing']}",
        },
    )

@app.get("/packages/template/{kind}")
def package_template(kind: str):
    from course_package import STAGES
    if kind not in (*STAGES, "full"):
        raise HTTPException(404, "Unknown template")
    return FileResponse(Path(__file__).parent / "packages" / (kind + ".zip"), filename="course-template.zip" if kind == "full" else kind + ".zip")


@app.get("/packages/workbook/{kind}")
def package_workbook(kind: str):
    import zipfile
    from course_package import STAGES
    if kind not in (*STAGES, "full"):
        raise HTTPException(404, "Unknown template")
    with zipfile.ZipFile(Path(__file__).parent / "packages" / (kind + ".zip")) as archive:
        workbook = archive.read("course.xlsx")
    return Response(workbook, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition":'attachment; filename="course.xlsx"'})


def summarize(report):
    summary = {}
    for item in report:
        row = summary.setdefault(item["stage"], {})
        row[item["action"]] = row.get(item["action"], 0) + 1
    return summary


@app.post("/packages/run")
async def package_run(file: UploadFile = File(...), readingId: str = Form(""), stages: str = Form(""), force: bool = Form(False)):
    import sys
    import course_package
    progress, report = [], []
    try:
        await course_package.run(sys.modules[__name__], await file.read(), readingId.strip(), progress, stages.split(",") if isinstance(stages, str) and stages else None, force=force is True, report=report)
    except Exception as exc:
        raise HTTPException(400, {"completed":progress,"report":report,"error":str(getattr(exc,"detail",exc))}) from exc
    return {"completed":progress,"report":report,"summary":summarize(report)}


@app.post("/packages/preview")
async def package_preview(request: Request, file: UploadFile = File(...), stages: str = Form(""), readingId: str = Form(""), force: bool = Form(False), editors: bool = Form(True)):
    """Check the ZIP and say what a publish would create, update and skip. Streams its steps so the page can show them."""
    import asyncio
    from queue import Queue
    from threading import Thread
    import course_package
    import sync_ledger
    studio.actor(request)
    raw = await file.read()
    selected = stages.split(",") if stages else None
    events = Queue()

    def check():
        def step(message, advance=0, planned=None):
            events.put(dict(kind="step", message=message))
        token = course_package.reporter.set(step)
        tick_token = course_package.tick_reporter.set(lambda event: events.put(event))
        phase = lambda name, state: events.put(dict(kind="tick", resource="check", label=name, state=state))
        try:
            step("Reading the ZIP")
            phase("zip", "start")
            try:
                manifest, files, rows, questions, tests = course_package.parse(raw, selected)
            except Exception as exc:
                events.put(dict(kind="error", status=400, reason=f"Check the ZIP against the template. {exc}"))
                return
            result = {"title": manifest.get("title", ""), "stages": manifest["stages"], "lessons": len(files),
                      "taxonomyPaths": len(rows), "questions": len(questions), "tests": len(tests),
                      "chapters": len(manifest.get("sections", [])), "pending": len(manifest.get("pendingLessons", [])),
                      "lastSync": sync_ledger.last_sync(sync_ledger.load(manifest.get("title", "")))}
            phase("zip", "done")
            events.put(dict(kind="found", **result))
            try:
                step("Checking who owns this course on ByteXL")
                phase("owner", "start")
                try:
                    owner = package_uploader()
                except Exception:
                    owner = None
                phase("owner", "done")
                report = []
                asyncio.run(course_package.run(sys.modules[__name__], raw, readingId.strip(), [], selected, owner, dry=True, force=force, report=report, editors=editors))
                phase("compare", "done")
                result.update(planned=True, items=report, summary=summarize(report))
            except Exception as exc:
                result.update(planned=False, items=[], summary={}, planNote="Could not compare with ByteXL yet: " + str(getattr(exc, "detail", exc)))
            events.put(dict(kind="result", **result))
        except Exception as exc:
            events.put(dict(kind="error", status=500, reason=str(getattr(exc, "detail", exc))))
        finally:
            course_package.reporter.reset(token)
            course_package.tick_reporter.reset(tick_token)
            course_package.release_memory()
            events.put(None)

    Thread(target=check, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no", "Content-Encoding": "identity"})


@app.post("/packages/publish")
async def publish_with_progress(request: Request, file: UploadFile = File(...), readingId: str = Form(""), stages: str = Form(""), uploaderId: str = Form(""), force: bool = Form(False), editors: bool = Form(True)):
    import asyncio
    from queue import Queue
    from threading import Thread
    import course_package

    signed_in = studio.actor(request)
    raw = await file.read()
    owner = package_uploader()
    events = Queue()

    def publish():
        completed, report = [], []
        done = total = 0
        current = "Checking the ZIP"

        counter = threading.Lock()

        def progress_report(message, advance=0, planned=None):
            nonlocal current, done, total
            with counter:
                current = message
                done += advance
                if planned is not None:
                    total = planned
                events.put(dict(kind="activity", message=message, done=done, total=total))

        token = course_package.reporter.set(progress_report)
        item_token = course_package.item_reporter.set(lambda item: events.put(dict(kind="item", **item)))
        tick_token = course_package.tick_reporter.set(lambda event: events.put(event))
        try:
            progress_report(current)
            selected = stages.split(",") if stages else None
            asyncio.run(course_package.run(sys.modules[__name__], raw, readingId.strip(), completed, selected, owner, force=force, report=report, actor=signed_in, editors=editors))
            events.put(dict(kind="success", completed=completed, report=report, summary=summarize(report)))
        except Exception as exc:
            events.put(dict(kind="error", message=current, reason=str(getattr(exc, "detail", exc)), completed=completed, report=report))
        finally:
            course_package.reporter.reset(token)
            course_package.item_reporter.reset(item_token)
            course_package.tick_reporter.reset(tick_token)
            events.put(None)

    Thread(target=publish, daemon=True).start()

    def stream():
        while (event := events.get()) is not None:
            yield json.dumps(event) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson",
                             headers={"Cache-Control":"no-store", "X-Accel-Buffering":"no", "Content-Encoding":"identity"})
