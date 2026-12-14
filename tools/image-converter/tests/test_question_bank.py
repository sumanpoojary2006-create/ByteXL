import io
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import question_bank as qb
from openpyxl import Workbook

CODING = """# Operating Systems - Demo
- pattern: FCFS, SJF and SRTF scheduling
- difficulty: Easy

## Description

Add two numbers.

## Input Format

Two integers.

## Output Format

Their sum.

## Test Cases

### Test Case 1 (sample)

**Input**
```
1 2
```

**Output**
```
3
```

**Explanation**

One plus two.

### Test Case 2

**Input**
```
5 5
```

**Output**
```
10
```

## Solution

Read and add.

### Python

```python
a, b = map(int, input().split())
print(a + b)
```

### C

```c
#include <stdio.h>
int main(void){int a,b;scanf("%d %d",&a,&b);printf("%d\\n",a+b);return 0;}
```
"""


def zipped(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    return out.getvalue()


def test_coding_zip_becomes_payloads_with_folder_subtopics():
    raw = zipped({"01_Scheduling_Basics/Operating Systems - Demo.md": CODING, "__MACOSX/x.md": "junk"})
    questions, report = qb.parse_coding_zip(raw, "Tactical", "Operating Systems")
    assert [r["problems"] for r in report] == [[]]
    q = questions[0]
    assert q["subjects"] == ["tactical"] and q["topics"] == ["operating-systems"] and q["subTopics"] == ["scheduling-basics"]
    assert q["tags"] == ["FCFS, SJF and SRTF scheduling"] and q["difficulty"] == "easy"
    options = q["codeOptions"]
    assert options["supportedLanguages"] == ["python", "c"] and len(options["testCases"]) == 2
    assert options["testCases"][0]["input"] == "1 2" and options["testCases"][1]["visibility"] == "private"
    assert "## Input Format" in q["description"] and "Add two numbers." in q["description"]
    assert "_file" not in qb.public(q)


def test_bad_coding_file_is_reported_not_raised():
    raw = zipped({"a/bad.md": "# Bad\n\n## Description\n\nx\n"})
    questions, report = qb.parse_coding_zip(raw, "tactical", "os")
    assert questions == [] and report[0]["problems"]


def test_mcq_zip_resolves_images_and_flags_missing_ones():
    book = Workbook()
    sheet = book.active
    sheet.title = "MCQs"
    sheet.append(qb.MCQ_HEADERS)
    sheet.append(["Q one", "See ![g](images/g.png)", "a", "b", "c", "d", "b", "why", "easy", "", "t1", "", 1, ""])
    sheet.append(["Q two", "See ![g](images/nope.png)", "a", "b", "c", "d", "2", "", "easy", "", "", "", 1, ""])
    buffer = io.BytesIO()
    book.save(buffer)
    raw = zipped({"mcqs.xlsx": buffer.getvalue(), "images/g.png": b"\x89PNG"})
    questions, report, images = qb.parse_mcq_zip(raw, "tactical", "aptitude", "numbers")
    assert [q["title"] for q in questions] == ["Q one"]
    assert questions[0]["multipleChoiceOptions"]["answer"] == [2] and questions[0]["subTopics"] == ["numbers"]
    assert list(images) == ["images/g.png"]
    assert any("not found" in p for r in report for p in r["problems"])
    qb.attach_images(questions, lambda ref: "https://cdn/x.png")
    assert "https://cdn/x.png" in questions[0]["description"]


def test_template_opens_and_has_headers():
    from openpyxl import load_workbook
    book = load_workbook(io.BytesIO(qb.mcq_template()))
    assert [c.value for c in book["MCQs"][1]][:3] == ["title", "description", "option1"]


def test_upload_endpoint_streams_progress_with_a_fake_bytexl():
    import json
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    import studio

    class Fake:
        posted, batches = [], []
        def bytexl_post(self, path, body):
            self.posted.append(path)
        def bytexl_get(self, path):
            return {"subjects": [{"_id": "s1", "title": "tactical"}],
                    "topics": [{"_id": "t1", "title": "os", "properties": {"subject": {"_id": "s1", "title": "tactical"}}}],
                    "subTopics": [{"_id": "u1", "title": "basics", "properties": {"subject": {"_id": "s1"}, "topic": {"_id": "t1", "title": "os"}}}]}
        def published_questions_named(self, titles):
            return [{"title": "Operating Systems - Demo"}]
        def upsert_assessment_questions(self, batch):
            self.batches.append(len(batch))
            return [{"_id": "x"} for _ in batch]
        def clear_list_cache(self):
            pass

    fake = Fake()
    qb.configure(fake)
    app = FastAPI()
    app.include_router(qb.router)
    app.dependency_overrides[studio.who] = lambda: {"email": "a@b.c"}
    client = TestClient(app)
    raw = zipped({"01_Basics/Operating Systems - Demo.md": CODING})
    files = {"file": ("q.zip", raw, "application/zip")}
    checked = client.post("/studio/api/qbank/coding/check", files=files, data={"subject": "tactical", "topic": "os"}).json()
    assert checked["existing"] == 1 and checked["newQuestions"] == 0 and checked["items"][0]["status"] == "exists"
    res = client.post("/studio/api/qbank/coding/upload", files=files, data={"subject": "tactical", "topic": "os", "update": "true"})
    events = [json.loads(line) for line in res.text.splitlines()]
    result = [e for e in events if e["kind"] == "result"][0]
    assert result["updated"] == 1 and result["created"] == 0 and result["failed"] == 0
    assert fake.posted == [] and fake.batches == [1]
    again = client.post("/studio/api/qbank/coding/upload", files=files, data={"subject": "tactical", "topic": "os"})
    result = [json.loads(l) for l in again.text.splitlines() if '"result"' in l][0]
    assert result["skipped"] == 1 and result["updated"] == 0


    # Taxonomy comes from the platform: unknown topics and unmatched folders are refused or flagged.
    tree = client.get("/studio/api/qbank/taxonomy").json()
    assert tree["subjects"][0]["topics"][0]["subTopics"] == ["basics"]
    refused = client.post("/studio/api/qbank/coding/check", files=files, data={"subject": "tactical", "topic": "nope"})
    assert refused.status_code == 400 and "not under tactical" in refused.json()["detail"]
    odd = zipped({"02_Unknown_Folder/x.md": CODING})
    flagged = client.post("/studio/api/qbank/coding/check", files={"file": ("q.zip", odd, "application/zip")}, data={"subject": "tactical", "topic": "os"}).json()
    assert flagged["invalid"] == 1 and "Pick a sub-topic" in flagged["items"][0]["problems"][0]
    fallback = client.post("/studio/api/qbank/coding/check", files={"file": ("q.zip", odd, "application/zip")}, data={"subject": "tactical", "topic": "os", "subtopic": "basics"}).json()
    assert fallback["invalid"] == 0
