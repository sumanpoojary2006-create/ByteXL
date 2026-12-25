"""Turn a course folder into the one Template ZIP (course.xlsx + reading folder).

    python3 tools/btech_ai/make_course_zip.py "content/St Mary GNT BTech/Artificial Intelligence" [out.zip]

Expected layout:  <course>/<N - Unit>/<NN - Chapter>/<NN - Lesson>.md  with images in <chapter>/images/.
The ZIP is laid out as reading/<Course>/<NN - Chapter>/<NN - Lesson>.md; the units stay in the Course outline sheet.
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


def main(course_dir, target=None, allow_missing=False):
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

    outline, files, lessons, missing = book["Course outline"], {}, 0, []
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
                        missing.append(f"{key}: {ref}")
                        return ""      # only used with --allow-missing; otherwise the run stops below
                    if src.suffix.lower() == ".svg":      # small; the platform converts SVG itself
                        files["reading/" + tidy(course + "/" + src.relative_to(unit_dir).as_posix())] = src.read_bytes()
                        return m.group(0)
                    files["reading/" + tidy(course + "/" + src.relative_to(unit_dir).with_suffix(".jpg").as_posix())] = src
                    return m.group(1) + re.sub(r"\.\w+$", ".jpg", ref) + m.group(3)

                path = "reading/" + tidy(f"{course}/{chapter_dir.name}/{md.name}")   # course > chapter > lesson, no unit folder
                files[path] = IMG.sub(swap, text)
                outline.append([unit, label(chapter_dir.name), unit, titles.get(key) or label(md.stem), path, None])
                lessons += 1

    if missing and not allow_missing:
        print(f"{len(missing)} image(s) are referenced but not in the folder yet. Nothing was written.\n")
        print("\n".join(missing[:15]) + ("\n..." if len(missing) > 15 else ""))
        print("\nAdd the images, or run again with --allow-missing to build the ZIP without those pictures.")
        raise SystemExit(1)
    out_path = Path(target) if target else ROOT / "output" / f"{course.replace(' ', '-')}-Template.zip"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    book.save(buf)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("course.xlsx", buf.getvalue())
        for name, data in files.items():
            z.writestr(name, jpeg(data.read_bytes()) if isinstance(data, Path) else data)
    if missing:
        report = out_path.with_name(out_path.stem + "-missing-images.txt")
        report.write_text("\n".join(missing) + "\n")
        print(f"{len(missing)} missing image(s) left out; the list is in {report}")
    print(out_path, lessons, "lessons,", sum(isinstance(v, Path) for v in files.values()), "images,", out_path.stat().st_size // 1_000_000, "MB")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0], args[1] if len(args) > 1 else None, "--allow-missing" in sys.argv)
