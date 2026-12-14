"""Read the user-editable Excel course template into the existing upload model."""
import io
import json
import re
import zipfile
from collections import OrderedDict
from openpyxl import load_workbook

STAGES = ("reading", "questions", "tests", "course")


def text(value):
    return "" if value is None else str(value).strip()


def values(value):
    return [part.strip() for part in re.split(r"[,\n]", text(value)) if part.strip()]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def boolean(value, default=False):
    if value is None or value == "":
        return default
    check(text(value).lower() in ("true", "false", "yes", "no", "1", "0"), "Use TRUE or FALSE")
    return text(value).lower() in ("true", "yes", "1")


def question(row, kind):
    required = ("title", "description", "subjects", "topics", "subTopics")
    for key in required:
        check(text(row.get(key)), f"{key} is required")
    q = {key: text(row.get(key)) for key in ("title", "description", "explanation")}
    for key in ("subjects", "topics", "subTopics", "tags", "companies"):
        q[key] = values(row.get(key))
    q.update(type=kind, score=float(row.get("score") or 5),
             status=text(row.get("status") or "published").lower(),
             difficulty=text(row.get("difficulty") or "easy").lower(),
             bloomTaxonomy=text(row.get("bloomTaxonomy") or "apply").lower())
    if kind == "multipleChoice":
        options = [text(row.get("option"+str(i))) for i in range(1,5)]
        check(all(options), "All four options are required")
        answer = text(row.get("answer"))
        number = int(answer) if answer in ("1","2","3","4") else options.index(answer)+1 if answer in options else 0
        check(number, "answer must be 1, 2, 3, 4 or the exact option text")
        q.update(subType="single", multipleChoiceOptions=dict(selectionType="single", options=options, answer=[number]))
    else:
        language = text(row.get("language") or "python").lower()
        language = {"c++":"cpp","js":"javascript","py":"python"}.get(language,language)
        # The existing template allows multiple solution/preload columns.
        coding_type = text(row.get("codingType") or "programming").lower()
        languages = {"programming":["c","cpp","java","python","javascript","sh"],"web":["html"],"db":["sql","plsql","mongodb","sqlite","postgresql"]}
        check(coding_type in languages, "codingType must be programming, web or db")
        supported = [language]
        if boolean(row.get("supportAllLanguages")):
            supported = languages[coding_type]
        cases = []
        numbers = sorted({int(m[1]) for key in row for m in [re.match(r"testcase(\d+)_",key)] if m})
        for n in numbers:
            output = row.get(f"testcase{n}_output")
            inp = row.get(f"testcase{n}_input")
            if output is None and inp is None:
                continue
            check(output is not None, f"testcase{n}_output is required")
            cases.append(dict(id=f"case-{n}", input="" if inp is None else str(inp),
                              output=str(output), difficulty=q["difficulty"],
                              visibility="public" if len(cases)<2 else "private"))
        check(cases, "At least one test case is required")
        for n, case in zip([n for n in numbers if row.get(f"testcase{n}_output") is not None], cases):
            for field in ("explanation", "timeLimit", "memoryLimit"):
                value = row.get(f"testcase{n}_{field}")
                if value is not None:
                    case[field] = str(value) if field == "explanation" else float(value)
        setup = {}
        for key,value in row.items():
            if re.fullmatch(r"setupFile\d+_filename",key) and text(value):
                setup[text(value)] = str(row.get(key.replace("_filename","_content")) or "")
        q.update(subType=coding_type,
                 partialScore=boolean(row.get("enablePartialScore"),True),
                 codeOptions=dict(supportedLanguages=supported, testCases=cases,
                                  preloads={lang:str(row.get("preloadCode_"+lang) or "") for lang in supported},
                                  codeSolutions={lang:str(row.get("solution_"+lang) or "") for lang in supported},
                                  hints=values(row.get("hints")), setupFiles=setup,
                                  ignoreCase=boolean(row.get("ignoreCase"),True), privileged=False))
    return q


def unpack(raw, selected=None):
    """Accept Excel-only ZIPs and keep older JSON packages readable."""
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        if "course.xlsx" not in archive.namelist():
            return raw
        check("course.json" not in archive.namelist(), "Keep only course.xlsx in the ZIP, remove course.json")
        check(sum(i.file_size for i in archive.infolist()) <= 100_000_000, "Expanded ZIP exceeds 100 MB")
        workbook_raw = archive.read("course.xlsx")
        with zipfile.ZipFile(io.BytesIO(workbook_raw)) as inner:
            check(sum(i.file_size for i in inner.infolist()) <= 100_000_000, "Workbook is too large")
        try:
            book = load_workbook(io.BytesIO(workbook_raw), read_only=True, data_only=False)
        except Exception as exc:
            raise ValueError("course.xlsx cannot be opened. Use the reference Excel workbook and save it as .xlsx.") from exc
        def rows(name):
            if name not in book.sheetnames:
                return []
            iterator = book[name].iter_rows(values_only=True)
            headers = [text(v) for v in next(iterator,())]
            check(len([h for h in headers if h]) == len(set(h for h in headers if h)), f"{name} has duplicate column names")
            required = {"Setup":["setting","value"],"Taxonomy":["subject","topic","subtopic"],"MCQs":["title","description","answer"],"Coding":["title","description"],"Tests":["testTitle","destination","questionTitle"],"Course outline":["unit","chapter","readingSection"]}.get(name,[])
            missing = [key for key in required if key not in headers]
            check(not missing, f"course.xlsx — {name} sheet: missing columns {', '.join(missing)}. Copy the headers from the reference workbook.")
            result = []
            for number, cells in enumerate(iterator,2):
                if not any(v is not None for v in cells):
                    continue
                row = {key:value for key,value in zip(headers,cells) if key}
                check(not any(isinstance(v,str) and v.startswith("=") for v in row.values()), f"{name} row {number}: enter values, not formulas")
                result.append((number,row))
            return result
        settings = {text(r.get("setting")):r.get("value") for _,r in rows("Setup")}
        legacy = values(settings.get("stages"))
        check(all(s in STAGES for s in legacy), "Setup: stages must use reading, questions, tests, course")
        check(text(settings.get("courseTitle")), "Setup: courseTitle is required")
        present = {"reading": bool(rows("Course outline") and any(text(r.get("lessonTitle")) for _,r in rows("Course outline"))),
                   "questions": bool(rows("MCQs") or rows("Coding")),
                   "tests": bool(rows("Tests")),
                   "course": boolean(settings.get("buildCourse"), "course" in legacy)}
        # An older workbook lists its stages explicitly. Otherwise the stages are whatever the sheets contain.
        stages = [s for s in STAGES if s in legacy] if legacy else [s for s in STAGES if present[s]]
        check(stages, "Nothing to upload yet. Add readings, questions or tests, or set buildCourse to TRUE once everything is ready.")
        chosen = set(selected or stages)
        manifest = dict(title=text(settings.get("courseTitle")),testPrefix=text(settings.get("testPrefix")),stages=stages,sections=[])
        sections = OrderedDict()
        for number,row in rows("Course outline"):
            key = tuple(text(row.get(k)) for k in ("unit","chapter","readingSection"))
            check(all(key), f"Course outline row {number}: unit, chapter and readingSection are required")
            section = sections.setdefault(key, dict(zip(("unit","chapter","readingSection"),key),lessons=[],set1Tests=[]))
            if text(row.get("lessonTitle")):
                section["lessons"].append(dict(title=text(row["lessonTitle"]),path=text(row.get("markdownPath"))))
            if text(row.get("courseTest")):
                section["set1Tests"].append(text(row["courseTest"]))
        manifest["sections"] = list(sections.values())
        taxonomy = [r for _,r in rows("Taxonomy")]
        questions = []
        if "questions" in chosen:
            for sheet,kind in (("MCQs","multipleChoice"),("Coding","coding")):
                for number,row in rows(sheet):
                    try:
                        questions.append(question(row,kind))
                    except (ValueError,TypeError) as exc:
                        raise ValueError(f"{sheet} row {number}: {exc}") from exc
        tests = OrderedDict()
        if "tests" in chosen:
            for number,row in rows("Tests"):
                title = text(row.get("testTitle"))
                dest = text(row.get("destination")).lower()
                check(title and dest in ("course","assessment"), f"Tests row {number}: enter testTitle and Course or Assessment")
                entry = dict(title=title,set=1 if dest=="course" else 2,topic=text(row.get("topic")),
                             minutes=int(row.get("minutes") or 30), questions=[])
                test = tests.setdefault(title,entry)
                check(all(test[k]==entry[k] for k in ("set","topic","minutes")),f"Tests row {number}: conflicting settings for {title}")
                name = text(row.get("questionTitle"))
                check(name and name not in test["questions"],f"Tests row {number}: missing or repeated questionTitle")
                test["questions"].append(name)
        payload = {"course.json":manifest,"taxonomy.json":taxonomy,"questions.json":questions,"tests.json":list(tests.values())}
        out = io.BytesIO()
        with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as target:
            for name in archive.namelist():
                if name != "course.xlsx":
                    target.writestr(name,archive.read(name))
            for name,data in payload.items():
                target.writestr(name,json.dumps(data))
        book.close()
        return out.getvalue()
