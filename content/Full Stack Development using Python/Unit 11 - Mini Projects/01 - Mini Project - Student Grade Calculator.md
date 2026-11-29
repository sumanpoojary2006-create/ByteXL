## The brief from the examination branch

The examination branch receives semester marks from faculty as a list of records, one per student. Most records are fine, but every semester some arrive broken: a mark of 105 typed instead of 95, a mark entered as text, a student with only four of the five marks, a record with no name at all. Today these are caught by hand, late, and sometimes after a grade sheet has already been printed with a wrong grade on it.

![Each record is validated, becomes a Student and is graded for the sheet](images/u11-01-grade-calculator-flow.png)

> Each record is validated, becomes a Student and is graded for the sheet

The branch wants a small program that turns each valid record into a `Student` object with a correctly computed grade, rejects every invalid record with a precise reason, and prints a grade sheet followed by a list of rejected records for faculty to correct. Bad data must never produce a grade.

You will write `grade_calculator.py`. Plan for about three to four hours.

## The grading rules

The college grades on the average of five subject marks, each out of 100, using this fixed scale:

| Average | Grade |
|---|---|
| 90 and above | O |
| 80 to below 90 | A+ |
| 70 to below 80 | A |
| 60 to below 70 | B+ |
| 50 to below 60 | B |
| 40 to below 50 | C |
| Below 40 | F |

There is one more rule: a student who scores below 40 in any single subject receives F, whatever their average.

A record is valid only if all of the following hold:

- the name, after stripping spaces, is not empty;
- there are exactly five marks;
- every mark is an `int` (not a string, not a float, not `True`/`False`);
- every mark is between 0 and 100 inclusive.

## The data

Copy this list into `grade_calculator.py` as `RECORDS`. Each record is a tuple of a name and a list of marks. The names and marks are invented for the exercise.

```python norun
RECORDS = [
    ("Aarav Reddy", [78, 82, 69, 74, 80]),
    ("Diya Sharma", [95, 91, 88, 97, 93]),
    ("Kiran Kumar", [45, 52, 38, 61, 70]),
    ("Meera Rao", [88, 79, 92, 85, 90]),
    ("  ", [70, 70, 70, 70, 70]),
    ("Rohan Das", [55, 105, 60, 58, 62]),
    ("Sana Fatima", [66, 71, 59, 64, 68]),
    ("Vikram Singh", [50, 48, 55, "52", 51]),
    ("Zoya Khan", [90, 90, 90, 90, 89]),
    ("Arjun Nair", [72, 68, 75, 70]),
    ("Priya Menon", [40, 41, 40, 42, 40]),
    ("Dev Patel", [35, 30, 41, 38, 33]),
    ("Lakshmi Iyer", [81, 77, 79, 84, 80.5]),
    ("Farhan Ali", [60, 62, 58, 61, 59]),
]
```

## Part 1: Exceptions

Define a base exception `InvalidRecordError` (inheriting from `ValueError`) and three subclasses:

| Exception | Raised when |
|---|---|
| `MissingNameError` | The name is empty after stripping |
| `MarksCountError` | The number of marks is not exactly five |
| `InvalidMarksError` | Any mark is not an `int`, or is outside 0 to 100 |

`InvalidMarksError` must store the offending value in an attribute named `value` and the position of that mark (starting at 1) in an attribute named `position`, and its message must name both, for example `mark 2 is 105, must be between 0 and 100` or `mark 4 is '52', must be a whole number`.

## Part 2: The Student class

Write a `Student` class with:

| Member | Behaviour |
|---|---|
| `__init__(self, name, marks)` | Validates the record in the order name, count, marks, raising the matching exception at the first problem. Stores the stripped name and a copy of the marks list. |
| `average(self)` | Returns the average of the five marks as a float. |
| `grade(self)` | Returns the grade from the scale above, applying the any-subject-below-40 rule. |
| `__str__(self)` | Returns the student's name, average and grade (layout below). |

Validation happens only in `__init__`, so it is impossible to hold a `Student` object built from bad data. `grade()` must work from `average()` rather than recomputing the average itself.

Checkpoints:

| Code | Expected |
|---|---|
| `Student("Meera Rao", [88, 79, 92, 85, 90]).average()` | `86.8` |
| `Student("X", [40, 40, 40, 40, 40]).grade()` | `'C'` |
| `Student("X", [39, 100, 100, 100, 100]).grade()` | `'F'` |
| `Student("X", [90, 90, 90, 90, 90]).grade()` | `'O'` |
| `Student("X", [80, 80, 80, 80, 79]).grade()` | `'A'` |
| `Student("X", [1, 2, 3])` | Raises `MarksCountError` |

## Part 3: Processing the records

Write a function `process(records)` that returns a tuple `(students, rejected)`:

- `students` is a list of `Student` objects for every valid record, in input order;
- `rejected` is a list of `(row_number, name, reason)` tuples, where `row_number` starts at 1, `name` is the raw name as given, and `reason` is the exception's class name followed by its message.

`process` must catch `InvalidRecordError` only. Any other exception is a bug in your code and must not be hidden.

Checkpoint: `process(RECORDS)` returns 9 students and 5 rejected records.

## Part 4: The grade sheet

Print the report in this layout (placeholder values shown):

```text
GRADE SHEET (N students)
Name              Average  Grade
<Name>              NN.NN  X
...
Grade counts: O=N, A+=N, A=N, B+=N, B=N, C=N, F=N

REJECTED RECORDS (N)
Row N  <name>: <ExceptionName>: <message>
...
```

- Students appear in descending order of average; ties are broken by name, A to Z.
- Name is left-aligned in 16 characters, Average is right-aligned in 9 with two decimals, followed by two spaces and the grade.
- Grade counts list every grade in scale order, including grades with a count of zero. Build the counts with a dictionary.
- Rejected records appear in row order, showing the raw name in quotes as Python's `repr` would show it.

## Reference solution

Try the project yourself first. When you want to check your work, or you are stuck, open the tabs below: each tab is one file of a working solution, followed by what it prints.

<!-- widget: sol-p01 -->
<iframe title="Reference solution: Student Grade Calculator" width="100%" height="640" style="border:0;width:100%;height:640px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="&lt;!DOCTYPE html&gt;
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
const D={&quot;title&quot;: &quot;Reference solution: Student Grade Calculator&quot;, &quot;note&quot;: &quot;Build it yourself first. Use these files to check your work, or to get unstuck, then compare them with your own code line by line.&quot;, &quot;files&quot;: [{&quot;name&quot;: &quot;grade_calculator.py&quot;, &quot;code&quot;: &quot;RECORDS = [\n    (\&quot;Aarav Reddy\&quot;, [78, 82, 69, 74, 80]),\n    (\&quot;Diya Sharma\&quot;, [95, 91, 88, 97, 93]),\n    (\&quot;Kiran Kumar\&quot;, [45, 52, 38, 61, 70]),\n    (\&quot;Meera Rao\&quot;, [88, 79, 92, 85, 90]),\n    (\&quot;  \&quot;, [70, 70, 70, 70, 70]),\n    (\&quot;Rohan Das\&quot;, [55, 105, 60, 58, 62]),\n    (\&quot;Sana Fatima\&quot;, [66, 71, 59, 64, 68]),\n    (\&quot;Vikram Singh\&quot;, [50, 48, 55, \&quot;52\&quot;, 51]),\n    (\&quot;Zoya Khan\&quot;, [90, 90, 90, 90, 89]),\n    (\&quot;Arjun Nair\&quot;, [72, 68, 75, 70]),\n    (\&quot;Priya Menon\&quot;, [40, 41, 40, 42, 40]),\n    (\&quot;Dev Patel\&quot;, [35, 30, 41, 38, 33]),\n    (\&quot;Lakshmi Iyer\&quot;, [81, 77, 79, 84, 80.5]),\n    (\&quot;Farhan Ali\&quot;, [60, 62, 58, 61, 59]),\n]\n\nSCALE = [(90, \&quot;O\&quot;), (80, \&quot;A+\&quot;), (70, \&quot;A\&quot;), (60, \&quot;B+\&quot;), (50, \&quot;B\&quot;), (40, \&quot;C\&quot;)]\nGRADES = [\&quot;O\&quot;, \&quot;A+\&quot;, \&quot;A\&quot;, \&quot;B+\&quot;, \&quot;B\&quot;, \&quot;C\&quot;, \&quot;F\&quot;]\n\n\nclass InvalidRecordError(ValueError):\n    pass\n\n\nclass MissingNameError(InvalidRecordError):\n    pass\n\n\nclass MarksCountError(InvalidRecordError):\n    pass\n\n\nclass InvalidMarksError(InvalidRecordError):\n    def __init__(self, value, position, message):\n        super().__init__(message)\n        self.value = value\n        self.position = position\n\n\nclass Student:\n    def __init__(self, name, marks):\n        if not name.strip():\n            raise MissingNameError(\&quot;name is empty\&quot;)\n        if len(marks) != 5:\n            raise MarksCountError(f\&quot;expected 5 marks, got {len(marks)}\&quot;)\n        for position, mark in enumerate(marks, start=1):\n            if isinstance(mark, bool) or not isinstance(mark, int):\n                raise InvalidMarksError(mark, position, f\&quot;mark {position} is {mark!r}, must be a whole number\&quot;)\n            if not 0 &lt;= mark &lt;= 100:\n                raise InvalidMarksError(mark, position, f\&quot;mark {position} is {mark}, must be between 0 and 100\&quot;)\n        self.name = name.strip()\n        self.marks = list(marks)\n\n    def average(self):\n        return sum(self.marks) / len(self.marks)\n\n    def grade(self):\n        if min(self.marks) &lt; 40:\n            return \&quot;F\&quot;\n        avg = self.average()\n        for cutoff, letter in SCALE:\n            if avg &gt;= cutoff:\n                return letter\n        return \&quot;F\&quot;\n\n    def __str__(self):\n        return f\&quot;{self.name:&lt;16}{self.average():&gt;9.2f}  {self.grade()}\&quot;\n\n\ndef process(records):\n    students, rejected = [], []\n    for row, (name, marks) in enumerate(records, start=1):\n        try:\n            students.append(Student(name, marks))\n        except InvalidRecordError as error:\n            rejected.append((row, name, f\&quot;{type(error).__name__}: {error}\&quot;))\n    return students, rejected\n\n\ndef main():\n    students, rejected = process(RECORDS)\n    ranked = sorted(students, key=lambda s: (-s.average(), s.name))\n    print(f\&quot;GRADE SHEET ({len(ranked)} students)\&quot;)\n    print(f\&quot;{&#x27;Name&#x27;:&lt;16}{&#x27;Average&#x27;:&gt;9}  Grade\&quot;)\n    for s in ranked:\n        print(s)\n    counts = {g: 0 for g in GRADES}\n    for s in ranked:\n        counts[s.grade()] += 1\n    print(\&quot;Grade counts: \&quot; + \&quot;, \&quot;.join(f\&quot;{g}={counts[g]}\&quot; for g in GRADES))\n    print(f\&quot;REJECTED RECORDS ({len(rejected)})\&quot;)\n    for row, name, reason in rejected:\n        print(f\&quot;Row {row}  {name!r}: {reason}\&quot;)\n\n\nif __name__ == \&quot;__main__\&quot;:\n    main()&quot;}, {&quot;name&quot;: &quot;Output: python grade_calculator.py&quot;, &quot;code&quot;: &quot;GRADE SHEET (9 students)\nName              Average  Grade\nDiya Sharma         92.80  O\nZoya Khan           89.80  A+\nMeera Rao           86.80  A+\nAarav Reddy         76.60  A\nSana Fatima         65.60  B+\nFarhan Ali          60.00  B+\nKiran Kumar         53.20  F\nPriya Menon         40.60  C\nDev Patel           35.40  F\nGrade counts: O=1, A+=2, A=1, B+=2, B=0, C=1, F=2\nREJECTED RECORDS (5)\nRow 5  &#x27;  &#x27;: MissingNameError: name is empty\nRow 6  &#x27;Rohan Das&#x27;: InvalidMarksError: mark 2 is 105, must be between 0 and 100\nRow 8  &#x27;Vikram Singh&#x27;: InvalidMarksError: mark 4 is &#x27;52&#x27;, must be a whole number\nRow 10  &#x27;Arjun Nair&#x27;: MarksCountError: expected 5 marks, got 4\nRow 13  &#x27;Lakshmi Iyer&#x27;: InvalidMarksError: mark 5 is 80.5, must be a whole number&quot;, &quot;out&quot;: true}]};const $=i=&gt;document.getElementById(i);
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

4. Enter a workspace name, for example `grade-calculator`, and click **Launch Workspace**.

![Enter a workspace name and launch the Python workspace](https://s3.ap-south-1.amazonaws.com/static.bytexl.app/uploads/44sjn9mdv/content/nimbus-python/03_name_and_launch_workspace.png)

5. Wait for the workspace to open. The editor is on the left and the terminal is at the bottom. Create your `.py` file in the editor and run it from the terminal with `python filename.py`.
