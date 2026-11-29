# Unit 2: Object-Oriented Programming and Exception Handling - Set 1

### Full Stack Development using Python - MCQ - 2.1.1

Difficulty: Easy

Topic: Objects from one class

```python
class Book:
    pass

b1 = Book()
b2 = Book()
b1.copies = 3
```

What does `print(b1 is b2, isinstance(b2, Book))` show?

A. `False True`

B. `True False`

C. `True True`

D. `False False`

Answer: A

Explanation: Every call to Book() creates a separate object, so b1 and b2 are two different objects and b1 is b2 is False. Both were built from the Book class, so isinstance(b2, Book) is True. Setting copies on b1 changes nothing about b2's identity or kind.

### Full Stack Development using Python - MCQ - 2.1.2

Difficulty: Medium

Topic: Class attribute lookup

```python
class Book:
    loan_days = 14

b1 = Book()
b2 = Book()
b1.loan_days = 7
Book.loan_days = 21
print(b1.loan_days, b2.loan_days)
```

What is printed?

A. `7 21`

B. `21 21`

C. `7 14`

D. `7 7`

Answer: A

Explanation: Assigning b1.loan_days creates an attribute on b1 itself, which hides the class value for b1 only. b2 has no attribute of its own, so its lookup falls through to the class, which now holds 21. Python checks the object first and the class second.

### Full Stack Development using Python - MCQ - 2.1.3

Difficulty: Medium

Topic: Mutable class attributes

A hostel app defines:

```python
class Room:
    residents = []

    def add(self, name):
        self.residents.append(name)
```

After `Room().add("Arjun")`, a freshly created room already lists Arjun. What is the cause?

A. `append` copies the name into every object

B. `self` always points to the first room created

C. One list is shared by every room

D. Each new room copies the last room's attributes

Answer: C

Explanation: residents is a class attribute, so there is only one list, stored on the class. self.residents finds that shared list because the object has none of its own, and append changes it for every room. Creating self.residents = [] in __init__ gives each room its own list.

### Full Stack Development using Python - MCQ - 2.1.4

Difficulty: Easy

Topic: Missing self parameter

```python
class Book:
    def describe():
        return "a book"

Book().describe()
```

Which error is raised, and why?

A. `SyntaxError`: methods must have parameters

B. `AttributeError`: `describe` is not found on the object

C. `NameError`: `self` is not defined anywhere

D. `TypeError`: the object is passed but not accepted

Answer: D

Explanation: Calling a method through an object makes Python pass that object as the first argument automatically. describe() declares no parameters, so there is nowhere for the object to go, and Python raises TypeError saying the method takes 0 positional arguments but 1 was given.

### Full Stack Development using Python - MCQ - 2.1.5

Difficulty: Medium

Topic: Forgetting self in __init__

```python
class FoodOrder:
    def __init__(self, customer):
        customer = customer

o = FoodOrder("Kiran")
print(o.customer)
```

What happens on the last line?

A. `TypeError`, since `__init__` returned nothing

B. It prints `None`

C. It prints `Kiran`

D. `AttributeError` is raised

Answer: D

Explanation: Without the self. prefix, customer = customer just reassigns the local parameter to itself, and the local name disappears when __init__ ends. Nothing is stored on the object, so vars(o) is empty and accessing o.customer raises AttributeError.

### Full Stack Development using Python - MCQ - 2.1.6

Difficulty: Easy

Topic: Required arguments in __init__

`FoodOrder` is defined with `def __init__(self, customer, restaurant, delivery_fee=30)`. What does `FoodOrder("Sana")` do?

A. Raises a `TypeError` naming `restaurant`

B. Creates an order and fails later when `restaurant` is read

C. Creates an order with `restaurant` set to `None`

D. Raises a `ValueError` about the empty restaurant

Answer: A

Explanation: restaurant has no default, so it is a required argument of __init__. Calling the class without it fails immediately with TypeError: missing 1 required positional argument: 'restaurant', and no incomplete object is ever created.

### Full Stack Development using Python - MCQ - 2.1.7

Difficulty: Medium

Topic: Validation in __init__

```python
class FoodOrder:
    def __init__(self, customer, delivery_fee=30):
        if delivery_fee < 0:
            raise ValueError("delivery fee cannot be negative")
        self.customer = customer
        self.delivery_fee = delivery_fee

try:
    o = FoodOrder("Meera", -10)
except ValueError:
    pass
print(o)
```

What happens on the last line?

A. It prints an order with no `delivery_fee` attribute

B. `NameError`: `o` was never assigned

C. It prints an order with a fee of -10

D. It prints an order with a fee of 30

Answer: B

Explanation: The raise stops __init__ before it finishes, so the class call never returns an object and the assignment to o never happens. The exception is caught, but o was never defined, so using it raises NameError.

### Full Stack Development using Python - MCQ - 2.1.8

Difficulty: Hard

Topic: Computed versus stored totals

Two designs for an order total:

```python
# Design 1
def add_item(self, name, price):
    self.items.append({"name": name, "price": price})
    self.total += price

# Design 2
def total(self):
    return sum(i["price"] for i in self.items)
```

A teammate adds a `remove_item` method but forgets to touch the total. Which outcome follows?

A. Both designs keep the total correct automatically

B. Both designs raise an `AttributeError` on removal

C. Design 1 goes stale; Design 2 stays right

D. Design 2 shows a stale total; Design 1 stays right

Answer: C

Explanation: Design 2 computes the total from the current items every time it is asked, so it always agrees with them. Design 1 stores a running total that only add_item updates; a removal that forgets to subtract leaves the stored number contradicting the items.

### Full Stack Development using Python - MCQ - 2.1.9

Difficulty: Medium

Topic: Methods that enforce rules

```python
class FoodOrder:
    STAGES = ["placed", "preparing", "out_for_delivery", "delivered"]

    def __init__(self):
        self.status = "placed"

    def advance(self):
        i = self.STAGES.index(self.status)
        if i == len(self.STAGES) - 1:
            return False
        self.status = self.STAGES[i + 1]
        return True

o = FoodOrder()
results = [o.advance() for _ in range(4)]
```

What are `results` and `o.status`?

A. `[True, True, True, False]` and `'placed'`

B. `[True, True, True, True]` and `'delivered'`

C. `[True, True, True, False]` and `'delivered'`

D. `[True, True, False, False]` and `'out_for_delivery'`

Answer: C

Explanation: There are three steps after placed, so the first three calls each move the status forward and return True. The fourth call finds the order already at the last stage and returns False without changing anything, leaving the status at delivered.

### Full Stack Development using Python - MCQ - 2.1.10

Difficulty: Medium

Topic: __str__ and __repr__

A class defines only `__str__`, returning `f"Order {self.order_id}"`. What do `print(o)` and `print([o])` show?

A. `Order ORD-1`, then default object text

B. `Order ORD-1` and `[Order ORD-1]`

C. `Order ORD-1` and a `TypeError` for the list

D. The default object text both times

Answer: A

Explanation: print() of an object uses __str__, so the first line shows the custom text. A list displays its elements with __repr__, which this class has not defined, so the element appears as the default form with the class name and memory address.

### Full Stack Development using Python - MCQ - 2.1.11

Difficulty: Medium

Topic: Equality of objects

Two `FoodOrder` objects are created with identical arguments, and the class does not define `__eq__`. What does `a == b` give, and what change makes it `True`?

A. `True`; equal attributes make objects equal

B. `False`; define `__eq__` comparing order IDs

C. `False`; define `__str__` to return the order ID

D. `False`; objects can never compare equal at all

Answer: B

Explanation: Without __eq__, == falls back to checking whether both names refer to the same object, and two separate objects never are. Defining __eq__ lets the class decide what equality means, for example two orders with the same order ID.

### Full Stack Development using Python - MCQ - 2.1.12

Difficulty: Easy

Topic: Inheriting methods

```python
class User:
    def __init__(self, name):
        self.name = name

    def login(self):
        return f"{self.name} logged in"

class Student(User):
    pass
```

What does `Student("Meera").login()` return?

A. `None`, since `pass` gives an empty method

B. `'Meera logged in'`

C. A `TypeError`, as `Student` has no `__init__`

D. An `AttributeError`, as `Student` has no `login`

Answer: B

Explanation: A child class gets every attribute and method of its parent. Student has no code of its own, so the class call uses User's __init__ to set name, and login is found on User when it is not found on Student.

### Full Stack Development using Python - MCQ - 2.1.13

Difficulty: Hard

Topic: Missing super().__init__

```python
class Admin(User):
    def __init__(self, name, email, permissions):
        self.permissions = permissions

a = Admin("Sana", "sana@college.edu.in", {"manage_users"})
a.login()
```

`User.__init__` sets `name` and `email`, and `login` reads `self.name`. Where does the error appear, and what is its real cause?

A. In `Admin(...)`; a child cannot define `__init__`

B. In `login`; children cannot use a parent's methods

C. In `login`; the parent `__init__` never ran

D. In `Admin(...)`; extra arguments are not allowed

Answer: C

Explanation: Admin's own __init__ replaces User's, and it never calls super().__init__(name, email), so name is never set. Creating the object succeeds; the AttributeError surfaces only when the inherited login method reads self.name.

### Full Stack Development using Python - MCQ - 2.1.14

Difficulty: Easy

Topic: Overriding and polymorphism

`Student` and `Faculty` override `dashboard()`, while `Guest(User)` does not. A loop calls `u.dashboard()` on one object of each class. Which design choice does this loop rely on?

A. Each object answers with its own class's method

B. Python picks the parent's method for every object

C. The loop checks each user's type before calling

D. Only classes that override the method can be called

Answer: A

Explanation: When a method is called, Python looks it up starting from the object's own class, so each child's override is used for its objects and Guest falls back to User's version. Calling the same method on different kinds of objects this way is polymorphism.

### Full Stack Development using Python - MCQ - 2.1.15

Difficulty: Hard

Topic: Extending a parent method

```python
class User:
    def profile(self):
        return {"name": self.name}

class Student(User):
    def profile(self):
        data = super().profile()
        data["cgpa"] = self.cgpa
        return data
```

Later, `User.profile` is changed to include `"email"`. What happens to `Student.profile()`?

A. It raises a `KeyError` for the new key

B. It still returns only the name and CGPA it returned before

C. It returns only the email and the name

D. It includes the email with no change to `Student`

Answer: D

Explanation: Student.profile starts from whatever the parent's profile returns, via super().profile(), and then adds its own field. Any new key the parent adds therefore appears in the student's profile automatically.

### Full Stack Development using Python - MCQ - 2.1.16

Difficulty: Medium

Topic: Composition versus inheritance

A developer writes `class Order(Customer):` because every order belongs to a customer. Which design fits better?

A. Copy the customer's fields into the `Order` class body

B. Make `Customer` inherit from `Order` instead

C. Keep `Order(Customer)` and override every method

D. Store the customer on the order as an attribute

Answer: D

Explanation: Inheritance fits when the child is a kind of the parent, and an order is not a kind of customer. An order has a customer, which is expressed by holding the customer object in an attribute such as order.customer. This is called composition.

### Full Stack Development using Python - MCQ - 2.1.17

Difficulty: Easy

Topic: try and except flow

```python
for raw in ["3", "three", "-2"]:
    try:
        page = int(raw)
    except ValueError:
        page = 1
    print(page, end=" ")
```

What is printed?

A. `3 1 1`

B. `3 1 -2`

C. `1 1 1`

D. `3 three -2`

Answer: B

Explanation: int("3") and int("-2") both succeed, so their values are kept. Only int("three") raises ValueError, and its handler sets page to 1. A negative number is a valid integer, so nothing about -2 raises an exception.

### Full Stack Development using Python - MCQ - 2.1.18

Difficulty: Hard

Topic: Order of except clauses

```python
try:
    marks = {"Meera": 87}["Arjun"]
except LookupError:
    msg = "lookup failed"
except KeyError:
    msg = "no such student"
```

What is `msg`?

A. `'no such student'`

B. Both messages, one after the other

C. Neither; the `KeyError` is not caught

D. `'lookup failed'`

Answer: D

Explanation: Except clauses are checked in order, and the first matching one runs. KeyError is a kind of LookupError, so the first clause already matches and the more specific clause below it is never reached. Specific exceptions belong above general ones.

### Full Stack Development using Python - MCQ - 2.1.19

Difficulty: Hard

Topic: finally with return

```python
def risky():
    try:
        return 10 / 0
    finally:
        print("cleanup")

try:
    risky()
except ZeroDivisionError:
    print("caught")
```

What is printed?

A. `caught` and then `cleanup`

B. Only `caught`

C. `cleanup` and then `caught`

D. Only `cleanup`, then the program stops

Answer: C

Explanation: risky() has no except clause, so the ZeroDivisionError is not handled there. Python still runs the finally block on the way out, printing cleanup, and then passes the exception to the caller, whose except clause prints caught.

### Full Stack Development using Python - MCQ - 2.1.20

Difficulty: Medium

Topic: Custom exception hierarchies

```python
class BookingError(Exception): pass
class SeatUnavailableError(BookingError): pass
class InvalidCouponError(BookingError): pass
```

A checkout view must show one generic message for any booking failure, but must not hide unrelated bugs such as a `NameError`. Which clause fits?

A. `except Exception:`

B. `except BookingError:`

C. `except (ValueError, KeyError):`

D. `except SeatUnavailableError:`

Answer: B

Explanation: Catching a parent class catches all of its children, so except BookingError handles every booking-specific error with one clause. Because NameError does not inherit from BookingError, real programming mistakes still surface instead of being swallowed.
