## Introduction

Rohit works at a nine-person startup selling home-cooked meals, and his ticket this week reads: switch order confirmations from email to SMS, because customers are not reading email.

It should be an afternoon. It takes four days, and the reason is instructive.

The email sending lives inside a class called `OrderManager`, which also computes order totals, applies GST, writes a row to the accounting CSV, and constructs the message body. Rohit cannot change the notification without editing the same method that calculates money. He edits it carefully. The tests pass, because the tests were written against the return value, which is the total, and the total did not change.

On Thursday the accountant reports that the CSV has stopped including the tax column. Rohit had reformatted the line that produced both the message body and the CSV row, because they shared a variable, and nobody, including Rohit, had known that they did.

Two things are wrong here, and they are separate things with separate names. The class is doing too many unrelated jobs, so a request to change one of them lands in the middle of the others. And the jobs are wired to each other's internals, so touching one moves another. Every principle in the rest of this module is, in one way or another, an attempt to manage these two properties.

**Definition:** `Cohesion` is the degree to which the parts inside one module belong together in service of a single responsibility, and `coupling` is the degree to which one module depends on the internal details of another. Good design maximises the first and minimises the second.

![Rohit's email-to-SMS change ripples through OrderManager and removes the tax column from the accounting CSV](images/02_intro_rohit_change_ripple.png)

## Cohesion: Can You Name It Without Saying "And"?

Cohesion is an internal property. It asks whether the things inside a module are there for the same reason.

The quickest test in practice is linguistic. **Describe the module's responsibility in one sentence. If you need the word "and", cohesion is low.** Rohit's class computes totals *and* applies tax *and* sends notifications *and* writes accounting records. Four responsibilities, one class, which is why four different kinds of change all arrive at the same file.

Classic teaching lists seven levels of cohesion, and the two ends are what you need to recognise on sight. At the worst end is **coincidental cohesion**, where things are together for no reason at all, the `Utils` or `Helpers` file that every codebase grows and nobody can describe. At the best end is **functional cohesion**, where every element contributes to exactly one well-defined task, which is what `TaxPolicy` will look like in a moment. Between them sit groupings by shared data, by execution order, or by "these all run at startup", each better than accident and worse than purpose.

There is a real cost to low cohesion beyond tidiness. A module with four responsibilities has four reasons to change, so it changes four times as often, which means four times the chance of a regression and four times the merge conflicts on a team. It is also harder to name, harder to test, and harder to reuse, since anyone wanting only the tax calculation must drag along an SMTP configuration.

## Coupling: How Far Does a Change Travel?

Coupling is an external property. It asks how much one module must know about another to work with it.

The practical test is: **when this thing changes, how many other files must be edited?** If changing the notification channel forces an edit to the money calculation, those two are coupled, and the coupling is what turned a one-line ticket into four days.

Coupling comes in degrees, and knowing the ladder lets you name what you are looking at:

- **Content coupling**, the worst, where one module reaches into another's internals directly, the mess account dictionary of the previous lesson.
- **Common coupling**, where several modules share global mutable state, so any of them can surprise the others.
- **Control coupling**, where one module passes a flag telling another *how* to behave, as in `save(order, send_email=True)`. The caller is now steering the callee's internal logic.
- **Stamp coupling**, where a module receives a whole object when it needs two fields, which ties it to a structure it does not use.
- **Data coupling**, the loosest and the target, where modules exchange only the simple values they actually need.

One correction is worth making early, because ambitious students go looking for zero coupling. **Coupling cannot be eliminated, only placed.** A system whose parts do not depend on each other at all is a system whose parts do not cooperate, which is not a system. The design question is never how to remove coupling, it is where to concentrate it and in which direction it should point. The usual answer: let volatile things depend on stable things, and never the reverse. Notification channels change often, tax rules change occasionally, the meaning of an order changes rarely. So notification may depend on order, and order must not depend on notification.

## The Two Are Independent Axes

Cohesion and coupling get taught as a pair, which leaves the impression that they are one dial. They are two, and all four combinations exist in real code.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Combination</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it looks like</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Verdict</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">High cohesion, low coupling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Focused parts that talk through small interfaces</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The goal</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Low cohesion, low coupling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A self-contained <code>Utils</code> grab bag nobody can name</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confusing, but survivable</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">High cohesion, high coupling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Well-named parts that reach into each other's fields</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fragile; changes ripple</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Low cohesion, high coupling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rohit's <code>OrderManager</code></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The state most legacy code arrives in</td>
    </tr>
  </tbody>
</table>

![Rohit compares a fragile low-cohesion high-coupling machine with focused modules that have high cohesion and low coupling](images/02_concept_cohesion_coupling.png)

## Rohit's Class, and Why the Ticket Took Four Days

Reading the code below: the constructor is the tell, since it accepts an SMTP host, a tax rate, and a file path, three parameters from three unrelated worlds. Inside `place_order`, the money lines and the notification lines share the local variable `total`, and the notification and the accounting record are printed from the same block.

```python
class OrderManager:
    def __init__(self, smtp_host, tax_rate, log_path):   # three unrelated concerns
        self.smtp_host = smtp_host
        self.tax_rate = tax_rate
        self.log_path = log_path

    def place_order(self, customer_email, items):
        subtotal = round(sum(price * qty for price, qty in items), 2)
        tax = round(subtotal * self.tax_rate, 2)         # money
        total = round(subtotal + tax, 2)
        body = f"your order totals {total}"              # messaging
        print(f"[smtp {self.smtp_host}] to={customer_email} :: {body}")
        print(f"[write {self.log_path}] {customer_email},{subtotal},{tax},{total}")  # accounting
        return total

manager = OrderManager("smtp.shop.in", 0.18, "orders.csv")
print("Total:", manager.place_order("asha@example.com", [(250.0, 2), (99.5, 1)]))
```

```
[smtp smtp.shop.in] to=asha@example.com :: your order totals 707.41
[write orders.csv] asha@example.com,599.5,107.91,707.41
Total: 707.41
```

Everything works. That is worth saying, because low cohesion does not announce itself with a failure; it announces itself with a bill, paid later, by whoever holds the next ticket.

## The Same Behaviour, Reorganised

Reading the code below: nothing about the arithmetic changes, and the printed total is identical. What changes is who owns what. Each class now survives the one-sentence test, and the wiring happens in one place at the bottom rather than being frozen into a constructor.

```python
class TaxPolicy:
    def __init__(self, rate):
        self.rate = rate

    def tax_on(self, subtotal):                    # knows tax, nothing else
        return round(subtotal * self.rate, 2)

class Order:
    def __init__(self, customer_email, items):
        self.customer_email = customer_email
        self.items = items

    def subtotal(self):
        return round(sum(price * qty for price, qty in self.items), 2)

    def total(self, tax_policy):                   # depends on a policy, not on a rate
        return round(self.subtotal() + tax_policy.tax_on(self.subtotal()), 2)

class EmailNotifier:
    def order_placed(self, order, total):
        print(f"[email] to={order.customer_email} :: your order totals {total}")

class SmsNotifier:                                 # Rohit's four-day ticket, added in five lines
    def order_placed(self, order, total):
        print(f"[sms] to={order.customer_email} :: order confirmed, {total}")

class CsvOrderLog:
    def __init__(self, path):
        self.path = path

    def record(self, order, total):
        print(f"[write {self.path}] {order.customer_email},{order.subtotal()},{total}")

def place_order(order, tax_policy, notifier, log):  # the only place that knows all four exist
    total = order.total(tax_policy)
    notifier.order_placed(order, total)
    log.record(order, total)
    return total

order = Order("asha@example.com", [(250.0, 2), (99.5, 1)])
gst = TaxPolicy(0.18)
log = CsvOrderLog("orders.csv")

print("Total:", place_order(order, gst, EmailNotifier(), log))
print("Total:", place_order(order, gst, SmsNotifier(), log))
```

```
[email] to=asha@example.com :: your order totals 707.41
[write orders.csv] asha@example.com,599.5,707.41
Total: 707.41
[sms] to=asha@example.com :: order confirmed, 707.41
[write orders.csv] asha@example.com,599.5,707.41
Total: 707.41
```

| Change | Old design | New design |
|---|---|---|
| Switch email to SMS | Edit the method that calculates money | Add a class, pass it in |
| Change the GST rate | Edit `OrderManager`'s constructor call | Construct `TaxPolicy` with a different rate |
| Add a second notification channel | Add a flag, then branch inside `place_order` | Add a class; nothing else moves |
| Test the tax calculation | Requires an SMTP host and a file path | `TaxPolicy(0.18).tax_on(599.5)` |

The last row is the one to take seriously. **Testability is the most reliable early indicator of cohesion and coupling**, and it costs nothing to check. If testing one behaviour requires you to set up three unrelated things, the design has told you it is tangled, long before any ticket takes four days. When you find yourself writing a mock for an email server in order to verify an arithmetic result, the design is the problem, not the test.

Two notes on what changed and what deliberately did not. `EmailNotifier` and `SmsNotifier` share no base class, and Python does not require one; they are interchangeable because they both answer to `order_placed`, which is the next lesson but one. And `place_order` is now the only function that knows all four collaborators exist, which is a deliberate concentration: coupling has not vanished, it has been gathered into one small, obvious, easily-changed place instead of being smeared across a method that also does arithmetic.

## Your Turn

Open the largest class or module in something you have written and run the one-sentence test on it out loud. Write its responsibility down and count the "and"s. Then list its constructor parameters or imports and group them by which world they come from: the domain, the database, the network, the user interface, the file system. A module drawing from three or more worlds is doing three jobs.

Now measure the coupling honestly. Pick the one change most likely to be asked of that code in the next six months, a new output format, a different notification channel, a second payment provider, and count how many files you would have to open. Write the number down.

Then do the split. Pull out the piece with the clearest single purpose, give it its own class, and pass it in from outside rather than constructing it inside. Re-run your program and confirm the output is byte-identical, because a restructuring that changes behaviour is not a restructuring, it is a rewrite with a hopeful name. Finally, count the files again for that same future change. The gap between the two numbers is what cohesion and coupling are worth in your codebase, in units you can defend to a manager, and the next lesson generalises this move from classes to entire layers of a system.
