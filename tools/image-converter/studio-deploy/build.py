"""Assemble the static Content Studio site into studio-deploy/site/ for its own Vercel project.

Usage: python studio-deploy/build.py https://your-studio-api.onrender.com
Only the studio pages are copied; nothing from the main image-converter site is included.
"""
import json
import pathlib
import shutil
import sys

here = pathlib.Path(__file__).resolve().parent
root = here.parent
out = here / "site"
api = (sys.argv[1] if len(sys.argv) > 1 else "").rstrip("/")
if not api.startswith("https://"):
    sys.exit("Pass the HTTPS address of the studio backend, e.g. https://bytexl-content-studio-api.onrender.com")

shutil.rmtree(out, ignore_errors=True)
out.mkdir()
shutil.copy(root / "workflow.html", out / "index.html")
shutil.copy(root / "workflow-guide.html", out / "guide.html")
shutil.copy(here / "sample-question-bank.zip", out / "sample-question-bank.zip")
shutil.copy(root / "packages" / "full.zip", out / "sample-course.zip")
(out / "config.js").write_text(
    "// Content Studio frontend. All sync calls go to the studio backend below.\n"
    "window.IMAGE_CONVERTER_CONFIG = Object.freeze(" + json.dumps({"apiBase": api}) + ");\n"
)
(out / "vercel.json").write_text(json.dumps({
    "$schema": "https://openapi.vercel.sh/vercel.json",
    "trailingSlash": False,
    "rewrites": [
        {"source": "/workflow", "destination": "/index.html"},
        {"source": "/workflow/guide", "destination": "/guide.html"},
    ],
    "headers": [{"source": "/config.js", "headers": [{"key": "Cache-Control", "value": "public, max-age=0, must-revalidate"}]}],
}, indent=2) + "\n")
print("Built", out, "->", api)
