"""Convert the "LLM Application Engineering (v2)" project ZIP into the one Template ZIP.

    python3 tools/llm_course/make_template.py "<project>.zip" [out.zip]

Reads straight from the project ZIP (nothing is extracted or run):
  content/syllabus.json            units and lesson titles
  content/unit-NN/*.md + assets/   the readings and their figures
  mcqs/unit-NN/set-1.md, set-2.md  the questions (Set 1 = course quiz, Set 2 = assessment)
  mcqs/unit-NN/assets/             the few figures used inside questions
Writes course.xlsx (Setup, Taxonomy, MCQs, Tests, Course outline) and reading/<Course>/<Unit>/<lesson>.md.
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "tools/image-converter/packages/full.zip"
COURSE = "LLM Application Engineering"
SUBJECT = "llm-application-engineering"
IMG = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)(\))")
BAD = re.compile(r'[\\/:*?"<>|]')


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def safe(name):
    return re.sub(r"\s+", " ", BAD.sub(" -" if ":" in name else " ", name)).strip().replace(" - -", " -")


def parse_set(text):
    """[(title, difficulty, topic, stem, [4 options], answer 1-4, explanation)]"""
    out = []
    for block in re.split(r"(?m)^### ", text)[1:]:
        title, _, body = block.partition("\n")
        m = re.search(r"(?m)^Difficulty:\s*(\w+)\s*$", body)
        t = re.search(r"(?m)^Topic:\s*(.+?)\s*$", body)
        ans = re.search(r"(?m)^Answer:\s*([A-D])\s*$", body)
        exp = re.search(r"(?ms)^Explanation:\s*(.*?)\s*\Z", body)
        if not (m and t and ans and exp):
            raise SystemExit(f"Question {title!r} is missing Difficulty, Topic, Answer or Explanation")
        head = body[t.end():ans.start()]
        # options are the last A. B. C. D. lines before "Answer:"
        pos = [mm.start() for mm in re.finditer(r"(?m)^[A-D]\. ", head)]
        tail = pos[-4:]
        if len(tail) < 4 or [head[p] for p in tail] != list("ABCD"):
            raise SystemExit(f"Question {title!r}: could not find options A to D")
        stem = head[:tail[0]].strip()
        opts = [head[tail[i]:(tail[i + 1] if i < 3 else len(head))].strip()[3:].strip() for i in range(4)]
        out.append((title.strip(), m.group(1).lower(), t.group(1), stem, opts, "ABCD".index(ans.group(1)) + 1, exp.group(1).strip()))
    return out


def main(src, target=None):
    z = zipfile.ZipFile(src)
    names = [n for n in z.namelist() if not n.endswith("/")]
    prefix = next(n.split("content/syllabus.json")[0] for n in names if n.endswith("content/syllabus.json"))
    get = lambda p: z.read(prefix + p)
    syllabus = json.loads(get("content/syllabus.json"))

    book = load_workbook(io.BytesIO(zipfile.ZipFile(TEMPLATE).read("course.xlsx")))
    for ws in book.worksheets:
        if ws.title != "Help":
            ws.delete_rows(2, ws.max_row)
    for row in (("courseTitle", COURSE), ("testPrefix", COURSE), ("buildCourse", "FALSE")):
        book["Setup"].append(row)
    mcq_head = [c.value for c in book["MCQs"][1]]
    files, problems = {}, []
    qcount = 0
    seen = set()

    for number, (unit_title, lessons) in enumerate(syllabus, 1):
        unit = f"Unit {number:02d} - {unit_title}"
        topic_slug = slug(unit_title)      # the platform already has these 12 topics under the subject
        folder = f"content/unit-{number:02d}/"
        md_files = sorted(n[len(prefix):] for n in names if n.startswith(prefix + folder) and n.endswith(".md"))
        if len(md_files) != len(lessons):
            raise SystemExit(f"Unit {number}: {len(md_files)} files but {len(lessons)} lessons in syllabus.json")
        for (_, title), md in zip(lessons, md_files):
            path = f"reading/{COURSE}/{safe(unit)}/{safe(title)}.md"

            def swap(m):
                ref = m.group(2)
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
                    return m.group(0)
                asset = str(PurePosixPath(folder) / ref)
                if prefix + asset not in z.namelist():
                    problems.append(f"{md}: missing {ref}")
                    return ""
                files[f"reading/{COURSE}/{safe(unit)}/{ref}"] = get(asset)
                return m.group(0)

            files[path] = IMG.sub(swap, get(md).decode()).encode()
            book["Course outline"].append([unit, unit, unit, title, path, None])

        tests = {}
        for set_no, dest, minutes in ((1, "Course", 15), ("2", "Assessment", 45)):
            set_no = int(set_no)
            qs = parse_set(get(f"mcqs/unit-{number:02d}/set-{set_no}.md").decode())
            test = f"{COURSE} - {'Quiz' if set_no == 1 else 'Assessment'} - {unit}"
            for title, diff, topic, stem, opts, answer, expl in qs:
                def fix(text):
                    def sw(m):
                        ref = m.group(2)
                        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", ref):
                            return m.group(0)
                        asset = f"mcqs/unit-{number:02d}/{ref}"
                        if prefix + asset not in z.namelist():
                            problems.append(f"{title}: missing {ref}")
                            return ""
                        new = f"questions/{ref}"
                        files[new] = get(asset)
                        return m.group(1) + new + m.group(3)
                    return IMG.sub(sw, text)
                row = {"title": title, "description": fix(stem), "explanation": fix(expl), "difficulty": diff, "status": "published",
                       "tags": f"set {set_no}", "subjects": SUBJECT, "topics": topic_slug, "subTopics": slug(topic),
                       "option1": fix(opts[0]), "option2": fix(opts[1]), "option3": fix(opts[2]), "option4": fix(opts[3]), "answer": answer}
                if (topic_slug, slug(topic)) not in seen:
                    seen.add((topic_slug, slug(topic)))
                    book["Taxonomy"].append([SUBJECT, topic_slug, slug(topic)])
                book["MCQs"].append([row.get(h) for h in mcq_head])
                book["Tests"].append([test, unit, dest, minutes, title])
                qcount += 1
            if set_no == 1:
                book["Course outline"].append([unit, unit, unit, None, None, test])

    if problems:
        print("\n".join(problems[:20]))
        raise SystemExit(f"{len(problems)} problem(s); nothing written")
    out_path = Path(target) if target else ROOT / "output" / "LLM-Application-Engineering-Template.zip"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    book.save(buf)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as t:
        t.writestr("course.xlsx", buf.getvalue())
        for name, data in files.items():
            t.writestr(name, data)
    print(out_path, len(syllabus), "units,", sum(len(u[1]) for u in syllabus), "lessons,", qcount, "questions,", out_path.stat().st_size // 1000, "KB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
