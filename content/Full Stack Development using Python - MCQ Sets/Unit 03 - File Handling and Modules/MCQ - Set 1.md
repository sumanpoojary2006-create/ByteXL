# Unit 3: File Handling and Modules - Set 1

### Full Stack Development using Python - MCQ - 3.1.1

Difficulty: Easy

Topic: Write versus append mode

A hostel app saves each new complaint with `open("complaints.txt", "w")`. Every morning the warden finds only the last complaint from the previous day. What is the cause?

A. Text files can hold only one line by default

B. `"w"` erases the file on each open

C. `"w"` writes only the first line of each call

D. The file is not closed between complaints

Answer: B

Explanation: Opening an existing file in "w" mode erases its contents immediately, before anything is written, so each save replaced all the previous complaints. Opening it with "a" adds each complaint to the end and keeps what is already there.

### Full Stack Development using Python - MCQ - 3.1.2

Difficulty: Easy

Topic: write and newlines

```python
with open("tasks.txt", "w") as f:
    f.write("Pay hostel fee")
    f.write("Book bus ticket")
```

How many lines does `tasks.txt` contain?

A. Three, counting the final break

B. One

C. Zero, as nothing was saved

D. Two

Answer: B

Explanation: write() adds no line break of its own. Without a \n at the end of each string, both tasks are written one after the other on a single line, "Pay hostel feeBook bus ticket". Ending each string with \n puts each task on its own line.

### Full Stack Development using Python - MCQ - 3.1.3

Difficulty: Medium

Topic: readlines versus splitlines

`tasks.txt` holds three lines, the last one being `Pay hostel fee`. A check `"Pay hostel fee" in f.readlines()` returns `False`. Which change makes it `True`?

A. Use `f.read().split(" ")`

B. Use `f.readline()` instead

C. Open the file with mode `"a"`

D. Use `f.read().splitlines()`

Answer: D

Explanation: readlines() keeps the newline at the end of every line, so the list contains "Pay hostel fee\n", which does not equal the text being searched for. read().splitlines() returns the lines without their newline characters, so the membership test matches.

### Full Stack Development using Python - MCQ - 3.1.4

Difficulty: Hard

Topic: File position

```python
with open("tasks.txt") as f:
    first = f.readline()
    rest = f.read()
    again = f.read()
```

`tasks.txt` has three lines. What does `again` hold?

A. The last line only

B. The second line only

C. An empty string

D. All three lines again

Answer: C

Explanation: A file object keeps a position that moves forward with each read. readline() takes the first line and read() takes everything left, so the position is at the end of the file and the next read() returns an empty string. Reopening the file reads it from the start.

### Full Stack Development using Python - MCQ - 3.1.5

Difficulty: Medium

Topic: The with statement

A script writes to a log inside a `with open(...) as f:` block, and an exception is raised halfway through the block. What happens to the file?

A. It is closed only if the block finishes

B. It is closed anyway

C. It stays open until the program ends

D. Its contents are deleted by the error

Answer: B

Explanation: The with statement closes the file automatically when the indented block ends, whether the block finished normally or was interrupted by an exception. That guarantee is why file code is almost always written with with.

### Full Stack Development using Python - MCQ - 3.1.6

Difficulty: Medium

Topic: Relative paths

`report.py` and `data.csv` sit in the same project folder. Running `python report.py` from inside that folder works, but running `python project/report.py` from the parent folder raises `FileNotFoundError`. What explains it?

A. The script runs slower from another folder

B. The file was locked by the first run

C. Paths resolve from the working directory

D. Python looks only in the standard library

Answer: C

Explanation: A name such as "data.csv" is a relative path, which Python resolves from the current working directory, the folder the program was started from. Started from the parent folder, Python looks for data.csv there and does not find it.

### Full Stack Development using Python - MCQ - 3.1.7

Difficulty: Easy

Topic: Missing files as empty data

A notes app loads `notes.txt` at start-up, and the file does not exist on a brand-new install. Which approach lets the app start with an empty list?

A. Catch `ValueError` and use `[]`

B. Catch `FileNotFoundError` and use `[]`

C. Open the file with mode `"r"` twice

D. Open with `"w"` and then read the old notes

Answer: B

Explanation: Opening a missing file in read mode raises FileNotFoundError. Catching exactly that exception and setting the notes to an empty list handles a first run as "no data yet" instead of a crash, while other errors remain visible.

### Full Stack Development using Python - MCQ - 3.1.8

Difficulty: Medium

Topic: strftime codes

Which format string displays `datetime(2026, 11, 28, 18, 45)` as `28 Nov 2026, 06:45 PM`?

A. `"%m %b %Y, %I:%M %p"`

B. `"%d %b %y, %I:%M %p"`

C. `"%d %b %Y, %I:%M %p"`

D. `"%d %B %Y, %H:%M %p"`

Answer: C

Explanation: %d gives the two-digit day, %b the short month name, %Y the four-digit year, %I the hour on a 12-hour clock, %M the minutes and %p the AM or PM marker. Together they produce 28 Nov 2026, 06:45 PM.

### Full Stack Development using Python - MCQ - 3.1.9

Difficulty: Medium

Topic: strptime for validation

A form expects dates as `dd/mm/yyyy`. Which inputs does `datetime.strptime(raw, "%d/%m/%Y")` accept?

`"15/08/2004"`, `"2004-08-15"`, `"31/02/2004"`

A. `"15/08/2004"` and `"2004-08-15"`

B. All three

C. `"15/08/2004"` and `"31/02/2004"`

D. Only `"15/08/2004"`

Answer: D

Explanation: The text must match the format exactly, so "2004-08-15" fails on its separators and order. "31/02/2004" has the right layout, but 31 February does not exist, so the calendar check rejects it with a ValueError as well.

### Full Stack Development using Python - MCQ - 3.1.10

Difficulty: Hard

Topic: timedelta seconds

```python
gap = datetime(2026, 11, 28, 18, 45) - datetime(2026, 11, 23, 9, 30)
```

A developer computes the gap in hours as `gap.seconds / 3600` and gets `9.25`. What is wrong?

A. `.seconds` counts milliseconds, not seconds

B. The subtraction should be in the other order

C. Datetimes cannot be subtracted directly

D. `.seconds` excludes the whole days

Answer: D

Explanation: A timedelta stores whole days and leftover seconds separately. The gap is 5 days and 9 hours 15 minutes, and .seconds is only the leftover part. gap.total_seconds() / 3600 gives the full 129.25 hours.

### Full Stack Development using Python - MCQ - 3.1.11

Difficulty: Hard

Topic: Boundary of a time window

```python
def can_cancel_free(booked_at, now):
    return now - booked_at <= timedelta(hours=24)
```

Booking time is 23 Nov 09:30. For which `now` values does this return `True`?

24 Nov 09:30 and 24 Nov 09:31

A. Both of them, as both fall on 24 Nov

B. Only 24 Nov 09:30

C. Neither of them

D. Only 24 Nov 09:31

Answer: B

Explanation: At 24 Nov 09:30 the gap is exactly 24 hours, and the rule uses <=, so exactly 24 hours is still allowed. At 09:31 the gap is one minute longer than 24 hours, so the comparison is False.

### Full Stack Development using Python - MCQ - 3.1.12

Difficulty: Easy

Topic: Reading CSV correctly

A product CSV has the row `EL-103,"Earphones, Wired",Audio,549,0`. Splitting the line with `split(",")` gives six pieces. Which tool reads it as five values?

A. `csv.reader`

B. `json.loads(line)`

C. `line.split(", ")`

D. `line.strip().split(",")`

Answer: A

Explanation: In CSV, a value containing a comma is wrapped in double quotes. split() knows nothing about quoting and cuts inside the name, while csv.reader understands the quoting rules and returns the five values with the comma kept inside the name.

### Full Stack Development using Python - MCQ - 3.1.13

Difficulty: Medium

Topic: CSV values are text

```python
for row in csv.DictReader(f):
    total += row["price"] * row["stock"]
```

This raises a `TypeError`. Why?

A. Every value read from a CSV is a string

B. CSV files cannot hold numeric columns

C. The header row is included as data

D. `DictReader` returns lists, not dictionaries

Answer: A

Explanation: CSV has no notion of types, so DictReader gives every value back as text. Multiplying two strings is not allowed, hence the TypeError. Converting with int(row["price"]) and int(row["stock"]) first fixes it.

### Full Stack Development using Python - MCQ - 3.1.14

Difficulty: Hard

Topic: DictWriter and unknown keys

A `csv.DictWriter` is created with `fieldnames=["order_id", "qty"]`. A row dictionary also contains a `"coupon"` key. What happens on `writerow`?

A. The coupon value is written under `qty`

B. A new `coupon` column is added at the end

C. The coupon is quietly left out of the file

D. A `ValueError` naming the extra field

Answer: D

Explanation: DictWriter refuses to drop data silently: a key that is not in fieldnames raises ValueError saying the dict contains fields not in fieldnames. Passing extrasaction="ignore" makes it skip unknown keys when that is genuinely wanted.

### Full Stack Development using Python - MCQ - 3.1.15

Difficulty: Medium

Topic: JSON syntax

A React app sends this request body, and the Python API rejects it with `JSONDecodeError`:

```text
{'name': 'Idli', 'price': 60}
```

What is wrong with it?

A. JSON keys must be in upper case

B. JSON objects cannot hold numbers

C. JSON requires double quotes

D. JSON numbers must be quoted

Answer: C

Explanation: JSON strings, including object keys, must use double quotes. Single quotes are valid in a Python dictionary but not in JSON, so the parser stops at the first key. {"name": "Idli", "price": 60} parses correctly.

### Full Stack Development using Python - MCQ - 3.1.16

Difficulty: Hard

Topic: JSON round trips

```python
order = {"items": [("Idli", 2)], "paid": True, "coupon": None}
back = json.loads(json.dumps(order))
print(back == order)
```

What is printed, and why?

A. `False`; the tuple becomes a list

B. `True`, as JSON keeps every Python type

C. `False`, as `None` comes back as `"null"`

D. `False`, as `True` comes back as `"true"`

Answer: A

Explanation: JSON has no tuple type, so dumps writes the tuple as an array and loads reads it back as a list. True and None round-trip correctly through true and null, but a list never equals a tuple, so the comparison is False.

### Full Stack Development using Python - MCQ - 3.1.17

Difficulty: Medium

Topic: Serialising datetimes

An API view runs `json.dumps({"time": datetime(2026, 11, 28, 18, 45)})` and gets `TypeError: Object of type datetime is not JSON serializable`. Which fix keeps the time usable on the other side?

A. Wrap the datetime in a list before dumping it

B. Send `str(time.hour)` only

C. Send `time.isoformat()`, then parse it back

D. Pass `indent=2` to `json.dumps`

Answer: C

Explanation: JSON can hold only strings, numbers, booleans, null, lists and objects. Converting the datetime to an ISO-format string with isoformat() makes it serialisable, and datetime.fromisoformat() turns it back into a datetime on the receiving side.

### Full Stack Development using Python - MCQ - 3.1.18

Difficulty: Easy

Topic: Import runs the module

`pricing.py` ends with `print("testing:", with_gst(100))`. Another script does `from pricing import with_gst`. What happens when that script runs?

A. The test line prints during the import

B. The test line is skipped, as only `with_gst` was imported

C. An `ImportError`, as the module has a print

D. The test line runs only on a second import

Answer: A

Explanation: The first time a module is imported, Python runs the whole file from top to bottom, including any top-level statements. Importing one name still runs the entire module, so the stray test output appears. Putting it under if __name__ == "__main__": prevents this.

### Full Stack Development using Python - MCQ - 3.1.19

Difficulty: Medium

Topic: Shadowing standard modules

A student saves a practice file as `random.py` in the project folder. Now `import random` followed by `random.choice(menu)` fails with `AttributeError: module 'random' has no attribute 'choice'`. Why?

A. `import random` needs `from random import *`

B. `choice` was removed from recent Python versions

C. `random` is not part of the standard library

D. The project's `random.py` is found first

Answer: D

Explanation: Python searches the folder of the script being run before the standard library. A file named random.py there is imported instead of the real module, and the student's file has no choice function. Renaming the file fixes it.

### Full Stack Development using Python - MCQ - 3.1.20

Difficulty: Easy

Topic: Recreating an environment

A teammate clones a Django project that includes `requirements.txt`. After creating and activating a fresh `.venv`, which command installs exactly the listed versions?

A. `pip install -r requirements.txt`

B. `pip freeze > requirements.txt`

C. `python -m venv .venv requirements.txt`

D. `pip install requirements.txt`

Answer: A

Explanation: pip install -r reads the requirements file and installs every package it lists at the pinned versions. pip freeze writes the current environment's packages out to a file, which is the opposite direction.
