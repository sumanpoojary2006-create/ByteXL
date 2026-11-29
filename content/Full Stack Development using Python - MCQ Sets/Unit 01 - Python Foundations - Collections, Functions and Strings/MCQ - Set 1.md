# Unit 1: Python Foundations: Collections, Functions and Strings - Set 1

### Full Stack Development using Python - MCQ - 1.1.1

Difficulty: Easy

Topic: List indexing

A canteen app stores the day's orders in arrival order:

```python
orders = [240, 185, 520, 90, 310]
```

Which expression always gives the most recent order, however many orders the list holds?

A. `orders[-1]`

B. `orders[-len(orders)]`

C. `orders[5]`

D. `orders[len(orders)]`

Answer: A

Explanation: Negative indexes count from the end of a list, so index -1 always refers to the last element. Because new orders are appended at the end, the last element is the most recent one, and the expression keeps working as the list grows or shrinks.

### Full Stack Development using Python - MCQ - 1.1.2

Difficulty: Medium

Topic: List slicing for pagination

A results page shows 3 items per page, and `page` starts at 1:

```python
items = ["a", "b", "c", "d", "e", "f", "g", "h"]
size = 3
start = (page - 1) * size
shown = items[start:start + size]
```

What does `shown` hold when `page` is 3?

A. `['g', 'h', None]`

B. `['f', 'g', 'h']`

C. `IndexError`, since index 9 does not exist

D. `['g', 'h']`

Answer: D

Explanation: For page 3 the start index is (3 - 1) * 3 = 6, so the slice is items[6:9]. A slice stops quietly at the end of the list instead of raising an error, so only the two remaining items at indexes 6 and 7 are returned.

### Full Stack Development using Python - MCQ - 1.1.3

Difficulty: Medium

Topic: Aliasing and copying lists

A developer writes:

```python
morning = ["poha", "upma", "tea"]
evening = morning
evening.append("samosa")
```

Afterwards, the morning menu printed on the website also shows samosa. What caused it?

A. `append` copies the item into every list

B. Both names refer to one list object

C. Lists are sorted after each append

D. `evening = morning` makes a shallow copy

Answer: B

Explanation: Assigning a list to a second name does not copy it; both names point to the same list object in memory. Appending through either name changes that single object, so the change is visible through both. Using morning.copy() or morning[:] would create an independent list.

### Full Stack Development using Python - MCQ - 1.1.4

Difficulty: Medium

Topic: Sorting in place

A student writes `marks = marks.sort()` and the next line, `print(max(marks))`, crashes. Which statement explains the crash?

A. `sort()` returns `None`, stored in `marks`

B. `max()` cannot be used on a list that is sorted

C. `sort()` only works on lists of strings

D. `sort()` deletes duplicate values from the list

Answer: A

Explanation: The sort() method rearranges the list in place and returns None. Assigning that return value back to marks replaces the list with None, and max(None) then fails. Calling marks.sort() on its own line, or using sorted(marks), keeps a list.

### Full Stack Development using Python - MCQ - 1.1.5

Difficulty: Easy

Topic: Tuples and immutability

A ticket is stored as `ticket = ("TS09AB1234", "2026-11-21", 250)`. What happens when the code runs `ticket[2] = 500`?

A. The fine changes to 500

B. A new tuple is created and assigned to `ticket`

C. A `TypeError`; the tuple keeps its values

D. The value is appended at the end

Answer: C

Explanation: Tuples are immutable: once created, their elements cannot be replaced, added or removed. Assigning to an index of a tuple therefore raises a TypeError saying the object does not support item assignment, and the original tuple keeps its values.

### Full Stack Development using Python - MCQ - 1.1.6

Difficulty: Medium

Topic: Tuple unpacking

What does this code print?

```python
scores = (78, 91, 64, 88, 72)
first, *middle, last = scores
print(first, middle, last)
```

A. `78 91 72`

B. `78 (91, 64, 88) 72`

C. `78 [91, 64, 88] 72`

D. `ValueError: too many values to unpack`

Answer: C

Explanation: The starred name collects every element not taken by the other names, so first gets 78, last gets 72 and middle gets the three values between them. A starred target always collects into a list, even when the values being unpacked come from a tuple.

### Full Stack Development using Python - MCQ - 1.1.7

Difficulty: Medium

Topic: Set operations

Two event registrations:

```python
coding = {"Aarav", "Diya", "Kiran", "Meera"}
quiz = {"Diya", "Meera", "Sana"}
```

The organisers want students registered for the coding contest but not the quiz. Which expression gives them?

A. `coding - quiz`

B. `coding & quiz`

C. `quiz - coding`

D. `coding | quiz`

Answer: A

Explanation: The difference a - b keeps the elements of a that are not in b. Here that removes Diya and Meera from the coding set and leaves Aarav and Kiran, exactly the students in the coding contest who did not register for the quiz.

### Full Stack Development using Python - MCQ - 1.1.8

Difficulty: Easy

Topic: Creating an empty set

A program starts with `seen = {}` and later calls `seen.add("home")`. It fails with an `AttributeError`. Why?

A. `{}` creates an empty dictionary, not a set

B. Empty sets cannot be changed after they are created

C. Sets cannot hold strings

D. `add` only works on sets of numbers

Answer: A

Explanation: Curly braces with nothing inside create an empty dictionary, because dictionaries used curly braces first. Dictionaries have no add method, hence the AttributeError. An empty set must be created with set().

### Full Stack Development using Python - MCQ - 1.1.9

Difficulty: Medium

Topic: Dictionary lookups

A form handler reads optional data:

```python
student = {"name": "Meera", "cgpa": 8.7}
phone = student.get("phone", "not provided")
```

What is `phone`, and what would `student["phone"]` have done instead?

A. `'not provided'`; square brackets return an empty string

B. `KeyError` in both cases

C. `None`; square brackets return `None` as well

D. `'not provided'`; square brackets raise `KeyError`

Answer: D

Explanation: get() returns the given default when the key is missing, so phone becomes 'not provided'. Square-bracket lookup has no default and raises KeyError for a missing key, which is why get() is used for optional fields.

### Full Stack Development using Python - MCQ - 1.1.10

Difficulty: Medium

Topic: Counting with dictionaries

A developer counts page requests:

```python
hits = {}
for path in ["/home", "/fees", "/home"]:
    hits[path] = hits[path] + 1
```

The loop crashes on the first request. Which change fixes it while keeping the counting logic?

A. Use `hits[path] += 1`

B. Use `hits.get(path, 0) + 1`

C. Use `hits.setdefault(path)` only

D. Start with `hits = []` and append each path

Answer: B

Explanation: The first time a path is seen, it is not yet a key, so hits[path] raises KeyError. hits.get(path, 0) returns 0 for an unseen path, so the first visit stores 1 and every further visit adds one to the stored count.

### Full Stack Development using Python - MCQ - 1.1.11

Difficulty: Hard

Topic: Modifying a dictionary while looping

A developer removes low-stock items:

```python
stock = {"pen": 450, "stapler": 15, "marker": 8}
for item, qty in stock.items():
    if qty < 20:
        del stock[item]
```

What happens?

A. Both low-stock items are removed

B. The loop skips the deletions without error

C. A `RuntimeError` about the dictionary changing size

D. Only the stapler is removed, and the marker is skipped silently

Answer: C

Explanation: Python does not allow a dictionary to change size while it is being iterated, so the first deletion during the loop raises RuntimeError. Looping over a copy such as list(stock.items()), or building a new dictionary of the items to keep, avoids the problem.

### Full Stack Development using Python - MCQ - 1.1.12

Difficulty: Easy

Topic: List comprehensions with filters

Which comprehension builds the list of orders of at least 300 rupees from `orders = [240, 520, 90, 310]`?

A. `[a for a in orders] if a >= 300 else []`

B. `[a for a in orders if a >= 300]`

C. `[a if a >= 300 for a in orders]`

D. `[for a in orders if a >= 300: a]`

Answer: B

Explanation: In a list comprehension, a condition placed after the for clause filters: an element is kept only when the condition is true. The expression on the left, here just a, is what goes into the new list, giving [520, 310].

### Full Stack Development using Python - MCQ - 1.1.13

Difficulty: Hard

Topic: Conditional expressions in comprehensions

A developer wants a label for every order, `"free"` for orders of 300 or more and `"paid"` otherwise, and writes:

```python
labels = [a for a in orders if a >= 300 else "paid"]
```

What is wrong?

A. Nothing; it builds the labels correctly

B. An `if` with `else` must go before the `for`

C. The `else` must be followed by a `for`

D. Comprehensions cannot contain string literals such as `"paid"`

Answer: B

Explanation: An if at the end of a comprehension is a filter and cannot have an else. To choose between two values for every element, the conditional expression goes in the expression position: ["free" if a >= 300 else "paid" for a in orders]. As written, the code is a syntax error.

### Full Stack Development using Python - MCQ - 1.1.14

Difficulty: Easy

Topic: Return values versus printing

```python
def gst(amount):
    print(amount * 0.18)

total = 1000 + gst(1000)
```

The last line raises a `TypeError`. Why?

A. Functions cannot be used inside arithmetic

B. `print` turns the number into a string

C. `gst()` gives back `None`, not 180

D. The multiplication gives a float

Answer: C

Explanation: A function without a return statement returns None. gst() displays 180.0 but hands None back to its caller, so 1000 + None fails. Writing return amount * 0.18 makes the result available for arithmetic.

### Full Stack Development using Python - MCQ - 1.1.15

Difficulty: Hard

Topic: Mutable default arguments

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart

print(add_item("dosa"))
print(add_item("tea"))
```

What is printed on the second line?

A. `['dosa', 'tea']`

B. `['tea', 'dosa']`

C. `TypeError` for a list default

D. `[['dosa'], ['tea']]`

Answer: A

Explanation: A default value is created once, when the def statement runs, and reused by every call that relies on it. Both calls therefore append to the same list, so the second call returns a list holding both items. Defaulting to None and creating a new list inside the function avoids this.

### Full Stack Development using Python - MCQ - 1.1.16

Difficulty: Medium

Topic: Keyword arguments

Given `def order_total(subtotal, gst_rate=0.18, coupon=0)`, which call applies a 100-rupee coupon while keeping the default GST rate?

A. `order_total(1000, gst_rate=None, coupon=100)`

B. `order_total(1000, coupon=100)`

C. `order_total(1000, 100, gst_rate=0.18)`

D. `order_total(1000, 100)`

Answer: B

Explanation: Naming the argument with coupon=100 matches it to the coupon parameter regardless of position, and gst_rate keeps its default of 0.18. A positional second argument would be taken as gst_rate, and positional arguments may not follow keyword arguments.

### Full Stack Development using Python - MCQ - 1.1.17

Difficulty: Medium

Topic: Lambda with sorted

```python
jobs = [{"title": "Analyst", "lpa": 6.0}, {"title": "DevOps", "lpa": 11.0}, {"title": "Backend", "lpa": 9.5}]
```

Which expression lists the jobs from highest to lowest salary?

A. `sorted(jobs, reverse=True)`

B. `sorted(jobs, key=lambda j: j["title"]["lpa"], reverse=True)`

C. `sorted(jobs, key=j["lpa"], reverse=True)`

D. `sorted(jobs, key=lambda j: j["lpa"], reverse=True)`

Answer: D

Explanation: sorted() cannot compare dictionaries directly, so it needs a key function that tells it what to compare. The lambda returns each job's lpa value, and reverse=True puts the largest values first, giving DevOps, Backend, Analyst.

### Full Stack Development using Python - MCQ - 1.1.18

Difficulty: Easy

Topic: Splitting comma-separated input

A form field arrives as `raw = "Python, django ,SQL,  react"`. Which expression produces `['python', 'django', 'sql', 'react']`?

A. `raw.strip().lower().replace(", ", ",").split(",")`

B. `[s.lower() for s in raw.split(",")]`

C. `[s.lower().strip(",") for s in raw.split(" ")]`

D. `[s.strip().lower() for s in raw.split(",")]`

Answer: D

Explanation: split(",") cuts the text only at the commas, leaving stray spaces around each piece. Calling strip() on every piece removes those spaces and lower() makes the skills comparable, so the comprehension yields exactly the four clean names.

### Full Stack Development using Python - MCQ - 1.1.19

Difficulty: Hard

Topic: String immutability

```python
email = "  Meera.Rao@Gmail.com "
email.strip().lower()
print(repr(email))
```

What is printed, and why?

A. `'Meera.Rao@Gmail.com'`, only stripped

B. `'meera.rao@gmail.com'`, since the string is cleaned in place

C. `None`, since the cleaned result was never stored back

D. The original text, spaces and capitals intact

Answer: D

Explanation: Strings are immutable, so strip() and lower() return new strings and never change the original. The cleaned result was not assigned to anything, so email still holds the original value with its spaces and capital letters.

### Full Stack Development using Python - MCQ - 1.1.20

Difficulty: Hard

Topic: f-string format specifiers

Which f-string displays `revenue = 12547890.5` as `12,547,890.50`?

A. `f"{revenue:,.2f}".rstrip("0")`

B. `f"{revenue:,}"`

C. `f"{revenue:,.2f}"`

D. `f"{revenue:.2f:,}"`

Answer: C

Explanation: In a format specifier the comma, which adds thousands separators, comes before the precision. ,.2f therefore groups the digits with commas and shows exactly two decimal places, giving 12,547,890.50.
