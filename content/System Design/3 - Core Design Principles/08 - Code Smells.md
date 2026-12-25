## Introduction

Tanvi joins a team maintaining a university admissions system, and in her first week she is asked to review a colleague's pull request.

She reads it three times and comes away uneasy. Something about it feels wrong, and she cannot say what. The code compiles, the tests pass, the logic is correct, the names are reasonable. She approves it, because "I have a bad feeling" is not a review comment anyone can act on.

Six weeks later that same function is at the centre of an incident, and in the retrospective a senior engineer describes it in about eleven seconds: twelve parameters, four of which always travel together, a boolean that switches behaviour, and an object that crashes if two of its methods are called in the wrong order. Tanvi had seen every one of those things. What she lacked was not perception, it was vocabulary. Her unease was accurate and unsayable.

That vocabulary exists, it was catalogued largely by Kent Beck and Martin Fowler, and learning it converts a vague feeling into a specific, arguable statement that a colleague can agree or disagree with.

**Definition:** A `code smell` is a surface-level characteristic of code that usually, though not always, indicates a deeper design problem. A smell is not a bug and not a rule violation, it is a signal worth investigating.

![Tanvi recognises twelve parameters, a data clump, a boolean switch, and call-order dependence as smells before an incident](images/08_intro_tanvi_code_smells.png)

## What a Smell Is and Is Not

Three properties define the idea, and each one matters in practice.

**A smell is quick to spot.** You should be able to see it without understanding what the code does. Counting twelve parameters requires no domain knowledge. This is the whole point: smells are cheap heuristics for finding places worth expensive attention.

**A smell is not proof.** Some long methods are fine, a data-heavy parsing routine sometimes genuinely has twelve fields. A smell says look here, not fix this. Treating the catalogue as a set of rules produces a reviewer who blocks pull requests over line counts, which is worse than having no vocabulary at all.

**A smell is about the design, not the behaviour.** Every smelly function in this lesson works correctly. That is precisely why smells matter: incorrect code announces itself, badly designed code does not, and the catalogue is how you notice the second kind before it costs you.

## Five Families Worth Knowing

The catalogue is large. Grouping it into families makes it memorable, and each family names a different way that code becomes expensive.

**Bloaters** are things that have grown too big to hold in your head.

- **Long Method.** A method you cannot summarise in one sentence. The reliable indicator is not line count but the presence of comments dividing it into sections, since each section wanted to be a function.
- **Large Class.** Too many fields and methods, usually failing the "describe it without and" test from the cohesion lesson.
- **Long Parameter List.** Beyond three or four, callers start passing arguments positionally and getting them wrong.
- **Primitive Obsession.** Using strings and floats where a concept belongs: a phone number as `str`, money as `float`, a state as an unvalidated string. The cost is that every rule about that concept has to be re-implemented everywhere it is used.
- **Data Clumps.** The same group of values travelling together through several signatures. Street, city, pincode, and state are an `Address` that has not been born yet.

**Object-orientation abusers** use the language's features against their purpose.

- **Switch on type.** Branching on a kind or mode string, the Open/Closed problem from the previous lesson.
- **Refused Bequest.** A subclass that inherits things it does not want and overrides them into errors, the Liskov violation.
- **Temporary Field.** A field set only during one operation and meaningless the rest of the time.

**Change preventers** are the family I would rank first in importance, because they are the only ones you can measure.

- **Divergent Change.** One module changes for many unrelated reasons. A single-responsibility failure, visible in the commit history as one file appearing in wildly different kinds of pull request.
- **Shotgun Surgery.** The mirror image: one conceptual change forces small edits in many files. Visible as commits that touch fourteen files and add three lines to each.

These two are valuable because they need no judgement call. Run the history, count, and the evidence is arithmetic rather than opinion.

**Dispensables** are things whose absence would improve the code.

- **Duplicated Code**, in the knowledge sense of the DRY lesson.
- **Speculative Generality**, the unused extension point.
- **Dead Code**, unreachable or unused, which costs reading time forever.
- **Comments as deodorant.** A comment explaining *what* a confusing block does is often a smell, because the explanation could have been a well-named function. Comments explaining *why* a surprising decision was made are valuable and should be written more often.

**Couplers** are things that bind parts too tightly.

- **Feature Envy.** A method more interested in another object's data than its own, calling four getters on the same object. The behaviour wants to move to where the data lives.
- **Message Chains.** `order.customer().address().city()`, which couples the caller to three classes and their entire relationship structure.
- **Inappropriate Intimacy.** Two classes reaching into each other's internals.
- **Temporal Coupling.** Methods that must be called in a particular order, with nothing in the design enforcing it.

![Tanvi investigates five families of code smells as signals of deeper design problems](images/08_concept_smell_families.png)

## Reading a Function for Smells

Reading the code below: nothing here is incorrect, and the output is exactly what its author intended. Read it as a reviewer rather than as a user, and count the signals before reading the table beneath.

```python
class FeeReport:
    def __init__(self):
        self.rows = None

    def load(self, rows):
        self.rows = rows

    def total(self):
        return sum(r["fee"] for r in self.rows)      # only valid after load()

def register_student(name, email, phone, street, city, pincode, state,
                     course_code, semester, fee_amount, fee_currency, is_hosteller):
    address = f"{street}, {city}, {pincode}, {state}"
    fee = fee_amount + (2500.0 if is_hosteller else 0.0)
    print(f"{name} <{email}> {phone}")
    print(f"  {address}")
    print(f"  {course_code} sem {semester}: {fee_currency} {fee}")
    return {"name": name, "fee": fee}

student = register_student("Asha", "asha@example.com", "98XXXXXX21",
                           "12 MG Road", "Nagpur", "440001", "Maharashtra",
                           "CSE101", 3, 48000.0, "INR", True)

report = FeeReport()
try:
    print("Total:", report.total())
except TypeError:
    print("Total: crashed, because total() was called before load()")

report.load([student])
print("Total after load:", report.total())
```

```
Asha <asha@example.com> 98XXXXXX21
  12 MG Road, Nagpur, 440001, Maharashtra
  CSE101 sem 3: INR 50500.0
Total: crashed, because total() was called before load()
Total after load: 50500.0
```

| What you see | The smell | Why it costs |
|---|---|---|
| Twelve parameters | Long Parameter List | Callers pass positionally and transpose two of them eventually |
| `street, city, pincode, state` | Data Clump | An `Address` concept exists in the domain and not in the code |
| `fee_amount` beside `fee_currency` | Data Clump plus Primitive Obsession | Money is one concept split into two arguments that can disagree |
| `phone` as a plain string | Primitive Obsession | Validation gets re-written at every call site, or forgotten |
| `is_hosteller` switching the fee | Control Coupling | The caller is steering internal logic with a boolean |
| Compute, then format, then print | Mixed concerns | The fee rule cannot be reused or tested without printing |
| `self.rows = None` until `load` | Temporal Coupling | The object has an invalid state that the design permits |
| `total()` crashing on order | Temporal Coupling | The rule "load first" lives in documentation, not in the type |

The `FeeReport` class deserves a closer look because its smell is the subtlest and the most instructive. There is no reason for an object to exist in a state where its main method fails. Passing the rows to the constructor would make the invalid state unrepresentable, which is the strongest form of fix available in design: not checking for a bad state, but arranging that it cannot occur. Whenever you find yourself writing a guard clause for something that should never happen, ask whether the type could have prevented it instead.

## Using Smells Without Becoming Insufferable

Some guidance on applying this, since a newly-learned vocabulary is dangerous in a code review.

**Report the consequence, not the label.** "This has feature envy" starts an argument about definitions. "This method calls four getters on `Order` and none on itself, so a change to `Order`'s shape breaks it" starts a conversation about the code. The label is for your own thinking; the consequence is for the review.

**Weight smells by change frequency.** A smelly file nobody has touched in three years is costing you nothing. A mildly smelly file that changes every sprint is costing you every sprint. Cross-reference the catalogue with your commit history and fix in that order, because effort spent cleaning code that never changes is effort that produced no return.

**Accept that some smells are the right trade.** Performance-critical code sometimes justifies duplication that would otherwise be wrong. A parsing routine sometimes justifies a long method because splitting it would scatter one linear story. What is not acceptable is a smell nobody has noticed; a deliberate one with a comment explaining the trade is engineering, and an accidental one is debt.

**Resist smell-driven rewrites.** Finding eleven smells in a module is not a mandate to rewrite it. The next lesson is about changing code safely and in small steps, and a list of smells without that discipline is how a working system becomes a broken one over a long weekend.

## Your Turn

Take a file of your own that is longer than two hundred lines and audit it against the five families, writing down every smell you find with its line number. Aim for at least six; a real file of that size will have them, and the discomfort of finding them in your own code is the point of doing this on your code rather than someone else's.

Then rank them, using two columns. In the first, write how often this file has changed in the last six months, which you can get from `git log --oneline <file> | wc -l`. In the second, write the consequence of each smell in one plain sentence, phrased as what will go wrong and for whom. A smell you cannot write a consequence for is one you should strike off the list, and striking things off is as valuable a skill here as spotting them.

Finally, pick the single highest-ranked smell and write, in two or three sentences, exactly what you would change, what could break, and how you would know it had not. Do not make the change yet. That plan is precisely the input the next lesson needs, because knowing a smell is not the same as knowing how to remove one without taking the system down with it.
