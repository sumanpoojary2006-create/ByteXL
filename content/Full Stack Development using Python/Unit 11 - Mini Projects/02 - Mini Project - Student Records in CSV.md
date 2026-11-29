## The brief from the department office

The CSE department office keeps student details in a spreadsheet that three staff members edit by hand. Rows get duplicated, CGPAs are typed as "8.7.1", dates of birth appear in four different formats, and when the placement cell asks for the data "as JSON for the new portal", someone retypes it.

![Records are added to a CSV file, displayed from it and exported to JSON](images/u11-02-records-csv-json-flow.png)

> Records are added to a CSV file, displayed from it and exported to JSON

The office wants a small command-line program that keeps the records in a CSV file, refuses bad data at the moment it is entered, shows all records in a readable table, and exports them to a JSON file that the placement portal can load.

You will write it as two files: a module, `records.py`, holding all the logic, and `app.py`, a menu-driven program that uses it. Plan for about four hours.

## The record

Each student record has these fields, stored in this column order in `students.csv`:

| Field | Rule | Stored in the CSV as |
|---|---|---|
| `roll_no` | Exactly 10 characters, letters and digits only; unique across the file; compared in upper case | Upper case, e.g. `22AG1A0517` |
| `name` | Not empty after stripping; inner runs of spaces collapsed to one | As cleaned, e.g. `Meera Rao` |
| `branch` | One of `CSE`, `CSE-DS`, `CSE-AIML`, `IT`, `ECE` (case-insensitive input) | Upper case |
| `cgpa` | A number from 0 to 10 inclusive | Two decimals, e.g. `8.70` |
| `dob` | Entered as `DD/MM/YYYY`; must be a real date; the student must be at least 16 years old on the day the record is added | ISO format, e.g. `2004-12-15` |

## Part 1: The records module

In `records.py`, write a custom exception `RecordError` (inheriting from `ValueError`) and these functions. None of them may call `input()` or `print()`.

| Function | Behaviour |
|---|---|
| `clean_record(raw, existing_rolls, today)` | Takes a dictionary of raw text values (as typed by the user), a set of roll numbers already in the file, and today's `date`. Validates and cleans every field in the table order, raising `RecordError` with a specific message at the first problem. Returns a new dictionary of cleaned values, with `cgpa` as a `float` and `dob` as a `date`. |
| `load_records(path)` | Reads `students.csv` with `csv.DictReader` and returns a list of dictionaries with `cgpa` converted to `float` and `dob` to `date`. A missing file returns an empty list. |
| `add_record(path, record)` | Appends one cleaned record with `csv.DictWriter`, writing the header only if the file is new. |
| `export_json(records, path, exported_at)` | Writes a JSON file in the structure below, with `indent=2` and `ensure_ascii=False`, and returns the number of records written. |

The JSON export must have exactly this shape. Records are sorted by roll number, dates are ISO strings, and `exported_at` is an ISO timestamp:

```text
{
  "department": "CSE",
  "exported_at": "YYYY-MM-DDTHH:MM:SS",
  "count": N,
  "students": [
    {"roll_no": "...", "name": "...", "branch": "...", "cgpa": N.NN, "dob": "YYYY-MM-DD"},
    ...
  ]
}
```

Passing `today` and `exported_at` in as parameters, instead of calling `date.today()` and `datetime.now()` inside the functions, makes them testable with fixed dates.

Checkpoints, using `today = date(2026, 11, 23)` and `existing = {"22AG1A0517"}`:

| Raw input | Expected result |
|---|---|
| roll `22ag1a0521`, name `  kiran   kumar `, branch `cse-ds`, cgpa `7.456`, dob `03/05/2005` | Returns roll `22AG1A0521`, name `kiran kumar`, branch `CSE-DS`, cgpa `7.456`, dob `date(2005, 5, 3)` |
| Same, but roll `22AG1A0517` | `RecordError` (duplicate roll number) |
| Same, but cgpa `8.7.1` | `RecordError` (not a number) |
| Same, but cgpa `10.5` | `RecordError` (out of range) |
| Same, but dob `31/02/2005` | `RecordError` (not a real date) |
| Same, but dob `24/11/2010` | `RecordError` (younger than 16) |
| Same, but dob `23/11/2010` | Accepted (exactly 16 that day) |
| Same, but branch `MECH` | `RecordError` (unknown branch) |

Name case is kept as typed. Rounding to two decimals happens only when writing the CSV, not in `clean_record`.

## Part 2: The menu program

`app.py` imports from `records` and runs a menu loop under `if __name__ == "__main__":`

```text
Student Records
1. Add a student
2. Show all students
3. Export to JSON
4. Quit
Choose an option:
```

- Option 1 asks for the five fields one at a time, calls `clean_record` with `date.today()`, and on success appends the record and prints `Added <roll_no>`. On `RecordError` it prints `Not added: <message>` and returns to the menu; nothing is written.
- Option 2 prints all records in a table sorted by roll number, with columns Roll No (12), Name (20), Branch (10), CGPA (6, right-aligned, two decimals) and DOB (as `DD Mon YYYY`, e.g. `15 Dec 2004`), followed by a line `N students`. With no records, it prints `No students yet.`
- Option 3 writes `students.json` with `datetime.now()` (seconds precision) as the export time and prints `Exported N students to students.json`.
- Any other menu input prints `Please choose 1 to 4.`

## Part 3: Load the starter data

Use your program (option 1) to add these students, in this order. Some are meant to be rejected.

| Roll No | Name | Branch | CGPA | DOB |
|---|---|---|---|---|
| 22ag1a0517 | Meera Rao | CSE | 8.7 | 15/12/2004 |
| 22AG1A0521 | kiran   kumar | cse-ds | 7.456 | 03/05/2005 |
| 22AG1A0533 | Sana Fatima | CSE-AIML | 9.1 | 29/02/2004 |
| 22AG1A0517 | Meera R | CSE | 8.7 | 15/12/2004 |
| 22AG1A0540 | Arjun Nair | IT | 8.75 | 30/02/2005 |
| 22AG1A05 | Dev Patel | ECE | 6.9 | 11/07/2005 |
| 22AG1A0545 | Priya Menon | ece | 7.95 | 08/01/2005 |
| 22AG1A0550 | Zoya Khan | CSE | 11 | 19/09/2004 |

Then show all students and export to JSON.

The names, roll numbers and dates are invented for the exercise. Checkpoints: `students.csv` ends up with a header and 4 data rows, and `students.json` has `"count": 4`.

## Reference solution

Try the project yourself first. When you want to check your work, or you are stuck, open the tabs below: each tab is one file of a working solution, followed by what it prints.

<!-- widget: sol-p02 -->
<iframe title="Reference solution: Student Records in CSV" width="100%" height="640" style="border:0;width:100%;height:640px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;en&quot;&gt;&lt;head&gt;&lt;meta charset=&quot;utf-8&quot;&gt;&lt;meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;&gt;
&lt;style&gt;
*{box-sizing:border-box}html,body{margin:0;height:100%;overflow:hidden}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:8px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;height:100%;display:flex;flex-direction:column}
.top{padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3;display:flex;gap:10px;align-items:center}
.top b{font-size:15px}.top .sp{flex:1}.top button{font:inherit;font-size:13px;border-radius:8px;border:1px solid #2a78d6;background:#fff;color:#2a78d6;padding:2px 12px;cursor:pointer}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:8px 12px;border-bottom:1px solid #e3eefa;flex:none}
.tab{border:1px solid #b9d3f0;background:#fff;border-radius:8px;padding:2px 10px;font:12.5px Consolas,Menlo,monospace;cursor:pointer;color:#2a5d94;white-space:nowrap}
.tab.on{background:#2a78d6;color:#fff;border-color:#2a78d6}.tab.out{font-family:Calibri,sans-serif;border-style:dashed}
.note{flex:none;padding:6px 14px;background:#fff8e6;border-bottom:1px solid #f2e3b3;font-size:13.5px}
.body{flex:1;min-height:0;overflow:auto;background:#f7fafd}
pre{margin:0;padding:10px 14px;font:13px/1.55 Consolas,Menlo,monospace;white-space:pre;tab-size:4}
.ln{display:flex}.ln i{color:#8aa3bd;font-style:normal;width:34px;flex:none;text-align:right;padding-right:10px;user-select:none}
&lt;/style&gt;&lt;/head&gt;&lt;body&gt;
&lt;div class=&quot;card&quot;&gt;&lt;div class=&quot;top&quot;&gt;&lt;b id=&quot;ttl&quot;&gt;&lt;/b&gt;&lt;span class=&quot;sp&quot;&gt;&lt;/span&gt;&lt;button id=&quot;cp&quot;&gt;Copy file&lt;/button&gt;&lt;/div&gt;
&lt;div class=&quot;note&quot; id=&quot;note&quot;&gt;&lt;/div&gt;&lt;div class=&quot;tabs&quot; id=&quot;tabs&quot;&gt;&lt;/div&gt;&lt;div class=&quot;body&quot; id=&quot;body&quot;&gt;&lt;/div&gt;&lt;/div&gt;
&lt;script&gt;
const D={&quot;title&quot;: &quot;Reference solution: Student Records in CSV&quot;, &quot;note&quot;: &quot;Build it yourself first. Use these files to check your work, or to get unstuck, then compare them with your own code line by line.&quot;, &quot;files&quot;: [{&quot;name&quot;: &quot;app.py&quot;, &quot;code&quot;: &quot;from datetime import date, datetime\n\nfrom records import RecordError, add_record, clean_record, export_json, load_records\n\nCSV_PATH = \&quot;students.csv\&quot;\nJSON_PATH = \&quot;students.json\&quot;\nMENU = \&quot;\&quot;\&quot;Student Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\&quot;\&quot;\&quot;\n\n\ndef add_student():\n    raw = {\n        \&quot;roll_no\&quot;: input(\&quot;Roll No: \&quot;),\n        \&quot;name\&quot;: input(\&quot;Name: \&quot;),\n        \&quot;branch\&quot;: input(\&quot;Branch: \&quot;),\n        \&quot;cgpa\&quot;: input(\&quot;CGPA: \&quot;),\n        \&quot;dob\&quot;: input(\&quot;DOB (DD/MM/YYYY): \&quot;),\n    }\n    existing = {r[\&quot;roll_no\&quot;] for r in load_records(CSV_PATH)}\n    try:\n        record = clean_record(raw, existing, date.today())\n    except RecordError as error:\n        print(f\&quot;Not added: {error}\&quot;)\n        return\n    add_record(CSV_PATH, record)\n    print(f\&quot;Added {record[&#x27;roll_no&#x27;]}\&quot;)\n\n\ndef show_students():\n    records = sorted(load_records(CSV_PATH), key=lambda r: r[\&quot;roll_no\&quot;])\n    if not records:\n        print(\&quot;No students yet.\&quot;)\n        return\n    print(f\&quot;{&#x27;Roll No&#x27;:&lt;12}{&#x27;Name&#x27;:&lt;20}{&#x27;Branch&#x27;:&lt;10}{&#x27;CGPA&#x27;:&gt;6}  DOB\&quot;)\n    for r in records:\n        print(f\&quot;{r[&#x27;roll_no&#x27;]:&lt;12}{r[&#x27;name&#x27;]:&lt;20}{r[&#x27;branch&#x27;]:&lt;10}{r[&#x27;cgpa&#x27;]:&gt;6.2f}  {r[&#x27;dob&#x27;]:%d %b %Y}\&quot;)\n    print(f\&quot;{len(records)} students\&quot;)\n\n\ndef export_students():\n    count = export_json(load_records(CSV_PATH), JSON_PATH, datetime.now())\n    print(f\&quot;Exported {count} students to {JSON_PATH}\&quot;)\n\n\ndef main():\n    while True:\n        print(MENU)\n        choice = input(\&quot;Choose an option: \&quot;).strip()\n        if choice == \&quot;1\&quot;:\n            add_student()\n        elif choice == \&quot;2\&quot;:\n            show_students()\n        elif choice == \&quot;3\&quot;:\n            export_students()\n        elif choice == \&quot;4\&quot;:\n            break\n        else:\n            print(\&quot;Please choose 1 to 4.\&quot;)\n\n\nif __name__ == \&quot;__main__\&quot;:\n    main()&quot;}, {&quot;name&quot;: &quot;records.py&quot;, &quot;code&quot;: &quot;import csv\nimport json\nimport os\nimport re\nfrom datetime import date, datetime\n\nFIELDS = [\&quot;roll_no\&quot;, \&quot;name\&quot;, \&quot;branch\&quot;, \&quot;cgpa\&quot;, \&quot;dob\&quot;]\nBRANCHES = {\&quot;CSE\&quot;, \&quot;CSE-DS\&quot;, \&quot;CSE-AIML\&quot;, \&quot;IT\&quot;, \&quot;ECE\&quot;}\n\n\nclass RecordError(ValueError):\n    pass\n\n\ndef _age_on(dob, today):\n    years = today.year - dob.year\n    if (today.month, today.day) &lt; (dob.month, dob.day):\n        years -= 1\n    return years\n\n\ndef clean_record(raw, existing_rolls, today):\n    roll = raw[\&quot;roll_no\&quot;].strip().upper()\n    if not re.fullmatch(r\&quot;[A-Z0-9]{10}\&quot;, roll):\n        raise RecordError(\&quot;roll number must be exactly 10 letters or digits\&quot;)\n    if roll in existing_rolls:\n        raise RecordError(f\&quot;roll number {roll} already exists\&quot;)\n\n    name = \&quot; \&quot;.join(raw[\&quot;name\&quot;].split())\n    if not name:\n        raise RecordError(\&quot;name must not be empty\&quot;)\n\n    branch = raw[\&quot;branch\&quot;].strip().upper()\n    if branch not in BRANCHES:\n        raise RecordError(f\&quot;unknown branch {raw[&#x27;branch&#x27;].strip()!r}\&quot;)\n\n    try:\n        cgpa = float(raw[\&quot;cgpa\&quot;])\n    except ValueError:\n        raise RecordError(f\&quot;cgpa {raw[&#x27;cgpa&#x27;]!r} is not a number\&quot;) from None\n    if not 0 &lt;= cgpa &lt;= 10:\n        raise RecordError(\&quot;cgpa must be between 0 and 10\&quot;)\n\n    try:\n        dob = datetime.strptime(raw[\&quot;dob\&quot;].strip(), \&quot;%d/%m/%Y\&quot;).date()\n    except ValueError:\n        raise RecordError(f\&quot;dob {raw[&#x27;dob&#x27;].strip()!r} is not a real date (use DD/MM/YYYY)\&quot;) from None\n    if _age_on(dob, today) &lt; 16:\n        raise RecordError(\&quot;student must be at least 16 years old\&quot;)\n\n    return {\&quot;roll_no\&quot;: roll, \&quot;name\&quot;: name, \&quot;branch\&quot;: branch, \&quot;cgpa\&quot;: cgpa, \&quot;dob\&quot;: dob}\n\n\ndef load_records(path):\n    if not os.path.exists(path):\n        return []\n    with open(path, newline=\&quot;\&quot;, encoding=\&quot;utf-8\&quot;) as f:\n        rows = list(csv.DictReader(f))\n    for r in rows:\n        r[\&quot;cgpa\&quot;] = float(r[\&quot;cgpa\&quot;])\n        r[\&quot;dob\&quot;] = date.fromisoformat(r[\&quot;dob\&quot;])\n    return rows\n\n\ndef add_record(path, record):\n    is_new = not os.path.exists(path)\n    with open(path, \&quot;a\&quot;, newline=\&quot;\&quot;, encoding=\&quot;utf-8\&quot;) as f:\n        writer = csv.DictWriter(f, fieldnames=FIELDS)\n        if is_new:\n            writer.writeheader()\n        writer.writerow({\n            \&quot;roll_no\&quot;: record[\&quot;roll_no\&quot;],\n            \&quot;name\&quot;: record[\&quot;name\&quot;],\n            \&quot;branch\&quot;: record[\&quot;branch\&quot;],\n            \&quot;cgpa\&quot;: f\&quot;{record[&#x27;cgpa&#x27;]:.2f}\&quot;,\n            \&quot;dob\&quot;: record[\&quot;dob\&quot;].isoformat(),\n        })\n\n\ndef export_json(records, path, exported_at):\n    students = [\n        {\&quot;roll_no\&quot;: r[\&quot;roll_no\&quot;], \&quot;name\&quot;: r[\&quot;name\&quot;], \&quot;branch\&quot;: r[\&quot;branch\&quot;],\n         \&quot;cgpa\&quot;: round(r[\&quot;cgpa\&quot;], 2), \&quot;dob\&quot;: r[\&quot;dob\&quot;].isoformat()}\n        for r in sorted(records, key=lambda r: r[\&quot;roll_no\&quot;])\n    ]\n    data = {\n        \&quot;department\&quot;: \&quot;CSE\&quot;,\n        \&quot;exported_at\&quot;: exported_at.isoformat(timespec=\&quot;seconds\&quot;),\n        \&quot;count\&quot;: len(students),\n        \&quot;students\&quot;: students,\n    }\n    with open(path, \&quot;w\&quot;, encoding=\&quot;utf-8\&quot;) as f:\n        json.dump(data, f, indent=2, ensure_ascii=False)\n    return len(students)&quot;}, {&quot;name&quot;: &quot;requirements.txt&quot;, &quot;code&quot;: &quot;# This project uses only the Python standard library, so nothing needs to be installed.&quot;}, {&quot;name&quot;: &quot;tests.py&quot;, &quot;code&quot;: &quot;from datetime import date\n\nfrom records import RecordError, clean_record\n\nTODAY = date(2026, 11, 23)\nEXISTING = {\&quot;22AG1A0517\&quot;}\nBASE = {\&quot;roll_no\&quot;: \&quot;22ag1a0521\&quot;, \&quot;name\&quot;: \&quot;  kiran   kumar \&quot;, \&quot;branch\&quot;: \&quot;cse-ds\&quot;, \&quot;cgpa\&quot;: \&quot;7.456\&quot;, \&quot;dob\&quot;: \&quot;03/05/2005\&quot;}\n\n\ndef check(label, change, expect_error):\n    raw = dict(BASE, **change)\n    try:\n        result = clean_record(raw, EXISTING, TODAY)\n        ok = not expect_error\n    except RecordError:\n        ok = expect_error\n    print(\&quot;PASS\&quot; if ok else \&quot;FAIL\&quot;, label)\n\n\nresult = clean_record(BASE, EXISTING, TODAY)\nexpected = {\&quot;roll_no\&quot;: \&quot;22AG1A0521\&quot;, \&quot;name\&quot;: \&quot;kiran kumar\&quot;, \&quot;branch\&quot;: \&quot;CSE-DS\&quot;, \&quot;cgpa\&quot;: 7.456, \&quot;dob\&quot;: date(2005, 5, 3)}\nprint(\&quot;PASS\&quot; if result == expected else \&quot;FAIL\&quot;, \&quot;valid record is cleaned\&quot;)\ncheck(\&quot;duplicate roll number\&quot;, {\&quot;roll_no\&quot;: \&quot;22AG1A0517\&quot;}, True)\ncheck(\&quot;cgpa 8.7.1\&quot;, {\&quot;cgpa\&quot;: \&quot;8.7.1\&quot;}, True)\ncheck(\&quot;cgpa 10.5\&quot;, {\&quot;cgpa\&quot;: \&quot;10.5\&quot;}, True)\ncheck(\&quot;dob 31/02/2005\&quot;, {\&quot;dob\&quot;: \&quot;31/02/2005\&quot;}, True)\ncheck(\&quot;younger than 16\&quot;, {\&quot;dob\&quot;: \&quot;24/11/2010\&quot;}, True)\ncheck(\&quot;exactly 16 that day\&quot;, {\&quot;dob\&quot;: \&quot;23/11/2010\&quot;}, False)\ncheck(\&quot;unknown branch\&quot;, {\&quot;branch\&quot;: \&quot;MECH\&quot;}, True)&quot;}, {&quot;name&quot;: &quot;Output: python tests.py&quot;, &quot;code&quot;: &quot;PASS valid record is cleaned\nPASS duplicate roll number\nPASS cgpa 8.7.1\nPASS cgpa 10.5\nPASS dob 31/02/2005\nPASS younger than 16\nPASS exactly 16 that day\nPASS unknown branch&quot;, &quot;out&quot;: true}, {&quot;name&quot;: &quot;Output: Part 3 session&quot;, &quot;code&quot;: &quot;Student Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Added 22AG1A0517\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Added 22AG1A0521\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Added 22AG1A0533\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Not added: roll number 22AG1A0517 already exists\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Not added: dob &#x27;30/02/2005&#x27; is not a real date (use DD/MM/YYYY)\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Not added: roll number must be exactly 10 letters or digits\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Added 22AG1A0545\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No: Name: Branch: CGPA: DOB (DD/MM/YYYY): Not added: cgpa must be between 0 and 10\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Roll No     Name                Branch      CGPA  DOB\n22AG1A0517  Meera Rao           CSE         8.70  15 Dec 2004\n22AG1A0521  kiran kumar         CSE-DS      7.46  03 May 2005\n22AG1A0533  Sana Fatima         CSE-AIML    9.10  29 Feb 2004\n22AG1A0545  Priya Menon         ECE         7.95  08 Jan 2005\n4 students\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: Exported 4 students to students.json\nStudent Records\n1. Add a student\n2. Show all students\n3. Export to JSON\n4. Quit\nChoose an option: &quot;, &quot;out&quot;: true}, {&quot;name&quot;: &quot;Output: students.csv&quot;, &quot;code&quot;: &quot;roll_no,name,branch,cgpa,dob\n22AG1A0517,Meera Rao,CSE,8.70,2004-12-15\n22AG1A0521,kiran kumar,CSE-DS,7.46,2005-05-03\n22AG1A0533,Sana Fatima,CSE-AIML,9.10,2004-02-29\n22AG1A0545,Priya Menon,ECE,7.95,2005-01-08&quot;, &quot;out&quot;: true}]};const $=i=&gt;document.getElementById(i);
const esc=s=&gt;s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/&lt;/g,&quot;&amp;lt;&quot;).replace(/&gt;/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;$(&quot;note&quot;).textContent=D.note;
let i=0;
function render(){
 $(&quot;tabs&quot;).innerHTML=D.files.map((f,k)=&gt;`&lt;span class=&quot;tab ${f.out?&quot;out&quot;:&quot;&quot;} ${k===i?&quot;on&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;&gt;${esc(f.name)}&lt;/span&gt;`).join(&quot;&quot;);
 $(&quot;tabs&quot;).querySelectorAll(&quot;.tab&quot;).forEach(t=&gt;t.onclick=()=&gt;{i=+t.dataset.k;render();$(&quot;body&quot;).scrollTop=0});
 const f=D.files[i];$(&quot;body&quot;).innerHTML=&quot;&lt;pre&gt;&quot;+(f.out?esc(f.code):f.code.split(&quot;\n&quot;).map((l,n)=&gt;`&lt;div class=&quot;ln&quot;&gt;&lt;i&gt;${n+1}&lt;/i&gt;${esc(l)||&quot; &quot;}&lt;/div&gt;`).join(&quot;&quot;))+&quot;&lt;/pre&gt;&quot;;
}
$(&quot;cp&quot;).onclick=()=&gt;{const ta=document.createElement(&quot;textarea&quot;);ta.value=D.files[i].code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;);$(&quot;cp&quot;).textContent=&quot;Copied&quot;}catch(e){}ta.remove();setTimeout(()=&gt;$(&quot;cp&quot;).textContent=&quot;Copy file&quot;,1500)};
render();
&lt;/script&gt;&lt;/body&gt;&lt;/html&gt;
"></iframe>

## Where to Build This Project

Build this project in a ByteXL Nimbus workspace, a ready-made coding environment that opens in your browser, so nothing needs to be installed on your computer.

1. Go to [bytexl.app/nimbus](https://bytexl.app/nimbus).
2. Click **Create new workspace**.

![The Nimbus dashboard with the Create new workspace button highlighted](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/01_create_new_workspace.png)

3. Select the **Python** template, then click **Next**.

![Select the Python template and click Next](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/02_select_python_template.png)

4. Enter a workspace name, for example `student-records`, and click **Launch Workspace**.

![Enter a workspace name and launch the Python workspace](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/03_name_and_launch_workspace.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Create your `.py` file in the editor and run it from the terminal with `python filename.py`.
