## Introduction

Aditi inherits the hostel mess billing script in her second year as the mess secretary. It is one file, nine hundred lines, written by three secretaries before her, and it works.

She is asked to add a simple thing: a late payment fine of five hundred rupees. She finds the place where balances are adjusted, subtracts five hundred, and tests it. The balance goes down correctly. She ships it.

At the end of the month the warden's statement does not reconcile. Every student who was fined shows a balance six hundred and twenty rupees lower than at the start, but their printed statement lists charges totalling only one hundred and twenty. The money left, and no line item explains where it went. Two hundred students receive a statement they can prove is wrong.

Aditi did nothing careless. She changed the balance, which is exactly what a fine does. What she could not have known, from reading nine hundred lines, was that changing a balance was only ever half the operation, and that the other half, recording why, lived somewhere else and was invisible from where she was standing. The rule existed only in the head of a secretary who had graduated.

The failure is not a bug in a line of code. It is the absence of any structure that could have made the rule impossible to break, and repairing that absence is what the next three ideas are for.

**Definition:** `Modularity` is the division of a system into parts each responsible for one thing, `abstraction` is the act of describing a part by what it does while omitting how, and `encapsulation` is the enforcement that keeps a part's internals unreachable so its rules cannot be bypassed.

![Aditi's hostel billing change updates the balance but skips the required fine line item, producing two hundred wrong statements](images/01_intro_aditi_billing_failure.png)

## The Failure, in Twelve Lines

The script's data was a plain dictionary that any part of the program could reach into. That single fact is the whole story.

Reading the code below: the `charge` function is correct and is the only place that knows a charge means two things happening together. The line that matters is the direct subtraction six lines further down, which is what Aditi wrote, and which quietly performs half an operation.

```python
mess_account = {"student": "Aditi", "balance": 2400, "transactions": []}

def charge(account, amount, reason):
    account["balance"] -= amount                        # half of a charge
    account["transactions"].append((reason, amount))    # the other half

charge(mess_account, 120, "Monday lunch")

mess_account["balance"] -= 500          # the fine, applied without the second half

print("Balance:", mess_account["balance"])
print("Recorded transactions:", mess_account["transactions"])
print("Sum of recorded charges:", sum(a for _, a in mess_account["transactions"]))
print("Money actually deducted:", 2400 - mess_account["balance"])
```

```
Balance: 1780
Recorded transactions: [('Monday lunch', 120)]
Sum of recorded charges: 120
Money actually deducted: 620
```

The last two lines are the warden's problem printed as a number. Six hundred and twenty rupees left the account and one hundred and twenty of them are explained.

Ask what would have prevented this, and notice which answers do not work. A comment saying "always use charge()" would not have, because Aditi never read the comment; it was four hundred lines away. A code review might have, if a reviewer happened to know the rule. More testing would have caught it only if someone had thought to assert that balance and transactions agree, which is the same knowledge that was missing in the first place. The only reliable answer is to make the wrong thing unavailable.

## Modularity: One Part, One Responsibility

Modularity is the division of a system into parts, each of which owns a defined responsibility and is understandable on its own.

The test is not file count. Splitting nine hundred lines into nine files of one hundred lines each is not modularity if all nine still reach into the same shared dictionary; it is the same tangle in more folders. The real test is: **can I understand this part without reading the others, and can I change it without editing them?**

Modularity buys three specific things. It bounds how much you must hold in your head to make a change, which is the constraint that actually limits a developer's speed. It bounds the blast radius of a mistake, since a defect inside a well-formed module cannot corrupt what it cannot reach. And it lets several people work at once without colliding, because they are editing different parts rather than the same nine hundred lines.

In Aditi's script the responsibility "a mess account holds money and a history, and the two must always agree" was real but had no home. It was spread across a dictionary literal, a function, and a rule in someone's memory. Giving that responsibility one owner is the first move.

![Aditi transforms a tangled billing machine using modularity, abstraction, and encapsulation](images/01_concept_three_protected_structures.png)

## Abstraction: Deciding What Not to Say

Abstraction is describing a part by what it offers, deliberately leaving out how it achieves it.

The usual textbook line is that abstraction hides complexity, and that framing misleads slightly. Abstraction is not primarily an act of hiding, it is an act of **choosing what is essential**. When you say a mess account offers `charge`, `balance`, and `statement`, you are making a claim that those three things are the entire meaning of a mess account to the rest of the program, and that whether the history is a list, a file, or a database table is not part of that meaning.

That claim is testable, and it is how you tell a good abstraction from a bad one. A good abstraction lets you change the hidden part without any caller noticing. If swapping the transaction list for a database table forces edits in fourteen other files, the abstraction was leaking, and it was never really an abstraction, just a function with a nice name.

The cost of a bad abstraction is worth stating plainly, because students are taught only its benefits. An abstraction that is wrong is worse than none at all, since it forces every caller to work around it while still paying for it. If `charge` had accepted only positive rupee amounts and the mess later needed to record a refund, every caller would have started passing negative numbers through a function whose name says charge, and the abstraction would have become a lie everyone maintains. The right move at that point is to change the abstraction, not to smuggle values past it.

## Encapsulation: Making the Rule Enforceable

Encapsulation is the mechanism that makes an abstraction hold. Abstraction says "the rest of the program need not know about the balance field". Encapsulation says "and it cannot reach it".

This is the distinction most students blur, and it is worth carrying precisely: **abstraction is a design decision about what to expose, encapsulation is an enforcement mechanism that prevents everything else.** You can have abstraction without encapsulation, which is exactly Aditi's script, a well-named `charge` function guarding data that anyone could bypass. Such a design works until someone is in a hurry, which is to say it works until it matters.

Reading the code below: the underscore prefixes mark internals, the `charge` method is now the only path that can change money, and the `balance` property offers a read without a write. The `try` block at the end demonstrates the enforcement rather than describing it.

```python
class MessAccount:
    def __init__(self, student, opening_balance):
        self._student = student
        self._balance = opening_balance
        self._transactions = []

    def charge(self, amount, reason):
        if amount <= 0:
            raise ValueError("a charge must be positive")
        self._balance -= amount                          # both halves of a charge
        self._transactions.append((reason, amount))      # now inseparable

    @property
    def balance(self):                                   # readable, not writable
        return self._balance

    def statement(self):
        return list(self._transactions)                  # a copy, so callers cannot edit history

account = MessAccount("Aditi", 2400)
account.charge(120, "Monday lunch")
account.charge(500, "late payment fine")

print("Balance:", account.balance)
print("Sum of recorded charges:", sum(a for _, a in account.statement()))
print("Money actually deducted:", 2400 - account.balance)

try:
    account.balance = 9999
except AttributeError:
    print("Refused: balance cannot be assigned from outside")
```

```
Balance: 1780
Sum of recorded charges: 620
Money actually deducted: 620
Refused: balance cannot be assigned from outside
```

The two numbers now agree, and they agree not because Aditi remembered a rule but because the structure offers no way for them to disagree. Her fine went through `charge` because `charge` was the only door.

| Line | What it enforces |
|---|---|
| `self._balance`, `self._transactions` | These are internals; the underscore is Python's signal that reaching for them is a caller's mistake |
| `charge` doing both statements | The rule "money moved implies a recorded reason" now lives in one place and cannot be half-performed |
| `if amount <= 0: raise` | An invariant the old dictionary could not express at all |
| `@property` with no setter | A read-only view, so callers can display a balance without being able to invent one |
| `return list(self._transactions)` | Returning a copy, so a caller holding the statement cannot quietly rewrite history |

That last row is the one experienced developers add and beginners forget. Returning the internal list directly would have handed every caller a live handle on the private data, undoing the encapsulation while appearing to preserve it.

## The Three Ideas at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Idea</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The question it answers</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it is in the code</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What breaks without it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Modularity</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where does this responsibility live?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One class owning account state</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rules with no home, held in memory</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Abstraction</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is essential to a caller?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><code>charge</code>, <code>balance</code>, <code>statement</code></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Callers depend on storage details</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Encapsulation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What must be unreachable?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private fields, read-only property, copied list</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Invariants get bypassed by whoever is in a hurry</td>
    </tr>
  </tbody>
</table>

## A Note on Python's Honest Weakness

Someone always points out that Python's underscore is a convention, not a wall, and that `account._balance = 9999` still works. This is true, and it is worth being straight about.

Python encapsulates by agreement rather than by force, unlike languages with a compiler-enforced `private`. What that changes in practice is smaller than it sounds. The underscore is not a lock, it is a sign saying "you are now outside the supported interface", and its value is that crossing it is a visible, deliberate act that shows up in a code review as a red flag. Aditi's mistake was possible precisely because the old code had no such line to cross; every access looked identical to every other. Making the wrong thing *conspicuous* captures most of the benefit of making it *impossible*, because almost nobody writes `account._balance = 9999` by accident, whereas everybody writes `account["balance"] -= 500` by accident.

## Your Turn

Find a program you have written that keeps its state in a dictionary or in module-level variables, a small game, a scraper, a college project, anything with more than one function touching the same data.

Pick one piece of that state and write down every place in the file that reads it and every place that writes it. Then ask, for each write, whether it is the whole operation or only part of one. The moment you find a place where changing that value should also have changed something else, you have found Aditi's bug in your own code, whether or not it has bitten you yet.

Now do the conversion. Put the state into a class with underscore-prefixed fields, expose the smallest set of methods that lets every existing caller do its job, and make each method perform a complete operation rather than a fragment. Then run the file. Every error you get is informative: each one marks a place that was reaching into internals, which is a precise map of the coupling you just removed. Count them, because that count is the honest measure of how exposed the old design was, and it sets up the next lesson, which gives that exposure a name and a way to measure it.
