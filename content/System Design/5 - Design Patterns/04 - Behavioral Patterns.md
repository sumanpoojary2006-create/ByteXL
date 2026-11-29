## Introduction

Devika owns the pricing function of a stationery marketplace, and it has grown a branch every quarter for two years.

Students get ten percent, and fifteen on a first order. Corporate customers get fifteen percent above ten units and five below. Senior customers get fifteen percent capped at two hundred rupees. A festival coupon takes a hundred off any order above five hundred. Each rule arrived separately, each was added correctly, and the function now takes five parameters and nobody can say what it returns for a given input without tracing it.

Two things are wrong, and they are separate. The rules are welded into one function, so changing student pricing means reading corporate pricing. And every caller must pass every parameter, including the ones that do not apply to it.

**Definition:** `Behavioural patterns` organise communication, responsibility, and the choice of algorithm among collaborating objects, so that varying rules and workflows do not accumulate as branches in a single place.

![One event reaching several independent handlers without the sender knowing them](images/04_intro_devika_pricing_branches.png)

## Four Rules Inside One Function

Reading the code below: each branch is individually reasonable. What matters is that they share one body, one parameter list, and one reason to be edited.

```python
def price(base, customer_type, is_first_order, coupon, quantity):
    total = base * quantity
    if customer_type == "student":
        total *= 0.90
        if is_first_order:
            total *= 0.95
    elif customer_type == "corporate":
        if quantity >= 10:
            total *= 0.85
        else:
            total *= 0.95
    elif customer_type == "senior":
        total = min(total * 0.85, total - 0) if total * 0.15 < 200 else total - 200
    if coupon == "FEST100" and total > 500:
        total -= 100
    return round(total, 2)


for kind in ("student", "corporate", "senior"):
    print(f"{kind:10s}", price(400.0, kind, True, "FEST100", 12))
```

```
student    4004.0
corporate  3980.0
senior     4500.0
```

## Strategy: The Rule Becomes a Value

Reading the code below: each pricing rule is now a function, and `PRICING` maps a customer type to one. `price` selects and applies rather than branching. The outputs are identical to the previous block, which is the discipline from the refactoring lesson: restructuring must not change behaviour.

```python
def student(total, order):
    total *= 0.90
    return total * 0.95 if order["first_order"] else total


def corporate(total, order):
    return total * (0.85 if order["quantity"] >= 10 else 0.95)


def senior(total, order):
    return total - min(total * 0.15, 200.0)


PRICING = {"student": student, "corporate": corporate, "senior": senior}


def coupon(total, order):
    return total - 100 if order["coupon"] == "FEST100" and total > 500 else total


def price(order):
    total = order["base"] * order["quantity"]
    total = PRICING[order["customer_type"]](total, order)     # the strategy
    total = coupon(total, order)
    return round(total, 2)


order = {"base": 400.0, "quantity": 12, "first_order": True, "coupon": "FEST100"}
for kind in ("student", "corporate", "senior"):
    print(f"{kind:10s}", price({**order, "customer_type": kind}))

PRICING["nonprofit"] = lambda total, order: total * 0.80      # a new rule, nothing else edited
print("nonprofit ", price({**order, "customer_type": "nonprofit"}))
```

```
student    4004.0
corporate  3980.0
senior     4500.0
nonprofit  3740.0
```

| Move | What it buys |
|---|---|
| One function per rule | Student pricing can be read, tested, and changed without corporate pricing |
| `PRICING` dictionary | The selection is data, so a new rule is an entry rather than a branch |
| `price(order)` takes one object | Callers stop passing parameters that do not apply to them |
| Identical output to the previous block | Proof that this is a restructuring and not a rewrite |

Note that no class appears. In the classical catalogue Strategy is an interface with one implementation per rule, and in a language with first-class functions the interface is "callable taking a total and an order". The intent survives, and about thirty lines of machinery do not.

![Swapping algorithms, publishing changes, representing work, and chaining handlers](images/04_concept_behavioural_interactions.png)

## Observer: The Publisher Stops Naming Its Consumers

The second common behavioural pain is a function that does its job and then notifies four other systems, acquiring a new import each time somebody wants to know about something.

Reading the code below: `place_order` publishes a fact and knows nothing about who listens. The three subscribers register themselves, and adding a fourth requires no change to `place_order` at all.

```python
class OrderEvents:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, handler):
        self._subscribers.append(handler)

    def subscriber_count(self):
        return len(self._subscribers)

    def publish(self, event):
        for handler in self._subscribers:
            handler(event)


events = OrderEvents()

events.subscribe(lambda e: print(f"[email]   confirmation for {e['order_id']}"))
events.subscribe(lambda e: print(f"[loyalty] {int(e['total'] // 100)} points for {e['customer']}"))
events.subscribe(lambda e: print(f"[ledger]  recorded {e['total']}"))


def place_order(order_id, customer, total):
    print(f"order {order_id} saved")
    events.publish({"order_id": order_id, "customer": customer, "total": total})
    return order_id


place_order("A-8841", "asha", 4104.0)
print("subscribers:", events.subscriber_count())
```

```
order A-8841 saved
[email]   confirmation for A-8841
[loyalty] 41 points for asha
[ledger]  recorded 4104.0
subscribers: 3
```

This is the event-driven architecture lesson at the scale of one process, and it carries the same trade-off. The decoupling is real, and the cost is that no single place describes what happens when an order is placed. In a process you can at least list the subscribers; across services you need tracing.

## Choosing Between the Five

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pattern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Problem solved</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The tell</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Real example</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Strategy</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Swap an algorithm chosen at runtime</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Branches vary by a rule or policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pricing, routing, ranking</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Observer</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Notify parties the publisher should not know</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A function calls several unrelated services after its own work</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Domain event consumers</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Command</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Represent a request as an object</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You need to queue, retry, log, or undo an action</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Background job with retry</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>State</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Behaviour depends on lifecycle position</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Illegal transitions are possible and have occurred</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order state machine</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Chain</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pass a request through ordered handlers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A sequence of independent checks</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Request validation, middleware</td>
    </tr>
  </tbody>
</table>

**State** is the most under-applied of the five. Teams model an order's lifecycle as a string column with no rules about transitions, and then discover a shipped order that was later cancelled and refunded twice. Making illegal transitions unrepresentable is stronger than checking for them.

**Command** is worth recognising because it is what makes a queue possible. Once an action is an object with its own data, it can be serialised, retried, and audited, which is precisely what the message queue lesson assumed existed.

![Devika chooses Strategy, Observer, Command, State, or Chain by first identifying the problem the code must solve](images/04_concept_choose_behavioral_pattern.png)

## Command and State, Briefly But Concretely

Two of the five behavioural patterns are less familiar to beginners and worth grounding, because both solve problems this course has already raised.

**Command** turns a request into an object carrying its own data. Once an action is a value rather than a function call, it can be put on a queue, retried after a failure, logged for audit, scheduled for later, or undone. This is precisely what the message queue lesson assumed existed: a message is a command, and the worker executing it is the command's invoker. If you have ever serialised a job to a queue, you have used the pattern whether or not you called it that.

The practical signal that you need it is wanting any of those four verbs, queue, retry, audit, or undo, applied to something that is currently a direct method call.

**State** makes behaviour depend on where an entity is in its lifecycle, and it is the most under-applied pattern in ordinary business software. Teams model an order's lifecycle as a string column, write `if status == "shipped"` in fourteen places, and eventually discover a shipped order that was cancelled and refunded twice because nothing prevented the transition.

The structural fix is to define the legal transitions in one place and make illegal ones raise rather than silently proceed. That is stronger than validation, because validation is something a developer must remember to call and a transition table is something they cannot bypass. It is the same "make the invalid state unrepresentable" instinct as the mess account in Module 3.

## The Cost of Observer, Stated Plainly

Observer is the behavioural pattern most likely to cause an incident, and the reason is worth understanding before you adopt it.

The decoupling is genuine: the publisher stops naming its consumers, and a fifth interested party registers itself. What you give up is the ability to read the flow. In the earlier code block, `place_order` shows nothing about the email, the loyalty points, or the ledger. Understanding what happens when an order is placed requires finding every `subscribe` call, which are deliberately scattered.

Three specific hazards follow. **Cascades**, where a handler publishes another event that triggers a third, produce loops discovered in production. **Ordering** is usually unspecified, so two handlers that quietly depend on running in a particular sequence will eventually run in the other. And **failures in a handler** may be invisible to the publisher, so the order succeeds while the receipt is never sent.

The mitigations are ordinary but must be deliberate: forbid cycles as a rule, do not let handlers depend on each other's effects, and decide explicitly whether a handler failure should surface. In-process observers are easier to reason about than distributed events only because you can at least enumerate the subscribers.

## Behavioural Patterns Trade Directness for Flexibility

The family shares a cost that is worth stating once rather than repeating per pattern.

Every one of these patterns replaces a direct, readable call with an indirection: a lookup, a subscription, a queued object, a transition table. That indirection is what buys the flexibility, and it is also what makes the flow harder to follow in a debugger, because the thing being executed is chosen at runtime rather than written at the call site.

The trade is worth making where change is frequent and worth refusing where it is not. A pricing rule that has changed six times in two years earns its lookup. A calculation that has never changed does not, and wrapping it in a strategy makes it harder to read for a flexibility nobody will use.

## Which of the Five You Will Actually Use

An honest weighting, since the five are not equally common in ordinary application code.

**Strategy** and **Observer** account for the large majority of real uses, and both appear in almost every system that has run for a few years. Learn these two properly and you have most of the family's practical value.

**Chain of Responsibility** is common but usually arrives without being named, as a list of validators or a middleware stack in a web framework. Recognising it is more useful than implementing it, because the framework has typically done so already.

**Command** appears wherever work is deferred, so it is everywhere in systems with background jobs and rare in those without.

**State** is the one most often needed and least often used, which is why it got the emphasis it did above. Systems with a lifecycle almost always benefit from it, and most model that lifecycle as a string column instead.

If you are choosing what to practise, start with Strategy on a rule that has changed twice, then Observer on a function that notifies three services.

## Your Turn

Take a function in your own code that has grown more than three branches and write down, in one phrase, what the branches vary by.

Match that phrase against the five options. Note that the answer is often "none of them", because the branches vary by nothing coherent and the function is simply doing several jobs. That is a cohesion problem from Module 3, not a pattern opportunity, and recognising the difference is the point.

If it is Strategy, do the conversion and hold yourself to the standard in the second code block: the outputs must be identical before and after. Then prove the benefit by adding a new rule without editing any existing line.

Finally, if your system has a lifecycle, an order, a ticket, an application, draw its states and every legal transition, then look at your data model and ask what currently prevents an illegal one. If the honest answer is that nothing does, you have found a bug waiting for a busy day, and the State pattern is the structural fix rather than another validation check.
