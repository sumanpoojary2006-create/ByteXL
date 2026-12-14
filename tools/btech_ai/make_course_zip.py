"""Turn a course folder into the one Template ZIP (course.xlsx + reading folder).

    python3 tools/btech_ai/make_course_zip.py "content/St Mary GNT BTech/Artificial Intelligence" [out.zip]

Expected layout:  <course>/<N - Unit>/<NN - Chapter>/<NN - Lesson>.md  with images in <chapter>/images/.
Lesson titles come from the README links when present, otherwise from the file name.
The source files are never touched. Images are shrunk to 1280 px JPEG so the ZIP stays under the
100 MB upload limit; the Markdown links are changed to match.
"""
import io
import re
import sys
import urllib.parse
import zipfile
from pathlib import Path

from openpyxl import load_workbook
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "tools/image-converter/packages/full.zip"
IMG = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)(\))")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+\.md)\)")


PROMPT = re.compile(r"<!--\s*Image prompt:.*?-->\s*", re.S | re.I)


def tidy(path):
    """Single spaces in every folder and file name, so the ZIP reads cleanly."""
    return "/".join(re.sub(r"\s+", " ", part).strip() for part in path.split("/"))


def label(name):
    return re.sub(r"^\d+\s*-\s*", "", name).strip()


def jpeg(raw):
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    im.thumbnail((1280, 1280))
    out = io.BytesIO()
    im.save(out, "JPEG", quality=85, optimize=True)
    return out.getvalue()


def main(course_dir, target=None):
    folder = Path(course_dir)
    if not folder.is_absolute():
        folder = ROOT / folder
    course = folder.name
    readme = folder / "README.md"
    titles = {}
    if readme.exists():
        for text, href in LINK.findall(readme.read_text()):
            titles[urllib.parse.unquote(href)] = text.strip()

    book = load_workbook(io.BytesIO(zipfile.ZipFile(TEMPLATE).read("course.xlsx")))
    for ws in book.worksheets:
        if ws.title != "Help":
            ws.delete_rows(2, ws.max_row)
    for row in (("courseTitle", course), ("testPrefix", course), ("buildCourse", "FALSE")):
        book["Setup"].append(row)

    outline, files, lessons = book["Course outline"], {}, 0
    for unit_dir in sorted(p for p in folder.iterdir() if p.is_dir()):
        unit = f"Unit {unit_dir.name}" if re.match(r"^\d+\s*-", unit_dir.name) else unit_dir.name
        for chapter_dir in sorted(p for p in unit_dir.iterdir() if p.is_dir()):
            for md in sorted(chapter_dir.glob("*.md")):
                key = md.relative_to(folder).as_posix()
                text = PROMPT.sub("", md.read_text())    # the generation prompts are not lesson content

                def swap(m):
                    ref = m.group(2)
                    if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
                        return m.group(0)
                    src = chapter_dir / urllib.parse.unquote(ref)
                    if not src.exists():
                        raise SystemExit(f"{key}: image {ref} is missing")
                    if src.suffix.lower() == ".svg":      # small; the platform converts SVG itself
                        files["reading/" + tidy(src.relative_to(folder).as_posix())] = src.read_bytes()
                        return m.group(0)
                    files["reading/" + tidy(src.relative_to(folder).with_suffix(".jpg").as_posix())] = src
                    return m.group(1) + re.sub(r"\.\w+$", ".jpg", ref) + m.group(3)

                files["reading/" + tidy(key)] = IMG.sub(swap, text)
                outline.append([unit, label(chapter_dir.name), unit, titles.get(key) or label(md.stem), "reading/" + tidy(key), None])
                lessons += 1

    out_path = Path(target) if target else ROOT / "output" / f"{course.replace(' ', '-')}-Template.zip"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    book.save(buf)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("course.xlsx", buf.getvalue())
        for name, data in files.items():
            z.writestr(name, jpeg(data.read_bytes()) if isinstance(data, Path) else data)
    print(out_path, lessons, "lessons,", sum(isinstance(v, Path) for v in files.values()), "images,", out_path.stat().st_size // 1_000_000, "MB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
