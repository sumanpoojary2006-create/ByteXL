# Unit 1: Python Foundations: Collections, Functions and Strings - Set 2

### Full Stack Development using Python - MCQ - 1.2.1

Difficulty: Easy

Topic: List indexing errors

A view reads `results[0]` to show the first search result, and sometimes crashes with `IndexError: list index out of range`. What is the most likely cause?

A. Index 0 refers to the last item in a list

B. The list has more than one item

C. The search returned an empty list

D. The list contains a string instead of a number

Answer: C

Explanation: An IndexError means the requested position does not exist. Index 0 is valid for any list with at least one element, so the error appears only when the list is empty, for example when a search finds no matches. Checking the list before indexing avoids the crash.

### Full Stack Development using Python - MCQ - 1.2.2

Difficulty: Medium

Topic: append versus extend

```python
a = ["tea", "coffee"]
a.append(["juice", "lassi"])
print(len(a))
```

What is printed?

A. `5`

B. `4`

C. `3`

D. `2`

Answer: C

Explanation: append() adds its argument as one single element, so the whole list ["juice", "lassi"] becomes the third element of a. The list therefore has three elements; extend() would have added the two drinks separately, giving four.

### Full Stack Development using Python - MCQ - 1.2.3

Difficulty: Hard

Topic: Removing while iterating

```python
orders = [90, 150, 185, 240, 520]
for amount in orders:
    if amount < 200:
        orders.remove(amount)
print(orders)
```

The intention was to remove every order below 200. What is printed?

A. `[90, 150, 185, 240, 520]`

B. `[150, 240, 520]`

C. `[150, 185, 240, 520]`

D. `[240, 520]`

Answer: B

Explanation: The loop tracks its position by index. Removing 90 shifts 150 into position 0, and the loop moves on to position 1, which now holds 185, so 150 is never checked. 185 is removed next, leaving 150, 240 and 520. Building a new list of values to keep avoids the skip.

### Full Stack Development using Python - MCQ - 1.2.4

Difficulty: Easy

Topic: enumerate and zip

Two lists line up position by position: `items = ["idli", "vada"]` and `prices = [40, 30]`. Which loop prints each item next to its price?

A. `for item, price in zip(items, prices):`

B. `for item, price in dict(items, prices):`

C. `for item, price in items, prices:`

D. `for item, price in enumerate(items, prices):`

Answer: A

Explanation: zip() walks through several lists together and produces one tuple per position, here ("idli", 40) and ("vada", 30). Unpacking each tuple into item and price gives the matching pair on every pass of the loop.

### Full Stack Development using Python - MCQ - 1.2.5

Difficulty: Medium

Topic: Nested lists

```python
menu = [["masala dosa", "breakfast", 60], ["veg biryani", "lunch", 120]]
```

Which expression gives the price of veg biryani?

A. `menu[1][2]`

B. `menu[2][1]`

C. `menu[1, 2]`

D. `menu["veg biryani"][2]`

Answer: A

Explanation: With a list of lists, the first index chooses the inner list (row) and the second chooses the element inside it (column). Veg biryani is the row at index 1, and its price is at position 2 of that row.

### Full Stack Development using Python - MCQ - 1.2.6

Difficulty: Medium

Topic: sort versus sorted

A page shows orders in arrival order, and a side panel shows the three largest. Which code keeps the arrival order intact for the main page?

A. `top = orders.copy().sort(reverse=True)[:3]`

B. `orders.sort(reverse=True); top = orders[:3]`

C. `top = orders.reverse()[:3]`

D. `top = sorted(orders, reverse=True)[:3]`

Answer: D

Explanation: sorted() returns a new sorted list and leaves the original untouched, so orders keeps its arrival order while top holds the three largest values. sort() and reverse() rearrange the original list in place and return None.

### Full Stack Development using Python - MCQ - 1.2.7

Difficulty: Easy

Topic: One-element tuples

A function must receive a tuple holding one fine amount. Which value is a tuple?

A. `(250)`

B. `[250]`

C. `(250,)`

D. `tuple(250)`

Answer: C

Explanation: What makes a tuple is the comma, not the parentheses. (250) is just the integer 250 in grouping parentheses, while (250,) has the trailing comma and is a one-element tuple. tuple(250) fails because an integer is not iterable.

### Full Stack Development using Python - MCQ - 1.2.8

Difficulty: Medium

Topic: Returning several values

```python
def fare_summary(fares):
    return min(fares), max(fares), sum(fares) / len(fares)

result = fare_summary([35, 45, 35, 60, 45])
```

What is `result`?

A. A tuple of three values

B. A list holding the three values in order

C. Only the minimum, 35

D. A `SyntaxError`, since `return` takes one value

Answer: A

Explanation: Values separated by commas form a tuple, so the return statement returns a single tuple object holding the minimum, maximum and average. The caller can keep it as one tuple or unpack it into three names.

### Full Stack Development using Python - MCQ - 1.2.9

Difficulty: Hard

Topic: Tuples as dictionary keys

A booking system stores booked seats as `booked[(screen, row, seat)] = user`. A teammate proposes switching the keys to lists such as `[1, "F", 12]`. What will happen?

A. Each list key is turned into a tuple automatically

B. Lookups work, but new keys cannot be added

C. `TypeError`, because lists are unhashable

D. It works the same, just a little more slowly

Answer: C

Explanation: Dictionary keys must be hashable, which in practice means immutable. Tuples of numbers and strings are hashable, but lists can change, so Python refuses them as keys with a TypeError saying the type is unhashable.

### Full Stack Development using Python - MCQ - 1.2.10

Difficulty: Easy

Topic: Deduplication with sets

`signups = ["Aarav", "Diya", "Aarav", "Meera", "Diya"]`. Which expression gives the number of distinct students?

A. `len(sorted(signups))`

B. `len(signups)`

C. `len(set(signups))`

D. `len(signups) - 1`

Answer: C

Explanation: Converting the list to a set keeps each value only once, because a set cannot contain duplicates. The set holds Aarav, Diya and Meera, so its length, 3, is the number of distinct students.

### Full Stack Development using Python - MCQ - 1.2.11

Difficulty: Medium

Topic: Membership testing speed

Every request to a website checks whether the username is in a collection of 2 million blocked accounts. Which choice keeps the check fast as the collection grows?

A. Store the blocked usernames in a set

B. Store them in a sorted list

C. Store them in one long comma-separated string

D. Store them in a tuple, which is immutable

Answer: A

Explanation: A set finds an element by computing its hash and going almost directly to where it would be stored, so a lookup takes about the same time whatever the size. Checking a list or tuple compares elements one by one, which grows slower as the collection grows.

### Full Stack Development using Python - MCQ - 1.2.12

Difficulty: Medium

Topic: discard versus remove

When a user unticks a tag, the code must make sure the tag is not in the set `tags`, whether or not it was there. Which call fits?

A. `tags.remove(tag)`

B. `tags = tags.remove(tag)`

C. `tags.remove(tag) if tags else None`

D. `tags.discard(tag)`

Answer: D

Explanation: discard() removes the element if it is present and silently does nothing if it is not, which matches 'make sure it is not there'. remove() raises KeyError for a missing element, pop() takes no argument on a set, and sets do not support indexing with del.

### Full Stack Development using Python - MCQ - 1.2.13

Difficulty: Hard

Topic: Subset checks for permissions

```python
required = {"view_reports", "export_csv"}
intern = {"view_dashboard", "view_reports"}
```

The page must be denied and the error message must name the missing permission. Which pair of expressions does both?

A. `required <= intern` and `required - intern`

B. `required.issubset(intern)` and `intern - required`

C. `required & intern` and `intern - required`

D. `required in intern` and `required ^ intern`

Answer: A

Explanation: required <= intern is True only if every required permission is held, so it is False here and access is denied. required - intern then gives the required permissions the intern lacks, {"export_csv"}, which is exactly what the error message should name.

### Full Stack Development using Python - MCQ - 1.2.14

Difficulty: Easy

Topic: Set ordering

A student prints a set of city names twice, on two different runs of the program, and sees the cities in different orders. What explains it?

A. Python sorts sets alphabetically only on the first run

B. Sets do not keep any fixed order

C. The set lost and regained elements

D. The program has a bug in how the set was created

Answer: B

Explanation: A set has no defined order. Python displays its elements in whatever internal order it is using, and for strings that order can change between runs. When a stable order matters, sort the elements first, for example with sorted(cities).

### Full Stack Development using Python - MCQ - 1.2.15

Difficulty: Easy

Topic: Dictionary update

```python
profile = {"name": "Meera", "city": "Hyderabad", "theme": "light"}
profile.update({"city": "Bengaluru", "language": "Telugu"})
```

What does `profile` hold afterwards?

A. Only the two keys that were passed to update()

B. Four keys, with city changed to Bengaluru

C. Five keys, keeping both the old and the new city values

D. Three keys; language is ignored

Answer: B

Explanation: update() merges the other dictionary in: existing keys are overwritten and new keys are added. city is replaced by Bengaluru, language is added, and name and theme are kept, giving four keys in total.

### Full Stack Development using Python - MCQ - 1.2.16

Difficulty: Easy

Topic: in on dictionaries

`student = {"name": "Meera", "cgpa": 8.7}`. What does `8.7 in student` evaluate to?

A. `KeyError`

B. `True`

C. `None`

D. `False`

Answer: D

Explanation: The in operator on a dictionary checks keys only. The keys are "name" and "cgpa", and 8.7 is a value, not a key, so the expression is False. Checking values requires 8.7 in student.values().

### Full Stack Development using Python - MCQ - 1.2.17

Difficulty: Hard

Topic: Grouping with setdefault

```python
by_area = {}
for area, order_id in [("Ameerpet", 1), ("Kukatpally", 2), ("Ameerpet", 3)]:
    by_area.setdefault(area, []).append(order_id)
print(by_area)
```

What is printed?

A. `{'Ameerpet': [1, 3], 'Kukatpally': [2]}`

B. `{'Ameerpet': [1], 'Kukatpally': [2], 'Ameerpet': [3]}`

C. `{'Ameerpet': [3], 'Kukatpally': [2]}`

D. `{'Ameerpet': [[1], [3]], 'Kukatpally': [[2]]}`

Answer: A

Explanation: setdefault() returns the existing list for a key or, the first time a key is seen, inserts an empty list and returns it. Appending to that returned list collects every order of an area in one list, so Ameerpet gathers both 1 and 3.

### Full Stack Development using Python - MCQ - 1.2.18

Difficulty: Medium

Topic: Lookup tables from lists

A program searches a list of 50,000 student records for a roll number on every request. What change makes each lookup fast?

A. Loop over the list with enumerate to track positions

B. Build a dictionary keyed by roll number once

C. Convert each record to a tuple so comparisons are faster

D. Sort the list before every search

Answer: B

Explanation: Looking up a key in a dictionary takes about the same time regardless of its size, while searching a list checks records one by one. Building a dictionary that maps each roll number to its record once turns every following search into a single lookup.

### Full Stack Development using Python - MCQ - 1.2.19

Difficulty: Medium

Topic: Dictionary comprehensions

```python
users = [{"id": 101, "name": "meera"}, {"id": 102, "name": "kiran"}]
```

Which expression builds `{101: 'meera', 102: 'kiran'}`?

A. `{u["id"], u["name"] for u in users}`

B. `[u["id"]: u["name"] for u in users]`

C. `dict(u["id"], u["name"] for u in users)`

D. `{u["id"]: u["name"] for u in users}`

Answer: D

Explanation: A dictionary comprehension uses curly braces with a key: value pair as its expression. For each user, the id becomes the key and the name the value. Curly braces with a comma-separated pair would instead build a set of tuples or fail.

### Full Stack Development using Python - MCQ - 1.2.20

Difficulty: Hard

Topic: Nested comprehensions

```python
orders = [["idli", "vada"], ["dosa"], ["poha", "tea"]]
items = [item for order in orders for item in order]
```

What is `items`?

A. `['idli', 'dosa', 'poha', 'vada', 'tea']`

B. `[['idli', 'vada'], ['dosa'], ['poha', 'tea']]`

C. `NameError`, since `item` is used before `order`

D. `['idli', 'vada', 'dosa', 'poha', 'tea']`

Answer: D

Explanation: Several for clauses in a comprehension run in the same order as nested loops written out, outermost first: for each order, for each item in that order, keep the item. The result is one flat list in the original order.

### Full Stack Development using Python - MCQ - 1.2.21

Difficulty: Medium

Topic: Generator expressions with sum

Which line adds up the orders of 300 rupees or more without building a temporary list?

A. `sum(a >= 300 for a in orders)`

B. `sum(orders if orders >= 300)`

C. `sum([a for a in orders if a >= 300])`

D. `sum(a for a in orders if a >= 300)`

Answer: D

Explanation: Without square brackets, the expression is a generator expression: it produces the matching values one at a time and passes them straight to sum(), so no list is built in memory. The bracketed version gives the same total but creates a list first.

### Full Stack Development using Python - MCQ - 1.2.22

Difficulty: Easy

Topic: Positional and keyword argument order

Which call to `def line_total(price, qty)` is a syntax error?

A. `line_total(price=349, 3)`

B. `line_total(349, qty=3)`

C. `line_total(qty=3, price=349)`

D. `line_total(price=349, qty=3)`

Answer: A

Explanation: Positional arguments must come before keyword arguments in a call. Once price is given by name, the plain value 3 that follows cannot be matched by position, so Python rejects the call with a SyntaxError before running anything.

### Full Stack Development using Python - MCQ - 1.2.23

Difficulty: Medium

Topic: Local scope

```python
def compute_discount(amount):
    discount = amount * 0.1
    return amount - discount

print(compute_discount(800))
print(discount)
```

What happens on the last line?

A. It prints `720.0`, the returned value

B. `NameError` is raised

C. It prints `None`

D. It prints `80.0`, the last discount

Answer: B

Explanation: Names created inside a function body are local: they exist only while the function runs. After compute_discount returns, discount no longer exists, so referring to it at the top level raises NameError.

### Full Stack Development using Python - MCQ - 1.2.24

Difficulty: Easy

Topic: Lambda restrictions

Which of these is a valid lambda?

A. `lambda lpa: "high" if lpa >= 9 else "standard"`

B. `lambda lpa: x = lpa * 2`

C. `lambda lpa: if lpa >= 9: "high" else: "standard"`

D. `lambda lpa: return lpa * 2`

Answer: A

Explanation: A lambda's body must be a single expression. A conditional expression, a if condition else b, is an expression that produces a value, so it is allowed. Statements such as if blocks, return and assignments are not.

### Full Stack Development using Python - MCQ - 1.2.25

Difficulty: Medium

Topic: map and filter

```python
pincodes = ["500081", "5000", "abc123", "560001"]
valid = list(filter(lambda p: len(p) == 6 and p.isdigit(), pincodes))
```

How many PIN codes are in `valid`?

A. `4`

B. `2`

C. `3`

D. `1`

Answer: B

Explanation: filter() keeps the elements for which the function returns True. Only "500081" and "560001" are exactly six characters long and made entirely of digits; "abc123" has six characters but includes letters, and "5000" is too short.

### Full Stack Development using Python - MCQ - 1.2.26

Difficulty: Hard

Topic: Sorting by several fields

```python
applicants = [("Meera", 8.7), ("Arjun", 9.1), ("Kiran", 8.7), ("Sana", 9.1)]
```

Which key sorts by CGPA from highest to lowest, with ties broken alphabetically by name?

A. `key=lambda a: (-a[1], -a[0])`

B. `key=lambda a: (a[0], -a[1])`

C. `key=lambda a: (a[1], a[0]), reverse=True`

D. `key=lambda a: (-a[1], a[0])`

Answer: D

Explanation: Tuples compare element by element, so the CGPA decides first and the name breaks ties. Negating the CGPA puts higher values first while the names still sort A to Z. Using reverse=True instead would reverse both fields, putting names Z to A within a tie.

### Full Stack Development using Python - MCQ - 1.2.27

Difficulty: Medium

Topic: Splitting with maxsplit

A header line arrives as `header = "Date: Mon, 23 Nov 2026 10:15:00"`. Which code separates the header name from its full value?

A. `name, value = header.partition(":")`

B. `name, value = header.split(":")`

C. `name, value = header.split(":", 1)`

D. `name, value = header.split(":", maxsplit=2)`

Answer: C

Explanation: The value contains more colons in the time, so splitting at every colon gives too many pieces to unpack. maxsplit=1 cuts only at the first colon, giving exactly the name and the rest of the line; value.strip() then removes the leading space.

### Full Stack Development using Python - MCQ - 1.2.28

Difficulty: Medium

Topic: join with non-strings

```python
ids = [101, 102, 103]
print(",".join(ids))
```

This raises a `TypeError`. Which fix produces `101,102,103`?

A. `str(ids).join(",")`

B. `",".join(list(ids))`

C. `",".join(map(str, ids))`

D. `",".join(str(ids)[1:-1])`

Answer: C

Explanation: join() accepts only strings and does not convert numbers. map(str, ids) converts each integer to its text form first, and join() then places a comma between them, giving the single string 101,102,103 with no brackets or spaces.

### Full Stack Development using Python - MCQ - 1.2.29

Difficulty: Hard

Topic: Building a URL slug

```python
title = "  Top 10 Python Tips  "
slug = "-".join(title.lower().split())
```

What is `slug`?

A. `'top 10 python tips'`

B. `'top-10-python-tips'`

C. `'--top-10-python-tips--'`

D. `'Top-10-Python-Tips'`

Answer: B

Explanation: lower() makes the text lower case, and split() with no argument splits on runs of whitespace while ignoring spaces at both ends, giving the four words. Joining them with hyphens produces a clean, URL-friendly slug.

### Full Stack Development using Python - MCQ - 1.2.30

Difficulty: Hard

Topic: f-string percentages and alignment

`pass_rate = 47 / 60`. Which f-string shows `Pass rate: 78.3%`?

A. `f"Pass rate: {pass_rate:%.1}"`

B. `f"Pass rate: {pass_rate:.1%}"`

C. `f"Pass rate: {pass_rate * 100:.1%}"`

D. `f"Pass rate: {pass_rate:.1f}%"`

Answer: B

Explanation: The % format type multiplies the value by 100 and adds a percent sign, and .1 sets one decimal place, so 0.7833 becomes 78.3%. Multiplying by 100 first would display a value a hundred times too large.
