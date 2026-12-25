"""Builds studio-deploy/sample-question-bank.zip: the layout content leads' LLMs must reproduce."""
import io, zipfile, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font

here = pathlib.Path(__file__).resolve().parent
TAX = ("subject-from-platform", "topic-from-platform", "subtopic-from-platform")
common = ["title", "description", "explanation", "score", "status", "difficulty", "bloomTaxonomy", "tags", "subjects", "topics", "subTopics", "companies"]
mcq_cols = common + ["option1", "option2", "option3", "option4", "answer"]
code_cols = common + ["codingType", "language", "supportAllLanguages", "enablePartialScore", "ignoreCase"] + \
    [f"testcase{n}_{k}" for n in range(1, 8) for k in ("input", "output")] + ["preloadCode_python", "solution_python", "hints"]


def mcq(title, desc, expl, diff, opts, ans):
    return [title, desc, expl, 1, "published", diff, "apply", "sample", *TAX, "", *opts, ans]


def code(title, desc, expl, diff, cases, solution):
    row = {"title": title, "description": desc, "explanation": expl, "score": 5, "status": "published", "difficulty": diff,
           "bloomTaxonomy": "apply", "tags": "sample", "subjects": TAX[0], "topics": TAX[1], "subTopics": TAX[2],
           "codingType": "programming", "language": "python", "supportAllLanguages": False, "enablePartialScore": True,
           "ignoreCase": True, "preloadCode_python": "", "solution_python": solution, "hints": ""}
    for n, (i, o) in enumerate(cases, 1):
        row[f"testcase{n}_input"], row[f"testcase{n}_output"] = i, o
    return [row.get(c) for c in code_cols]


wb = Workbook()
m = wb.active; m.title = "MCQs"; m.append(mcq_cols)
m.append(mcq("Which scheduling algorithm runs the shortest job first?", "Read the Gantt chart and pick the algorithm.\n\n![Gantt chart](images/gantt.png)", "SJF always picks the shortest burst next.", "easy", ["FCFS", "SJF", "Round Robin", "Priority"], 2))
m.append(mcq("What does `len([1, 2, 3])` return in Python?", "Choose the correct value.", "len counts the items in the list.", "easy", ["2", "3", "4", "Error"], 2))
c = wb.create_sheet("Coding"); c.append(code_cols)
c.append(code("Sum of Two Numbers", "Read two integers and print their sum.\n\n**Input Format:** two integers on one line.\n\n**Output Format:** one integer.", "Add the two numbers.", "easy", [("1 2", "3"), ("5 5", "10"), ("-4 9", "5")], "a, b = map(int, input().split())\nprint(a + b)"))
c.append(code("Reverse a String", "Read a word and print it reversed.\n\n![Example](images/reverse.png)", "Slice with step -1.", "easy", [("abc", "cba"), ("racecar", "racecar")], "print(input()[::-1])"))
for ws in (m, c):
    for cell in ws[1]: cell.font = Font(bold=True)
    ws.freeze_panes = "A2"
x = io.BytesIO(); wb.save(x)

from PIL import Image, ImageDraw
def pic(text):
    im = Image.new("RGB", (640, 240), "#eaf6ff"); d = ImageDraw.Draw(im); d.rectangle((8, 8, 631, 231), outline="#169bd6", width=3); d.text((30, 105), text, fill="#176fae")
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

with zipfile.ZipFile(here / "sample-question-bank.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("question-bank/questions.xlsx", x.getvalue())
    z.writestr("question-bank/images/gantt.png", pic("Sample Gantt chart"))
    z.writestr("question-bank/images/reverse.png", pic("Sample example picture"))
print("ok")
