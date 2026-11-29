## Introduction

Manoj has been reading about design principles for a month, and the admissions module in his codebase now offends him. Twelve-parameter functions, data clumps, business rules welded to output formatting. He knows exactly what good would look like.

So on a Thursday he opens a branch called `cleanup` and rewrites the module. Address objects, a money type, separated formatting, injected policies. It takes three days and the result is genuinely better code.

The merge is a disaster. The fee shown on the admission letter is off by two thousand five hundred rupees for day scholars, because the old code applied the hostel charge under a condition Manoj simplified without noticing. Three reports that read the module's output break, because he renamed a field. And nobody can review a three-day, forty-file diff, so the reviewer approves it on trust, which is how the fee bug reached production.

The lesson is not that Manoj's judgement about the code was wrong. It was right. The lesson is that improving structure and changing behaviour are two different activities, and he did both at once, over three days, with no way to tell which of his hundreds of edits caused the two thousand five hundred rupee difference. Doing this safely has a method, and the method is almost entirely about size and discipline rather than cleverness.

**Definition:** `Refactoring` is the process of changing the internal structure of code without changing its observable behaviour, performed in small verified steps so that at every moment the system still works.

![Manoj's three-day forty-file cleanup creates a wrong fee, broken reports, and a diff too large to review](images/09_intro_manoj_large_refactor.png)

## The Definition Contains Its Own Discipline

Two phrases carry all the weight.

**Without changing observable behaviour.** If the output differs, it is not a refactoring. It may be a bug fix, a feature, or an improvement, but it is a different kind of work with different risks and a different review. Manoj's fee change was a behaviour change hiding inside a restructuring, which is the most dangerous shape a change can take because everyone reviewing it believes nothing behavioural is happening.

**In small verified steps.** The unit of refactoring is minutes, not days. Extract one function, run the tests, commit. Rename one variable, run the tests, commit. This feels absurdly slow to a beginner and it is the entire safety mechanism: when something breaks, the last step is the culprit, and the last step was two minutes of work. Manoj had no such property; his culprit was somewhere in three days.

Kent Beck's framing is the most useful mental model. **You wear two hats: adding functionality, and refactoring. You may swap hats often, but you may never wear both at once.** When adding a feature, you do not tidy. When tidying, you do not change what the code does, not even a little, not even to fix something obviously wrong. If you spot a bug while refactoring, write it down and fix it in a separate commit, under the other hat.

## The Prerequisite Nobody Skips Twice

Refactoring is safe only if you can detect a behaviour change. That means tests, and legacy code by definition does not have them.

The way in is a **characterization test**, sometimes called a golden master. Instead of testing what the code *should* do, which you do not know, you capture what it currently *does*, quirks and all, and pin it. The test asserts nothing about correctness; it asserts only that behaviour has not moved.

Reading the code below: the function is unchanged legacy code, returning text rather than printing so it can be pinned. `GOLDEN` records exactly what it produces today, including the trailing `.0` on the fee, which nobody designed and which is now protected.

```python
def register_student(name, email, phone, street, city, pincode, state,
                     course_code, semester, fee_amount, fee_currency, is_hosteller):
    address = f"{street}, {city}, {pincode}, {state}"
    fee = fee_amount + (2500.0 if is_hosteller else 0.0)
    return "\n".join([
        f"{name} <{email}> {phone}",
        f"  {address}",
        f"  {course_code} sem {semester}: {fee_currency} {fee}",
    ])

GOLDEN = "\n".join([                              # what it does today, not what it should do
    "Asha <asha@example.com> 98XXXXXX21",
    "  12 MG Road, Nagpur, 440001, Maharashtra",
    "  CSE101 sem 3: INR 50500.0",
])

actual = register_student("Asha", "asha@example.com", "98XXXXXX21",
                          "12 MG Road", "Nagpur", "440001", "Maharashtra",
                          "CSE101", 3, 48000.0, "INR", True)
print(actual)
print()
print("Characterization test:", "passed" if actual == GOLDEN else "FAILED")
```

```
Asha <asha@example.com> 98XXXXXX21
  12 MG Road, Nagpur, 440001, Maharashtra
  CSE101 sem 3: INR 50500.0

Characterization test: passed
```

One deliberate point about that trailing `.0`. It is almost certainly not what anyone wants on an admission letter. Under the refactoring hat you protect it anyway, because your job right now is to prove you changed nothing. Fixing it is a behaviour change, it goes on the list, and it gets its own commit with its own review. This is the discipline in miniature, and it is the exact discipline Manoj lacked.

A practical note: a real characterization suite pins several inputs, not one, and the highest-value ones are the odd cases, a day scholar, a zero fee, a missing pincode. Manoj's bug survived because no case in his head was a day scholar.

![Manoj follows the safe refactoring loop of passing tests, one small change, retesting, committing, and repeating](images/09_concept_safe_refactoring_loop.png)

## The Same Behaviour, Restructured in Steps

Reading the code below: this is the destination, reached through six separate small refactorings, each of which was applied and verified on its own. `GOLDEN` is unchanged, which is the proof that matters.

```python
HOSTEL_FEE = 2500.0                                # step 1: replace magic number

class Address:                                     # step 2: introduce parameter object
    def __init__(self, street, city, pincode, state):
        self.street, self.city, self.pincode, self.state = street, city, pincode, state

    def __str__(self):
        return f"{self.street}, {self.city}, {self.pincode}, {self.state}"

class Money:                                       # step 3: replace primitive with a type
    def __init__(self, amount, currency):
        self.amount, self.currency = amount, currency

    def plus(self, other_amount):
        return Money(self.amount + other_amount, self.currency)

    def __str__(self):
        return f"{self.currency} {self.amount}"

def payable_fee(base_fee, is_hosteller):           # step 4: extract the business rule
    return base_fee.plus(HOSTEL_FEE if is_hosteller else 0.0)

def format_registration(name, email, phone, address, course_code, semester, fee):
    return "\n".join([                             # step 5: presentation, and nothing else
        f"{name} <{email}> {phone}",
        f"  {address}",
        f"  {course_code} sem {semester}: {fee}",
    ])

GOLDEN = "\n".join([
    "Asha <asha@example.com> 98XXXXXX21",
    "  12 MG Road, Nagpur, 440001, Maharashtra",
    "  CSE101 sem 3: INR 50500.0",
])

address = Address("12 MG Road", "Nagpur", "440001", "Maharashtra")
fee = payable_fee(Money(48000.0, "INR"), is_hosteller=True)
actual = format_registration("Asha", "asha@example.com", "98XXXXXX21",
                             address, "CSE101", 3, fee)
print(actual)
print()
print("Characterization test:", "passed" if actual == GOLDEN else "FAILED")
print("Fee rule tested on its own:", payable_fee(Money(48000.0, "INR"), False))
```

```
Asha <asha@example.com> 98XXXXXX21
  12 MG Road, Nagpur, 440001, Maharashtra
  CSE101 sem 3: INR 50500.0

Characterization test: passed
Fee rule tested on its own: INR 48000.0
```

| Step | Refactoring applied | Smell it removed |
|---|---|---|
| 1 | Replace Magic Number with Named Constant | An unexplained 2500.0 |
| 2 | Introduce Parameter Object (`Address`) | Data Clump, four of twelve parameters |
| 3 | Replace Primitive with Object (`Money`) | Primitive Obsession, amount and currency drifting apart |
| 4 | Extract Function (`payable_fee`) | Business rule fused to formatting |
| 5 | Extract Function (`format_registration`) | Mixed concerns |
| 6 | Rename parameters to `is_hosteller=` keyword at the call site | Positional booleans nobody can read |

The last printed line is the return on the whole exercise. `payable_fee(Money(48000.0, "INR"), False)` tests the day-scholar case in one line, with no formatting and no twelve arguments. Manoj's bug is now impossible to ship unnoticed, not because someone is being more careful, but because the rule finally has a place where it can be asked a direct question.

## The Refactorings Worth Knowing by Name

A working vocabulary is smaller than the catalogue suggests. These cover most real work:

- **Extract Function** and its inverse **Inline Function**. The workhorse. If you can name a block, extract it; the name is the value, not the reuse.
- **Extract Variable.** Give a confusing sub-expression a name, which is often enough on its own.
- **Rename.** The single highest-value refactoring per minute spent, and the one most people feel is too trivial to bother with.
- **Introduce Parameter Object.** Collapse a data clump into a type.
- **Replace Magic Number with Named Constant.**
- **Move Function.** Relocate behaviour to the class whose data it keeps asking for, which is the cure for feature envy.
- **Encapsulate Field.** Turn a public field into accessors so an invariant can be enforced, the mess account move from the first lesson of this module.
- **Replace Conditional with Polymorphism.** Turn a type-switch into classes, the Open/Closed move.
- **Split Phase.** Separate a function that computes from one that acts, which is the smallest useful version of separating concerns.

Modern editors perform many of these mechanically, and using the editor's command rather than editing by hand is a genuine safety improvement: a tool that renames all thirty-one references will not miss the one in a string used by reflection, and you will.

## When Not To Refactor

Being straight about this keeps the practice credible.

Do not refactor code you are not about to change. Code that has been stable for three years and that nobody reads is costing nothing; improving it spends real risk for no return. The natural trigger is the **rule of opportunity**: when you must touch a piece of code for a feature, refactor the part you are touching first, then add the feature. This is why the practice survives in teams that have no budget line for it, since it never needs one.

Do not refactor without tests, in the sense of having no way to detect a behaviour change. Write the characterization test first, however ugly it is.

Do not refactor close to a deadline. The activity has a genuine, if small, risk of introducing a defect, and its payoff is spread over months. Two days before a launch, that trade is wrong.

And do not confuse refactoring with rewriting. A rewrite discards the accumulated knowledge in the old code, and much of what looks like mess in a mature system is undocumented handling of real cases. Refactoring keeps that knowledge and reshapes it; a rewrite promises to rediscover all of it, usually from production incidents.

## Your Turn

Take the plan you wrote at the end of the previous lesson, the single highest-ranked smell in one of your own files, and carry it out under the discipline described here.

Start by writing the characterization test before touching anything: call the code with three or four inputs, capture what it returns today, and assert equality. Include at least one odd input, an empty list, a zero, a missing field, since that is where the behaviour you did not know about lives. Run it and watch it pass on unchanged code, which is the only moment it can prove it is measuring the right thing.

Then refactor in steps small enough that each one takes under five minutes, running the test after every step and committing every time it is green. Keep a notepad open beside you, and every time you spot something you want to fix that is not this step, write it down instead of doing it. That notepad is the two-hats discipline made physical, and at the end of an hour you will have a list of behaviour changes worth making and a restructured module that provably still does what it did.

Finally, count your commits. If the answer is one, you did what Manoj did and got away with it. If the answer is eight, you have the habit that makes every principle in this module safe to apply to code that is already running, and the next module moves up a level, from arranging code inside one program to arranging whole programs.
