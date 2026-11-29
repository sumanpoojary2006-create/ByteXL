# Unit 3: File Handling and Modules - Set 2

### Full Stack Development using Python - MCQ - 3.2.1

Difficulty: Medium

Topic: Exclusive create mode

A script must create `invoice_1042.txt` but must never overwrite an invoice that already exists. Which mode fits?

A. `"a"`

B. `"w"`

C. `"r"`

D. `"x"`

Answer: D

Explanation: Mode "x" is exclusive create: it creates the file when it does not exist and raises FileExistsError when it does. That turns an accidental overwrite into an error instead of silently replacing an existing invoice.

### Full Stack Development using Python - MCQ - 3.2.2

Difficulty: Easy

Topic: write accepts strings

What happens when a script runs `f.write(42)` on a file opened with `"w"`?

A. The file stays empty with no error

B. A `TypeError` is raised

C. `42` is written followed by a newline

D. `42` is written as text

Answer: B

Explanation: write() accepts only strings, so passing an integer raises TypeError: write() argument must be str, not int. Converting with str(42) or an f-string before writing fixes it.

### Full Stack Development using Python - MCQ - 3.2.3

Difficulty: Medium

Topic: Reading large files

A server log is 4 GB. Which way of counting the lines containing `ERROR` uses the least memory?

A. Read it with `json.load(f)`

B. Call `f.readlines()` and filter the list

C. Loop over the file object line by line

D. Call `f.read()` and split the result

Answer: C

Explanation: Looping over an open file reads one line at a time instead of loading the whole file into memory, so even a huge file is processed with very little memory. read() and readlines() both load the entire file first.

### Full Stack Development using Python - MCQ - 3.2.4

Difficulty: Easy

Topic: rstrip on lines

Inside `for line in f:`, which expression removes only the newline at the end of each line, keeping any trailing spaces?

A. `line.rstrip()`

B. `line.replace(" ", "")`

C. `line.strip()`

D. `line.rstrip("\n")`

Answer: D

Explanation: rstrip("\n") removes only newline characters from the right end of the string and leaves every other character alone. strip() and rstrip() with no argument remove all whitespace, including spaces the line may need.

### Full Stack Development using Python - MCQ - 3.2.5

Difficulty: Medium

Topic: writelines

```python
done = ["Pay hostel fee", "Call home"]
with open("done.txt", "w") as f:
    f.writelines(done)
```

What does `done.txt` contain?

A. `['Pay hostel fee', 'Call home']`

B. The two tasks on separate lines

C. `Pay hostel feeCall home` on one line

D. Nothing, as `writelines` needs a file of lists

Answer: C

Explanation: Like write(), writelines() adds no newline characters of its own; it writes each string exactly as given. The two tasks therefore run together on a single line. Adding "\n" to each item puts them on separate lines.

### Full Stack Development using Python - MCQ - 3.2.6

Difficulty: Hard

Topic: Read, change, write back

A to-do program first opens `tasks.txt` with `"w"` and only then tries to read the old tasks from it to remove the completed ones. What does the user find afterwards?

A. A `FileExistsError` on opening

B. The original list, unchanged

C. An empty task list

D. Only the completed tasks

Answer: C

Explanation: Opening with "w" erases the file immediately, before anything is read, so the old tasks are gone by the time the program looks for them. The safe order is to read everything first and only then open the file with "w" to write the new contents.

### Full Stack Development using Python - MCQ - 3.2.7

Difficulty: Medium

Topic: pathlib paths

```python
from pathlib import Path
p = Path("data") / "notes.txt"
print(p.name, p.suffix)
```

What is printed?

A. `notes .txt`

B. `notes.txt .txt`

C. `data/notes.txt txt`

D. `data notes.txt`

Answer: B

Explanation: The / operator joins path parts with the correct separator for the operating system. name is the final part, the file name notes.txt, and suffix is the extension including its dot, .txt.

### Full Stack Development using Python - MCQ - 3.2.8

Difficulty: Hard

Topic: Encodings

A menu file with Telugu text and the ₹ sign is written on one laptop and shows garbled characters when opened on a Windows machine. Which habit prevents this?

A. Call `.strip()` on each line read from the file

B. Store the menu in a `.csv` instead

C. Open text files only in mode `"a"`

D. Pass `encoding="utf-8"` to every `open()`

Answer: D

Explanation: An encoding is the rule for turning characters into bytes. On some Windows systems Python's default is not UTF-8, so text written with one encoding is read with another. Passing encoding="utf-8" explicitly on both write and read uses the same rule everywhere.

### Full Stack Development using Python - MCQ - 3.2.9

Difficulty: Easy

Topic: Why datetime objects

A booking list stores show dates as strings like `"09/12/2026"` and `"23/11/2026"`. Sorting the strings puts 9 December before 23 November. What is the fix?

A. Store the dates as floats

B. Store and sort `datetime` objects

C. Sort the strings in reverse order

D. Add a space before single-digit days

Answer: B

Explanation: Strings compare character by character, so "09" sorts before "23" whatever the month. datetime objects compare by actual time, with the earliest first, so sorting them gives true calendar order.

### Full Stack Development using Python - MCQ - 3.2.10

Difficulty: Easy

Topic: Invalid dates

What does `date(2026, 2, 30)` do?

A. Returns 2 March 2026

B. Raises a `ValueError`

C. Returns `None`

D. Returns 28 February 2026

Answer: B

Explanation: The date class knows the calendar and refuses dates that do not exist. February 2026 has 28 days, so creating day 30 raises ValueError: day is out of range for month. Catching that error is a simple way to reject impossible dates typed into a form.

### Full Stack Development using Python - MCQ - 3.2.11

Difficulty: Medium

Topic: ISO format

A Django API must send a booking time to a React app and read it back unchanged. Which pair of calls fits?

A. `str(dt.hour)` and `datetime.now()`

B. `strftime("%d/%m/%Y")` and `int()`

C. `strftime("%I:%M %p")` and `datetime.strptime()`

D. `isoformat()` and `datetime.fromisoformat()`

Answer: D

Explanation: isoformat() produces the unambiguous international format used by APIs and databases, and fromisoformat() parses it back without a format string. Together they move a datetime through text with nothing lost.

### Full Stack Development using Python - MCQ - 3.2.12

Difficulty: Medium

Topic: Adding durations

```python
due = date(2026, 11, 23) + timedelta(days=14)
print(due.strftime("%d %b %Y"))
```

What is printed?

A. `06 Dec 2026`

B. `07 Dec 2026`

C. `37 Nov 2026`

D. `07 Nov 2026`

Answer: B

Explanation: Adding a timedelta moves the date forward through the real calendar. November has 30 days, so seven days take the date to 30 November and the remaining seven reach 7 December, crossing the month boundary automatically.

### Full Stack Development using Python - MCQ - 3.2.13

Difficulty: Hard

Topic: Comparing date and datetime

A check runs `date(2026, 11, 28) < datetime(2026, 11, 28, 18, 45)`. What happens?

A. `True`, as midnight is earlier

B. `True`, as times are ignored

C. `False`, as the dates are the same

D. A `TypeError`

Answer: D

Explanation: Python will not guess what time of day a plain date stands for, so it refuses to compare a date with a datetime and raises TypeError. Converting one to the other first, for example with .date() on the datetime, makes the comparison possible.

### Full Stack Development using Python - MCQ - 3.2.14

Difficulty: Hard

Topic: Calculating age

```python
def age_on(dob, today):
    return today.year - dob.year
```

For a date of birth of 15 Dec 2004, what does this return on 14 Dec 2026, and what does the correct age logic need?

A. 21; it is already correct

B. 22; it must add 1 after the birthday

C. 21; it must compare only the months

D. 22; it must allow for the birthday

Answer: D

Explanation: Subtracting years gives 22, but the 22nd birthday is the next day, so the true age is 21. The fix compares (month, day) of today with that of the birthday and subtracts one when the birthday has not yet arrived this year.

### Full Stack Development using Python - MCQ - 3.2.15

Difficulty: Medium

Topic: No month unit

A subscription renews "one month later". A developer tries `timedelta(months=1)`. What happens?

A. `TypeError`; there is no months unit

B. It adds 4 weeks

C. It adds the number of days in this month

D. It adds exactly 30 days

Answer: A

Explanation: timedelta has no months argument, because months have different lengths and "one month after 31 January" has no single answer. Passing months raises TypeError, and the code has to decide what a month means for its own rule.

### Full Stack Development using Python - MCQ - 3.2.16

Difficulty: Hard

Topic: Time zones

A Django server runs in UTC, and a show starts at 13:15 UTC. What should a user in India see?

A. 13:15, as servers fix the time

B. 07:45, five and a half hours earlier

C. 13:15 plus one hour

D. 18:45 in their local time

Answer: D

Explanation: India is five and a half hours ahead of UTC. Converting the UTC time to the Asia/Kolkata zone gives 18:45, which is why Django stores times in UTC and converts them to local time for display. Showing the raw UTC value would put every show five and a half hours early.

### Full Stack Development using Python - MCQ - 3.2.17

Difficulty: Easy

Topic: Taking the header off

```python
reader = csv.reader(f)
header = next(reader)
rows = list(reader)
```

The file has a header line and six product lines. What is `len(rows)`?

A. `1`

B. `7`

C. `6`

D. `5`

Answer: C

Explanation: next(reader) consumes the first row, the header, and returns it. list(reader) then collects only the rows that remain, which are the six product lines. The header is therefore never mixed in with the data being processed.

### Full Stack Development using Python - MCQ - 3.2.18

Difficulty: Medium

Topic: DictReader versus reader

The shop adds a `brand` column between `name` and `category` in its product sheet. Which import code keeps working unchanged?

A. Code reading `row[3]` from `csv.reader`

B. Code unpacking `sku, name, category, price, stock = row`

C. Code reading `row["price"]` from `DictReader`

D. Code splitting each line on commas

Answer: C

Explanation: DictReader builds each row as a dictionary keyed by the header names, so row["price"] finds the price wherever its column sits. Code that relies on column positions breaks as soon as a column is inserted.

### Full Stack Development using Python - MCQ - 3.2.19

Difficulty: Medium

Topic: newline argument

On Windows, a CSV written with `csv.writer` shows a blank line between every row when opened in Excel. What fixes it?

A. Call `writerow` with `"\n"` at the end

B. Use `writerows` instead of `writerow`

C. Open the file with `newline=""`

D. Write the file in append mode

Answer: C

Explanation: The csv module handles line endings itself. Opening the file with newline="" stops Python from adding its own translation on top, which is what produces the doubled line endings and the blank rows on Windows.

### Full Stack Development using Python - MCQ - 3.2.20

Difficulty: Easy

Topic: Quoting when writing

`csv.writer` writes the row `["EL-103", "Earphones, Wired", 0]`. What line appears in the file?

A. `"EL-103","Earphones, Wired","0"`

B. `EL-103,"Earphones, Wired",0`

C. `EL-103,Earphones, Wired,0`

D. `EL-103;Earphones, Wired;0`

Answer: B

Explanation: The writer adds quotes only around values that need them, here the name containing a comma, and converts the number to text. Values without commas are left unquoted, so the row stays as compact as possible while still parsing back into three values.

### Full Stack Development using Python - MCQ - 3.2.21

Difficulty: Hard

Topic: Appending with one header

A function appends each order to `daily.csv` with a `DictWriter` and calls `writeheader()` on every call. After three orders, what does the file look like?

A. The header appears three times

B. Only the last order and its header remain

C. The header appears once, at the top

D. The header is replaced each time

Answer: A

Explanation: Append mode adds to the end of the file, so every call writes its header line followed by its order. To get a single header, the function should check whether the file already exists and write the header only when it is new.

### Full Stack Development using Python - MCQ - 3.2.22

Difficulty: Medium

Topic: Skipping bad rows

An import of 10,000 product rows must not stop because a few rows have `N/A` or a blank price. Which approach fits?

A. A `try` around each row's price

B. Use `delimiter=";"` when reading

C. Delete the file if any price is bad

D. Wrap the whole import in one `try`

Answer: A

Explanation: Converting each row's price inside its own try lets the loop catch the ValueError for that row, record its line number and value, and carry on with the next row. One bad value then costs one row, not the whole import.

### Full Stack Development using Python - MCQ - 3.2.23

Difficulty: Easy

Topic: JSON to Python types

`json.loads('{"open": true, "closing_time": null}')` returns a dictionary. What are its two values?

A. `True` and `None`

B. `true` and `null`

C. `1` and `0`

D. `"true"` and `"null"`

Answer: A

Explanation: JSON's lower-case true and null map to Python's True and None when parsed, just as false maps to False. After loads, the result is an ordinary dictionary with ordinary Python values that can be tested with if.

### Full Stack Development using Python - MCQ - 3.2.24

Difficulty: Medium

Topic: Trailing commas

Which string is valid JSON?

A. `'{"name": "Idli",}'`

B. `'{"name": "Idli"}'`

C. `'{"open": True}'`

D. `"{'name': 'Idli'}"`

Answer: B

Explanation: JSON needs double-quoted strings, lower-case true, false and null, and no trailing comma after the last item. Only the first string follows all three rules; the others use a trailing comma, Python's True, or single quotes.

### Full Stack Development using Python - MCQ - 3.2.25

Difficulty: Easy

Topic: load versus loads

A program reads its settings from `settings.json`. Which call parses the open file?

A. `json.load(f)`

B. `json.loads(f)`

C. `json.dump(f)`

D. `json.dumps(f)`

Answer: A

Explanation: The functions without an s, load and dump, work with file objects, while loads and dumps work with strings. json.load(f) reads the open file and returns the Python value it describes.

### Full Stack Development using Python - MCQ - 3.2.26

Difficulty: Medium

Topic: ensure_ascii

`json.dumps({"name": "పెసరట్టు"})` produces `{"name": "\u0c2a..."}`. Which argument keeps the Telugu text readable in the output?

A. `ensure_ascii=True, indent=2`

B. `encoding="utf-8"`

C. `ensure_ascii=False`

D. `sort_keys=True`

Answer: C

Explanation: By default dumps escapes characters outside basic English as \u codes, which is valid JSON but unreadable to people. ensure_ascii=False writes the characters as they are.

### Full Stack Development using Python - MCQ - 3.2.27

Difficulty: Hard

Topic: Nested optional fields

An order from an API may or may not contain a `delivery` object. Which expression returns the partner name, or `"not assigned"` when `delivery` is missing?

A. `(o.get("delivery") or None).get("partner", "not assigned")`

B. `o.get("delivery", {}).get("partner", "not assigned")`

C. `o.get("delivery", "not assigned")["partner"]`

D. `o["delivery"].get("partner", "not assigned")`

Answer: B

Explanation: When delivery is missing, o.get("delivery", {}) returns an empty dictionary, so the second get has something to work on and returns its default. Without the {} default, the first get returns None, and None has no get method.

### Full Stack Development using Python - MCQ - 3.2.28

Difficulty: Medium

Topic: import *

A file defines its own `sqrt()` and later runs `from math import *`. What does `sqrt(16)` call afterwards?

A. `math.sqrt` from the import

B. Both, one after the other

C. Neither; the import raises an error

D. The file's own `sqrt`, defined first

Answer: A

Explanation: from module import * brings in every public name, quietly replacing any name the file already had. The import that follows rebinds sqrt to math's version, which is why this form makes it hard to know where a name came from.

### Full Stack Development using Python - MCQ - 3.2.29

Difficulty: Hard

Topic: The __name__ check

`pricing.py` ends with:

```python
if __name__ == "__main__":
    print("testing")
```

What happens when `python pricing.py` runs, and when another file runs `import pricing`?

A. Prints only when run directly

B. Silent when run directly; prints when imported

C. Silent in both cases

D. Prints in both cases

Answer: A

Explanation: Running a file directly sets its __name__ to "__main__", so the check passes and the test runs. When the file is imported, __name__ is set to the module's name, pricing, so the block is skipped.

### Full Stack Development using Python - MCQ - 3.2.30

Difficulty: Easy

Topic: Virtual environment isolation

A student installs `requests` inside the activated `.venv` of the campus-store project, then opens a new terminal in another project and runs `import requests`. It fails with `ModuleNotFoundError`. Why?

A. Each environment has its own packages

B. pip installs packages only for one day

C. New terminals delete installed packages

D. `requests` must be installed twice per project

Answer: A

Explanation: A virtual environment is a self-contained set of installed packages. requests went into the campus store's environment only, so a different project, or a terminal where that environment is not active, cannot see it. Installing it into the other project's environment fixes the error.
