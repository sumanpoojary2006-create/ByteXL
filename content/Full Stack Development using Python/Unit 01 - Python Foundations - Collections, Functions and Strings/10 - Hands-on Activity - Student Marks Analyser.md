## The brief from the exam cell

The exam cell of an engineering college has the internal marks of one CSE section for five subjects. The marks were exported from an old spreadsheet into plain text, and the export is untidy: names are in mixed case, some have extra spaces, and the columns are separated by commas with uneven spacing. Before the class review meeting, the class teacher wants a one-page report printed in the terminal that answers four questions:

![The activity builds a dictionary of marks, analyses it with functions and prints a report](images/u01-10-marks-analyser-flow.png)

> The activity builds a dictionary of marks, analyses it with functions and prints a report

1. What is each student's total and average, and did they pass?
2. Who is the class topper, and how many students passed?
3. How did the class do in each subject?
4. Which students failed which subjects, so that remedial classes can be planned?

You will write one Python program, `marks_analyser.py`, that stores the marks in a dictionary of lists, answers the questions with small functions, and prints the report with f-strings. Plan for about two hours. Work through the parts in order; each one uses what the previous one built.

## What you need before starting

| Requirement | How to check |
|---|---|
| Python 3.10 or later | `python --version` in a terminal |
| A code editor (VS Code or similar) | You can create and save a `.py` file |
| A folder for the activity | It contains only `marks_analyser.py` when you start |

The program uses only built-in Python: no imports, no files, no third-party libraries.

## The data

Copy the following text into the top of `marks_analyser.py` exactly as shown, as a triple-quoted string assigned to a variable named `RAW_MARKS`. The first line is a header. Every other line is one student: roll number, name, then marks out of 100 in Python Programming, Database Management Systems, Operating Systems, Computer Networks and Engineering Mathematics.

```text
roll, name, python, dbms, os, cn, maths
22AG1A0501,  aarav reddy , 78, 65, 71, 58, 82
22AG1A0502, DIYA SHARMA, 91, 88, 79, 85, 94
22AG1A0503, kiran kumar, 45, 38, 52, 41, 60
22AG1A0504, Meera Rao , 88, 92, 85, 90, 79
22AG1A0505, rohan das, 34, 41, 39, 45, 30
22AG1A0506, sana  fatima, 72, 68, 75, 70, 66
22AG1A0507, Vikram Singh, 55, 61, 48, 52, 57
22AG1A0508, zoya khan, 95, 87, 91, 89, 93
22AG1A0509, ARJUN NAIR, 63, 57, 66, 39, 71
22AG1A0510, priya menon, 81, 76, 83, 78, 88
22AG1A0511, Dev   Patel, 40, 44, 42, 40, 47
22AG1A0512, lakshmi iyer, 68, 73, 59, 64, 70
```

The names and marks are made up for the exercise. A few facts about the data shape the code you write:

- Every value has spaces around it that must be removed before use. Some names also have two or three spaces between the first and last name.
- Names appear in lower case, upper case and mixed case. In the report, every name must appear in title case with single spaces, for example `Aarav Reddy`.
- Marks are text in the raw string. They must be converted to integers before any arithmetic.
- The subject order in the header is the order of the marks on every line. Your code must read the subject names from the header rather than typing them in by hand, so that the program still works if the exam cell adds a subject next semester.

The pass rule used by the college is fixed: a student passes only if they score at least 40 in every subject. A score of exactly 40 is a pass.

## Part 1: Build the dictionary of lists

Parse `RAW_MARKS` into three structures:

- `subjects`: a list of the five subject names from the header, lower case, in header order: `["python", "dbms", "os", "cn", "maths"]`.
- `marks`: a dictionary whose keys are cleaned student names and whose values are lists of five integer marks, in subject order.
- `roll_of`: a dictionary mapping each cleaned student name to their roll number.

Use string methods to clean the text (`strip`, `split`, `splitlines`, `join`, `title`) and a comprehension wherever you build a list from another list.

Checkpoints you can verify before moving on:

| Check | Expected |
|---|---|
| `len(marks)` | `12` |
| Total number of marks stored, summed over all students | `60` |
| `marks["Meera Rao"]` | `[88, 92, 85, 90, 79]` |
| `roll_of["Sana Fatima"]` | `'22AG1A0506'` |
| `type(marks["Zoya Khan"][0])` | `<class 'int'>` |

If `marks["Sana Fatima"]` raises a `KeyError`, look at how you cleaned the name: the raw line has two spaces between the two words.

## Part 2: Write the analysis functions

Write the following functions. Each one must return its result; none of them may print anything.

| Function | Returns |
|---|---|
| `average(scores)` | The mean of a list of marks, as a float |
| `has_passed(scores, pass_mark=40)` | `True` if every mark is at least `pass_mark`, else `False` |
| `topper(data)` | A tuple `(name, total)` for the student with the highest total in the dictionary `data` |
| `pass_count(data, pass_mark=40)` | How many students in `data` passed |
| `failed_subjects(scores, subjects, pass_mark=40)` | A list of the subject names in which `scores` is below `pass_mark`, in subject order |
| `subject_averages(data, subjects)` | A dictionary mapping each subject name to the class average in that subject, rounded to 2 decimals |

Rules for this part:

- `topper` must use `max()` with a `key=lambda ...`. Do not write your own loop to track the largest total.
- `subject_averages` must be a single dictionary comprehension (it may call `average`).
- `pass_count` and `has_passed` must use the `pass_mark` parameter, not the number 40 written inside the function body.

Checkpoints:

| Call | Expected |
|---|---|
| `average([88, 92, 85, 90, 79])` | `86.8` |
| `has_passed([40, 44, 42, 40, 47])` | `True` |
| `has_passed([40, 44, 42, 40, 47], pass_mark=45)` | `False` |
| `failed_subjects([60, 39, 50, 39, 70], subjects)` | `['dbms', 'cn']` |
| `pass_count({"A": [50, 50, 50, 50, 50], "B": [39, 90, 90, 90, 90]})` | `1` |

These checks use test values, not the class data. Run each one in a scratch file or at the bottom of your program before you build the report, and remove them afterwards.

## Part 3: Rank the class

Produce `ranking`, a list of student names ordered by total marks from highest to lowest. If two students have the same total, the one whose name comes first alphabetically is ranked higher. Use `sorted()` with a single `key=lambda ...` that returns a tuple. Do not use `reverse=True`.

Checkpoint: `len(ranking)` is `12` and every name in `marks` appears exactly once in it. You can test the second part with a set: `set(ranking) == set(marks)`.

## Part 4: Print the report

Print the report in exactly the layout below. The values shown here are placeholders (`NN`, `X.XX`, names in angle brackets) to show the layout; your program fills in the real ones. Every line must be produced with f-strings, using width, alignment and decimal-place format specifiers. Do not pad with hand-typed spaces.

```text
==================== CSE-A INTERNAL MARKS REPORT ====================
Rank  Roll No     Name             Total   Average  Result
   1  22AG1A05NN  <Name>             NNN     NN.NN  PASS
   2  22AG1A05NN  <Name>             NNN     NN.NN  FAIL
 ...
---------------------------------------------------------------------
Class topper : <Name> (NNN / 500)
Passed       : N of 12 (NN.N%)
Class average: NN.NN

Subject      Average  Highest  Below 40
python         NN.NN       NN         N
 ...

Remedial classes needed
<Name>: <subject>, <subject>
 ...
```

The details that the exam cell asked for:

- The title line is 69 characters wide, with the title centred and the rest filled with `=` signs. Produce it with one f-string using a fill character and centre alignment.
- The student table lists students in the order of `ranking`. Column widths: Rank 4 (right-aligned) followed by two spaces, Roll No 12, Name 15, Total 7 (right), Average 10 (right, 2 decimals), then two spaces and the result.
- The pass percentage has one decimal place and is produced with the `%` format specifier, not by multiplying by 100 yourself.
- The subject table has columns Subject 10, Average 9 (right, 2 decimals), Highest 9 (right) and Below 40 10 (right). "Below 40" counts the students who scored under 40 in that subject; compute it with a generator expression inside `sum()`.
- The remedial list shows only students who failed at least one subject, in roll-number order, with their failed subjects joined by `", "`.

## What to submit

- `marks_analyser.py`, which runs from top to bottom with `python marks_analyser.py` and prints the full report. It must contain `RAW_MARKS`, the three structures from Part 1, the six functions from Part 2 and `ranking` from Part 3.
- `report.txt`, the program's output, saved with `python marks_analyser.py > report.txt`.
