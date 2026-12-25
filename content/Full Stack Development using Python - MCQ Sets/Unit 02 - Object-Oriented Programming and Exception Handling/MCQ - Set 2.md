# Unit 2: Object-Oriented Programming and Exception Handling - Set 2

### Full Stack Development using Python - MCQ - 2.2.1

Difficulty: Easy

Topic: Instance attributes

```python
class Book:
    pass

b1 = Book(); b1.copies = 3
b2 = Book(); b2.copies = 1
b1.copies -= 1
print(b1.copies, b2.copies)
```

What is printed?

A. `2 0`

B. `2 1`

C. `3 1`

D. `1 1`

Answer: B

Explanation: Attributes assigned on an object belong to that object alone. Decreasing b1.copies changes only b1, so b1 now has 2 copies while b2 keeps its own value of 1. The data travels with each object rather than being shared between them.

### Full Stack Development using Python - MCQ - 2.2.2

Difficulty: Easy

Topic: Typos in attribute names

A developer switches a book record from a dictionary to a `Book` object. Code that read `book["auther"]` now reads `b.auther` by mistake. What happens when that line runs?

A. It returns `None`, as the dictionary did

B. An `AttributeError` is raised

C. It quietly creates an empty `auther` attribute

D. It returns the value of the closest attribute

Answer: B

Explanation: Accessing an attribute that was never set raises AttributeError, with a message naming the attribute that does not exist. Unlike a dictionary, an object never turns a misspelt name into a silent new entry. The typo is caught at the exact line that uses it, rather than producing a missing value somewhere further on.

### Full Stack Development using Python - MCQ - 2.2.3

Difficulty: Medium

Topic: Calling methods through the class

With `b1 = Book()`, which call is exactly equivalent to `b1.describe()`?

A. `Book.describe()`

B. `describe(b1)`

C. `Book.describe(b1)`

D. `b1.describe(self=b1)`

Answer: C

Explanation: Calling a method through an object is shorthand: Python finds describe on the class and passes the object as the first argument. b1.describe() therefore becomes Book.describe(b1), with self set to b1.

### Full Stack Development using Python - MCQ - 2.2.4

Difficulty: Medium

Topic: vars and attribute storage

```python
class Book:
    loan_days = 14

b = Book()
b.title = "The Guide"
print(vars(b))
```

What is printed?

A. `{'loan_days': 14, 'title': 'The Guide'}`

B. `{'loan_days': 14}`

C. `{'title': 'The Guide'}`

D. `{}`

Answer: C

Explanation: vars() shows only the attributes stored on the object itself. title was assigned on b, but loan_days lives on the class and is merely found through lookup, so it does not appear in the object's own attributes.

### Full Stack Development using Python - MCQ - 2.2.5

Difficulty: Easy

Topic: Filtering a list of objects

`catalogue` is a list of `Book` objects, each with `title` and `copies`. Which expression lists the titles of books that have copies available?

A. `[title for b in catalogue if copies > 0]`

B. `catalogue.title if catalogue.copies > 0`

C. `[b["title"] for b in catalogue if b["copies"] > 0]`

D. `[b.title for b in catalogue if b.copies > 0]`

Answer: D

Explanation: Objects in a list are filtered exactly like any other values. The comprehension takes each book, checks its copies attribute with a dot, and keeps its title attribute. Objects are read with dots, not with square-bracket keys.

### Full Stack Development using Python - MCQ - 2.2.6

Difficulty: Medium

Topic: Class attributes for shared constants

In a `FoodOrder` class, which value belongs in the class body rather than in `__init__`?

A. This order's current status, such as placed or preparing

B. The list of stages every order passes through

C. The list of items in this order

D. The name of the customer who placed it

Answer: B

Explanation: A class attribute is shared by all objects, so it suits values that are the same for every instance and do not change, such as the fixed sequence of stages. Items, status and customer differ from order to order and belong on each object.

### Full Stack Development using Python - MCQ - 2.2.7

Difficulty: Easy

Topic: __init__ arguments

```python
class FoodOrder:
    def __init__(self, customer, restaurant):
        self.customer = customer
        self.restaurant = restaurant

o = FoodOrder("Meera", "Chutneys")
```

Which statement correctly describes what this line does?

A. `self` is set to the string `"Meera"`

B. `__init__` creates and returns the new object

C. `__init__` must be called separately after creation

D. The object is created, then `__init__` fills it

Answer: D

Explanation: Calling the class first creates a new, empty object, then calls __init__ with that object as self and the given arguments. __init__ fills in the attributes, and the class call returns the object, which is assigned to o.

### Full Stack Development using Python - MCQ - 2.2.8

Difficulty: Medium

Topic: Each object gets its own list

```python
class FoodOrder:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

a = FoodOrder("Meera"); b = FoodOrder("Kiran")
a.items.append("biryani")
print(b.items)
```

What is printed, and why?

A. `None`, because `items` is a class attribute

B. `AttributeError`, because only `a` has items

C. `['biryani']`, because the list is shared

D. `[]`; each order got its own list

Answer: D

Explanation: __init__ runs separately for every object, so self.items = [] creates a new list for each order. Appending to a's list does not affect b's list, which stays empty. Only a list defined in the class body would be shared between orders.

### Full Stack Development using Python - MCQ - 2.2.9

Difficulty: Medium

Topic: Methods calling methods

Inside a class, `total()` needs the result of `subtotal()`. Which line is correct inside `total`?

A. `return self.subtotal + self.delivery_fee`

B. `return FoodOrder.subtotal() + self.delivery_fee`

C. `return subtotal() + delivery_fee`

D. `return self.subtotal() + self.delivery_fee`

Answer: D

Explanation: Methods reach each other through self, exactly like attributes, and must be called with parentheses. self.subtotal() runs the method on the same object and returns its number, to which the order's delivery_fee attribute is added.

### Full Stack Development using Python - MCQ - 2.2.10

Difficulty: Hard

Topic: Refusing invalid state changes

```python
class FoodOrder:
    def __init__(self):
        self.status = "placed"
        self.history = ["placed"]

    def cancel(self):
        if self.status != "placed":
            return False
        self.status = "cancelled"
        self.history.append("cancelled")
        return True
```

The order is moved to `"preparing"` by `advance()`, which also appends to `history`. Then `cancel()` is called. What is the result?

A. `False`, with status and history unchanged

B. `False`, but `cancelled` is added to history

C. An exception, because the status was wrong

D. `True`, and the status becomes cancelled

Answer: A

Explanation: cancel() checks the status first and returns False immediately when the order is no longer placed. The return happens before either assignment line, so neither the status nor the history changes.

### Full Stack Development using Python - MCQ - 2.2.11

Difficulty: Hard

Topic: __repr__ with !r

```python
class FoodOrder:
    def __init__(self, oid, customer, amount):
        self.oid, self.customer, self.amount = oid, customer, amount

    def __repr__(self):
        return f"FoodOrder({self.oid!r}, {self.customer!r}, {self.amount})"

print([FoodOrder("ORD-7", "Dev", 155)])
```

What is printed?

A. `[<__main__.FoodOrder object at 0x...>]`

B. `[FoodOrder('ORD-7', 'Dev', 155)]`

C. `[FoodOrder(ORD-7, Dev, 155)]`

D. `[FoodOrder('ORD-7', 'Dev', '155')]`

Answer: B

Explanation: A list shows its elements using __repr__, which this class defines. The !r conversion uses each value's repr(), which puts quotes around strings, while the integer amount is inserted without !r and so appears without quotes.

### Full Stack Development using Python - MCQ - 2.2.12

Difficulty: Medium

Topic: __eq__ with other types

```python
def __eq__(self, other):
    return isinstance(other, FoodOrder) and self.order_id == other.order_id
```

With this method, what does `order == "ORD-1042"` give for an order whose ID is `"ORD-1042"`?

A. `TypeError`

B. `True`

C. `False`

D. `AttributeError`

Answer: C

Explanation: The isinstance check comes first, and a string is not a FoodOrder, so the and expression is False without ever touching other.order_id. The comparison therefore returns False instead of failing on a string that has no order_id.

### Full Stack Development using Python - MCQ - 2.2.13

Difficulty: Easy

Topic: isinstance with inheritance

`class Student(User)` is defined, and `s = Student(...)`. What do `isinstance(s, Student)` and `isinstance(s, User)` return?

A. `True` and `False`

B. `False` and `True`

C. `True` and `True`

D. `False` and `False`

Answer: C

Explanation: isinstance answers whether an object is of a given class or any of its children. A student is a kind of user, because Student inherits from User, so both checks return True.

### Full Stack Development using Python - MCQ - 2.2.14

Difficulty: Medium

Topic: One-directional inheritance

`Faculty(User)` defines `assign_course()`; `Student(User)` does not. What happens when `student.assign_course("Python")` runs?

A. It works, as `User` collects all child methods

B. `AttributeError` on the student

C. `TypeError`: the method needs a `Faculty` object

D. It works, as siblings share their methods

Answer: B

Explanation: Inheritance flows only from parent to child. Faculty's new method belongs to Faculty alone; Student inherits from User, which never had assign_course, so the lookup fails with AttributeError.

### Full Stack Development using Python - MCQ - 2.2.15

Difficulty: Medium

Topic: Method resolution order

```python
class TeachingAssistant(Student): ...
class Student(User): ...
```

(`Student` is defined first.) What does `[c.__name__ for c in TeachingAssistant.__mro__]` give?

A. `['object', 'User', 'Student', 'TeachingAssistant']`

B. `['TeachingAssistant', 'Student', 'User', 'object', 'type']`

C. `['TeachingAssistant', 'User', 'Student', 'object']`

D. `['TeachingAssistant', 'Student', 'User', 'object']`

Answer: D

Explanation: __mro__ lists the classes Python searches, in order, when it looks up an attribute: the class itself, then its parent, then the parent's parent. Every class ultimately inherits from the built-in object, which comes last.

### Full Stack Development using Python - MCQ - 2.2.16

Difficulty: Easy

Topic: Overriding a method

`User.dashboard()` returns `"/home"`. `Student(User)` defines its own `dashboard()` returning `"/student/courses"`. What does a `Student` object's `dashboard()` return?

A. `"/student/courses"`

B. Both paths, in a list

C. `"/home/student/courses"`

D. `"/home"`

Answer: A

Explanation: A child method with the same name as a parent method overrides it for objects of the child class. Lookup starts at the object's own class, finds Student's dashboard first and uses it, so the parent's version is not run.

### Full Stack Development using Python - MCQ - 2.2.17

Difficulty: Hard

Topic: super() in __init__

```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email.strip().lower()

class Student(User):
    def __init__(self, name, email, roll_no):
        self.roll_no = roll_no
        super().__init__(name, email)
```

The `super()` call comes after `roll_no` is set. What is `vars(Student("Meera", " M@X.IN ", "22A1"))`?

A. Only `roll_no`, as `super()` must come first

B. All three attributes, with email cleaned

C. All three attributes, with email left as typed

D. A `TypeError`, as `super()` must be the first line

Answer: B

Explanation: super().__init__ runs the parent's initialiser on the same object whenever it is called, so it still sets name and the stripped, lower-cased email. Calling it first is a common habit, not a rule; the order matters only if the child's code needs the parent's attributes.

### Full Stack Development using Python - MCQ - 2.2.18

Difficulty: Medium

Topic: Inheriting from library classes

In Django, a database table is described by a class such as `class Product(models.Model):` that may be only five lines long. Where does the machinery for saving and loading records come from?

A. Each child class must write it again

B. It is generated by Python from the class name

C. It is copied in when the module is imported

D. It is inherited from the parent class

Answer: D

Explanation: Frameworks provide a parent class full of machinery, and your small child class fills in the details. Because Product inherits from models.Model, it gets all of that parent's methods automatically.

### Full Stack Development using Python - MCQ - 2.2.19

Difficulty: Easy

Topic: Catching a family of exceptions

Which single clause catches both `{"a": 1}["b"]` and `[][0]`?

A. `except LookupError:`

B. `except KeyError:`

C. `except IndexError:`

D. `except (KeyError, ValueError):`

Answer: A

Explanation: KeyError and IndexError are both children of LookupError in the exception class tree. Catching a parent class catches every child, so one LookupError clause handles a missing dictionary key and an out-of-range list index alike.

### Full Stack Development using Python - MCQ - 2.2.20

Difficulty: Easy

Topic: Matching errors to causes

A view builds a message with `"Total: Rs " + total`, where `total` is the integer 250. Which exception does this raise?

A. `ValueError`

B. `TypeError`

C. `AttributeError`

D. `KeyError`

Answer: B

Explanation: Joining a string and an integer with + is an operation on the wrong kind of value, which Python reports as TypeError: can only concatenate str (not "int") to str. Converting with str(total) or using an f-string fixes it.

### Full Stack Development using Python - MCQ - 2.2.21

Difficulty: Medium

Topic: Several except clauses

```python
def average_rating(product):
    try:
        ratings = product["ratings"]
        return sum(ratings) / len(ratings)
    except KeyError:
        return "no ratings field"
    except ZeroDivisionError:
        return "no reviews yet"
    except TypeError:
        return "ratings must be numbers"
```

What does `average_rating({"ratings": []})` return?

A. `'ratings must be numbers'`

B. `'no ratings field'`

C. `'no reviews yet'`

D. `0`

Answer: C

Explanation: The key exists, so no KeyError occurs. sum of an empty list is 0 and len is 0, so the division raises ZeroDivisionError, and the clause for that exception returns its message.

### Full Stack Development using Python - MCQ - 2.2.22

Difficulty: Hard

Topic: else and finally

```python
def parse(raw):
    steps = []
    try:
        qty = int(raw)
    except ValueError:
        steps.append("except")
    else:
        steps.append("else")
    finally:
        steps.append("finally")
    return steps
```

What do `parse("4")` and `parse("four")` return?

A. `['else', 'finally']` and `['except', 'finally']`

B. `['else', 'finally']` and `['except', 'else', 'finally']`

C. `['else']` and `['except']`

D. `['finally']` and `['except', 'finally']`

Answer: A

Explanation: The else block runs only when the try block raised nothing, and finally runs in every case, last. "4" converts, giving else then finally; "four" raises ValueError, giving except then finally, with else skipped.

### Full Stack Development using Python - MCQ - 2.2.23

Difficulty: Hard

Topic: Broad except hides bugs

```python
prices = {"tea": 10, "coffee": 15}
try:
    total = prices["tea"] + prices["cofee"] + undefined_tax
except Exception:
    total = 0
```

Why is this handler a problem?

A. It works only because the dictionary is small

B. It re-raises the error after setting the total

C. It turns two real bugs into a silent zero

D. It catches nothing, since `Exception` is abstract

Answer: C

Explanation: except Exception catches almost everything, including mistakes in the code itself. The misspelt key and the undefined name both disappear into total = 0 without any message. Catching only the specific exception expected keeps other errors visible.

### Full Stack Development using Python - MCQ - 2.2.24

Difficulty: Medium

Topic: Asking forgiveness

A form field may contain any text, and the code needs it as a number such as `12.5`. Why do Python developers usually wrap `float(raw)` in `try` instead of checking the text first?

A. Trying is the only reliable test of conversion

B. `float()` never raises on any input

C. `try` makes the conversion run faster

D. A check with `if` is not allowed before `float()`

Answer: A

Explanation: There is no simple check that covers every form a number can take, so the only dependable way to know whether text converts is to attempt it and handle the failure. Python treats this try-first style as normal and idiomatic.

### Full Stack Development using Python - MCQ - 2.2.25

Difficulty: Easy

Topic: raise versus returning False

A `book_seat()` function returns `False` when a seat is taken. A caller writes `book_seat(bus, 41)` without checking the result and prints a ticket. Which change makes such a failure impossible to miss?

A. Return the string `"failed"`

B. Raise an exception when booking fails

C. Print a warning before returning `False`

D. Return `None` instead of `False`

Answer: B

Explanation: A return value can be ignored without anyone noticing, but an exception cannot: if the caller does not handle it, the program stops at that point. Raising also lets the exception's type and message say exactly what went wrong.

### Full Stack Development using Python - MCQ - 2.2.26

Difficulty: Medium

Topic: Choosing a built-in exception

A `set_age()` function receives the string `"21"` when it expects an integer. Which exception is the conventional one to raise?

A. `NameError`

B. `KeyError`

C. `TypeError`

D. `ValueError`

Answer: C

Explanation: TypeError signals that an argument is the wrong kind of thing, and a string passed where an integer is expected fits that exactly. ValueError is for values of the right type that are unacceptable, such as an age of -4.

### Full Stack Development using Python - MCQ - 2.2.27

Difficulty: Hard

Topic: Custom exception base classes

```python
class InvalidSeatError(ValueError):
    pass
```

Old code wraps bookings in `except ValueError:`. A new version raises `InvalidSeatError` for seat 99. What does the old handler do?

A. Catches it, since it is a kind of `ValueError`

B. Misses it, as custom exceptions need their own clause

C. Misses it, as only `Exception` children are caught

D. Catches it only when the message matches

Answer: A

Explanation: Because InvalidSeatError inherits from ValueError, every InvalidSeatError is also a ValueError, and catching a parent catches its children. The older handler keeps working, while new code can catch the more specific class.

### Full Stack Development using Python - MCQ - 2.2.28

Difficulty: Medium

Topic: Exceptions carrying data

```python
class SeatUnavailableError(Exception):
    def __init__(self, seat, alternatives):
        self.seat = seat
        self.alternatives = alternatives
        super().__init__(f"seat {seat} is already booked")
```

In an `except SeatUnavailableError as e:` block, how does the caller get the free seats to show as buttons?

A. Read `e.alternatives`

B. Read `e.args[1]`

C. Parse the text of `str(e)`

D. Call `e.__init__()` again

Answer: A

Explanation: The exception stores the list as an attribute in its __init__, so the caught object carries it. The handler reads e.alternatives directly, while str(e) still gives the readable message passed to the parent with super().__init__.

### Full Stack Development using Python - MCQ - 2.2.29

Difficulty: Hard

Topic: Re-raising after logging

```python
def load_price(prices, item):
    try:
        return prices[item]
    except KeyError:
        print("log: lookup failed")
        raise
```

What does the caller experience for `load_price({"tea": 10}, "coffee")`?

A. The log line, then a `KeyError` reaches it

B. Only the log line, as the error was handled

C. A `RuntimeError` from the empty `raise`

D. The log line, then `None` is returned

Answer: A

Explanation: A bare raise inside an except block re-raises the exception currently being handled. The function records the failure, and then the same KeyError continues up to the caller, which must handle it or stop.

### Full Stack Development using Python - MCQ - 2.2.30

Difficulty: Hard

Topic: Exception chaining

```python
def coupon_value(code):
    try:
        return COUPONS[code.strip().upper()]
    except KeyError as e:
        raise InvalidCouponError(f"coupon {code!r} does not exist") from e
```

A caller catches `InvalidCouponError as e`. What is `e.__cause__`?

A. `None`, as the cause is discarded

B. The `InvalidCouponError` class

C. The coupon code the user typed

D. The original `KeyError`

Answer: D

Explanation: raise ... from e creates the new, meaningful exception and records the original one as its cause. The caller handles InvalidCouponError, while e.__cause__ still holds the KeyError for debugging.
