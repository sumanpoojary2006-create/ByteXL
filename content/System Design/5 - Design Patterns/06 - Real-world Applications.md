## Introduction

Preeti is asked to describe the checkout in her team's marketplace to a new joiner, and she finds it hard, because the interesting parts are not in one place.

Validation runs as a sequence of independent checks. The discount depends on a policy chosen per customer. The payment gateway is selected per region. The shipping quote comes from whichever courier serves the pincode, each returning a different shape. And when the order completes, four unrelated systems need to know.

Every one of those is a pattern from the previous three lessons, and the value of seeing them together is that real systems apply several at once. The question stops being "which pattern is this" and becomes "where does each one belong".

**Definition:** Patterns earn their place at the `boundaries` and `variation points` of a system, keeping volatile concerns behind stable interfaces so that a change in one place does not propagate through the whole flow.

![Patterns placed at the boundaries and variation points of a working checkout](images/06_intro_preeti_checkout_patterns.png)

## Five Patterns in One Flow

Reading the code below: it is longer than the earlier examples because assembly is the point. Read it in five sections, each marked by a comment, and notice that `checkout` at the bottom is the only function that knows all five exist.

```python
# --- Chain of Responsibility: request validation -------------------------
def has_items(order):
    return None if order["items"] else "cart is empty"


def in_stock(order):
    return None if all(i["stock"] >= i["qty"] for i in order["items"]) else "item out of stock"


def address_present(order):
    return None if order.get("pincode") else "delivery address missing"


CHECKS = [has_items, in_stock, address_present]


def validate(order):
    for check in CHECKS:
        problem = check(order)
        if problem:
            return problem
    return None


# --- Strategy: discount policy ------------------------------------------
DISCOUNTS = {
    "none":    lambda subtotal: 0.0,
    "student": lambda subtotal: round(subtotal * 0.10, 2),
    "festive": lambda subtotal: 100.0 if subtotal > 500 else 0.0,
}

# --- Factory: payment gateway -------------------------------------------
GATEWAYS = {
    "razorpay": lambda: (lambda paise: f"razorpay:{paise}"),
    "stripe":   lambda: (lambda paise: f"stripe:{paise}"),
}

# --- Adapter: carrier quote ---------------------------------------------
def speedex_quote(pincode):
    return {"amt_p": 4900, "days": 3}


def bluedart_quote(pincode):
    return {"rupees": 55.0, "eta_days": 2}


def speedex_adapter(pincode):
    raw = speedex_quote(pincode)
    return {"fee": raw["amt_p"] / 100, "days": raw["days"]}


def bluedart_adapter(pincode):
    raw = bluedart_quote(pincode)
    return {"fee": raw["rupees"], "days": raw["eta_days"]}


# --- Observer: order events ---------------------------------------------
SUBSCRIBERS = []


def publish(event):
    for handler in SUBSCRIBERS:
        handler(event)


SUBSCRIBERS.append(lambda e: print(f"  [email]   receipt for {e['id']}"))
SUBSCRIBERS.append(lambda e: print(f"  [loyalty] {int(e['total'] // 100)} points"))


# --- The flow: the only place that knows all five exist -----------------
def checkout(order, discount, gateway_name, carrier):
    problem = validate(order)
    if problem:
        return f"rejected: {problem}"

    subtotal = sum(i["price"] * i["qty"] for i in order["items"])
    discount_amount = DISCOUNTS[discount](subtotal)
    shipping = carrier(order["pincode"])
    total = round(subtotal - discount_amount + shipping["fee"], 2)

    receipt = GATEWAYS[gateway_name]()(int(total * 100))
    publish({"id": order["id"], "total": total})
    return f"paid {receipt} (arrives in {shipping['days']} days)"


order = {"id": "A-8841", "pincode": "440001",
         "items": [{"price": 250.0, "qty": 2, "stock": 5},
                   {"price": 99.5, "qty": 1, "stock": 2}]}

print(checkout(order, "student", "razorpay", speedex_adapter))
print(checkout(order, "festive", "stripe", bluedart_adapter))
print(checkout({**order, "items": []}, "none", "stripe", speedex_adapter))
```

```
  [email]   receipt for A-8841
  [loyalty] 5 points
paid razorpay:58854 (arrives in 3 days)
  [email]   receipt for A-8841
  [loyalty] 5 points
paid stripe:55450 (arrives in 2 days)
rejected: cart is empty
```

| Section | Pattern | What it makes cheap |
|---|---|---|
| `CHECKS` list | Chain of Responsibility | Adding a validation is appending a function |
| `DISCOUNTS` map | Strategy | A new discount policy is one entry |
| `GATEWAYS` map | Factory | A new payment provider touches no business logic |
| `*_adapter` functions | Adapter | A courier's response shape stops at the boundary |
| `SUBSCRIBERS` list | Observer | A fifth interested system registers itself |

Notice the shape that recurs: **four of the five are a collection of small functions plus one line that selects or iterates.** That is what these patterns look like in a language with first-class functions, and it is considerably less machinery than the classical diagrams imply.

![Where each pattern sits in a checkout flow and which quality it protects](images/06_concept_pattern_placement.png)

## Where Each One Belongs, and Why

The placement is not arbitrary, and the reasoning generalises to any flow.

**Adapters go at external boundaries**, because that is where a shape you do not control meets one you do. The two courier functions are the only code in the system that knows `amt_p` is paise and `rupees` is not.

**Strategies go at variation points owned by the business**, because that is where change arrives on somebody else's schedule. Discounts change when marketing decides; the checkout flow does not.

**Factories go where an external choice is made per request**, which here is the payment gateway selected by region.

**Chains go where a sequence of independent checks exists**, which is validation. Independence is what makes the chain right rather than a single function: each check knows nothing about the others and can be reordered or removed.

**Observers go where one fact interests several parties**, which is order completion. The test is whether the caller needs the outcome. Checkout does not need to know whether the email was sent, which is exactly why it should not wait for it.

## Which Quality Each One Protects

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">System area</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pattern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Quality protected</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The change it makes cheap</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Payment providers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Factory plus Adapter</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Modifiability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Switching provider after a price rise</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Discount rules</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strategy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Modifiability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A campaign designed by marketing on Friday</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order events</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Observer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Extensibility</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A new team wanting to know about orders</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Request validation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Chain of Responsibility</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Testability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adding a fraud check without touching pricing</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Courier integration</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adapter</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Replaceability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adding a second courier for one region</td>
    </tr>
  </tbody>
</table>

The third column is what makes a pattern defensible in review. "We should use a factory" is a proposal; "the gateway changes on the provider's schedule and we want that change to touch one file" is an argument.

## The Assembly Is Also a Design Decision

One point that is easy to miss in the code above. Coupling has not been eliminated; it has been **gathered**. `checkout` knows about all five collaborators, and that concentration is deliberate.

The alternative, where each part finds its own collaborators, spreads the wiring through the system and makes the flow impossible to read. Keeping one function that knows the whole sequence gives you a single place to understand the process and a single place to change its shape, while each individual concern stays replaceable.

This is the same reasoning as the composition root in the architecture module: push the knowledge of what is wired to what into one small, obvious, easily-changed place, rather than distributing it.

## The Same Flow Without Any Patterns

It is worth picturing the alternative, because the comparison is what justifies the structure rather than the structure justifying itself.

Written directly, `checkout` would validate inline with a sequence of `if` statements, branch on customer type to compute the discount, branch on region to construct a gateway, branch on courier to read whichever response shape came back, and then call the email service, the loyalty service, and the ledger in turn.

That version is perfectly readable at first, and it is worth admitting that. For a single courier, one gateway, and no discounts, it would be shorter and clearer than the patterned version, and the previous lesson's argument would apply.

What changes the answer is the number of variation points. This flow has five things that vary on somebody else's schedule: validation rules, discount policy, payment provider, courier, and the set of interested systems. The direct version puts all five in one function, so every one of those five external schedules lands in the same place, and the function accumulates branches from five independent directions at once.

That is the concrete criterion for when assembly like this pays: **not the size of the flow, but the number of independent sources of change running through it.**

## Adding a Sixth Concern

The real test of an arrangement is what a new requirement costs, so trace one through.

Suppose fraud screening must run before payment, calling an external service that returns a risk score, and orders above a threshold must be held for review.

In the patterned version the work is bounded and obvious. The external call gets an adapter, because the vendor's response shape should not spread. The screening becomes a check in `CHECKS`, or a step between validation and payment if it needs the total. The hold outcome becomes a third return path alongside rejected and paid. Nothing about discounts, couriers, or gateways is touched, and none of their tests need rerunning for reasons related to fraud.

In the direct version, the same requirement lands in the middle of the function that also computes discounts and selects gateways, which means the diff touches code the change has nothing to do with, and the review must consider whether pricing still works.

The difference is not elegance. It is that one change stayed inside one boundary, which is the entire return on the arrangement, and it is measurable as the number of files a reviewer must read.

## Reading This Code Six Months Later

One last consideration, since the arrangement above is optimised for change and change is not the only thing that happens to code.

The five sections are readable in isolation, which is the benefit, and the flow is only visible in `checkout`, which is the cost. A new joiner asked how checkout works should be pointed at that function first and told that everything above it is a menu of options rather than a sequence.

Two habits make that easier. Keep the assembly function short enough to read on one screen, so the whole process is visible at once. And name the collections for what they hold rather than for the pattern, `DISCOUNTS` rather than `DISCOUNT_STRATEGIES`, since the reader cares what is inside, not which catalogue entry inspired it.

## Your Turn

Take a flow you know well, a checkout, an admission, a claim, a booking, and draw it end to end on one page.

Mark two kinds of point: every place an external party is involved, which are your boundaries, and every place a business rule could change without the surrounding code changing, which are your variation points.

For each mark, write the change you are protecting against in concrete terms: "the courier changes", "finance revises the discount", "a fourth team wants to know when an order ships". A mark with no plausible change attached does not need a pattern.

Finally, pick the mark whose change is most likely within the next year and check what the code does there today. Count the files that change. If the answer is more than two, you have found the one place in the flow where a pattern would pay for itself, and you have the argument to justify it, which is what the next lesson is about resisting everywhere else.
