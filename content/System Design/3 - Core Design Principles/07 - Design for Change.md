## Introduction

Shalini's company sells inventory software to retailers in India, and after four years it is doing well enough that the founders sign a deal in Sri Lanka.

The engineering estimate for the change is two weeks. It takes five months.

Nothing in the code is broken. The problem is that four years of entirely reasonable decisions have hardened into an assumption nobody wrote down: there is one country. The tax rate is a constant named `GST_RATE`. Prices are formatted with a rupee symbol in eleven places. Phone number validation expects ten digits. The financial year runs April to March, in the reporting code, in the database, and in three scheduled jobs. Invoice numbering follows a format the Indian tax authority requires. None of these were mistakes when written. Each was the simplest correct thing at the time.

Here is the part worth sitting with. Shalini could not have prevented this by being more careful, because the alternative, writing every one of those as a configurable multi-country abstraction in year one, would have been speculative work for a market that did not exist, and would have slowed the four years that made the company successful enough to expand. There was no version of this story where the cost is zero.

What there is, is a version where the cost is two weeks instead of five months, and the difference is not foresight about *what* would change. It is a habit about *where* to let assumptions live.

**Definition:** `Design for change` is the practice of identifying which parts of a system are likely to vary, isolating each behind a boundary so that variation is absorbed in one place, while deliberately declining to build flexibility for variation that has no evidence behind it.

![Shalini chooses a path between hardened India-specific assumptions and speculative overengineering while expanding to Sri Lanka](images/07_intro_shalini_country_change.png)

## The Two Failure Modes, and Why Both Are Common

Every design sits between two ways of getting this wrong, and teams tend to oscillate between them rather than find the middle.

**Rigidity** is Shalini's problem: assumptions baked so deeply that a foreseeable business change costs a rewrite. It comes from writing whatever is simplest today with no thought about which of today's facts are permanent.

**Speculative generality** is the opposite: a configurable, pluggable, abstracted framework for requirements that never arrive. It costs real money too, in indirection nobody can read, extension points nobody uses, and a codebase where following one request means twenty file jumps. Its slogan is YAGNI, you aren't gonna need it, and the reason the slogan exists is that engineers who have been burned by rigidity overcorrect reliably.

Both failures come from the same missing step, which is refusing to make an explicit judgement about what is likely to vary. Rigidity assumes nothing will. Speculative generality assumes everything might. The engineering is in the estimate between them.

## How to Actually Know What Will Change

This is the part that separates the principle from a platitude, and there are four honest sources of evidence.

**Version control history.** The single best predictor of what will change is what has changed. Run `git log` and count commits per file over a year. Files at the top of that list are volatile by demonstration rather than by guess, and they are where flexibility pays. Files at the bottom, untouched in three years, do not need extension points however clever the extension point would be.

**The nature of the fact.** Ask where a fact comes from. Facts set by a government, a vendor, a competitor, or a marketing department change on their timescale, not yours: tax rates, pricing, discount rules, message templates, integration partners, compliance formats. Facts arising from the domain itself change slowly or never: an invoice has a total, an order has a customer, a payment either succeeded or did not. **Volatility follows ownership.** If someone outside your team can change their mind about it, it will change.

**The roadmap and the sales pipeline.** The Sri Lanka deal was in a founder's head for eighteen months before it reached engineering. Being in the room where deals are discussed is a technical skill, because half of design-for-change is knowing which changes are actually coming.

**The exceptions in requirements.** From the requirements module: any statement containing "currently", "for now", "in India", or "for our first customer" is an announcement that a variation exists and is being deferred. Those adverbs are free intelligence and are usually ignored.

## Encapsulate What Varies

The central technique, and the one the Gang of Four put at the front of their book, is a single sentence: **identify the aspects that vary and separate them from what stays the same.**

Notice how much of this module has been that sentence in different clothes. Encapsulation hides internals so their form may vary. Interfaces let implementations vary. Open/Closed lets behaviour vary by addition. Dependency inversion lets infrastructure vary under stable business rules. They are five doors into one room.

The practical form is a **seam**: a place where behaviour can be substituted without editing surrounding code. Reading the code below: the country is not a variable at all, it is spread between a module constant and a hard-coded string in the return value, so there is nowhere to substitute anything.

```python
GST_RATE = 0.18

def invoice_total(amount):
    tax = round(amount * GST_RATE, 2)
    return f"INR {round(amount + tax, 2)}"      # currency baked into the output

print("Nagpur customer:", invoice_total(1000.0))
print("Colombo customer:", invoice_total(1000.0))
```

```
Nagpur customer: INR 1180.0
Colombo customer: INR 1180.0
```

Reading the code below: the varying facts are gathered into one object that names them, and the parameter carries the old behaviour as its default, so not one existing caller changes. That default is what makes this a two-hour change rather than a two-week one.

```python
class Region:
    def __init__(self, name, currency, tax_rate):
        self.name = name
        self.currency = currency
        self.tax_rate = tax_rate

INDIA = Region("India", "INR", 0.18)            # the assumption, now written down
SRI_LANKA = Region("Sri Lanka", "LKR", 0.15)

def invoice_total(amount, region=INDIA):        # the seam, defaulting to today's behaviour
    tax = round(amount * region.tax_rate, 2)
    return f"{region.currency} {round(amount + tax, 2)}"

print("Nagpur customer:", invoice_total(1000.0))
print("Colombo customer:", invoice_total(1000.0, SRI_LANKA))
```

```
Nagpur customer: INR 1180.0
Colombo customer: LKR 1150.0
```

| Move | Why it matters |
|---|---|
| `Region` groups facts that vary together | Currency and tax rate change for the same reason; splitting them into two parameters would scatter one decision |
| `INDIA` as a named constant | The unstated assumption becomes a visible, greppable object |
| `region=INDIA` default | Existing callers are untouched, so the change is safe to merge on a Friday |
| Currency out of the format string | Presentation stops encoding a business fact |

The wider lesson is in that last row. Shalini's five months were not spent on tax arithmetic. They were spent finding rupee symbols in eleven templates, in a PDF generator, in two email bodies, and in a mobile app, because a business fact had leaked into places whose job was formatting.

![Shalini protects a stable retail core behind replaceable tax, currency, phone, financial-year, and invoice-format edges](images/07_concept_stable_core_changeable_edges.png)

## Techniques Beyond the Function

At larger scales the same instinct takes different forms, and these are worth having names for.

- **Configuration over constants.** Facts owned by someone outside engineering belong in configuration, not in source. The test is whether changing it should require a deployment.
- **Composition over inheritance.** Behaviour assembled from parts can be recombined at runtime; behaviour fixed by a class hierarchy is decided at authoring time. Inheritance is the earliest possible binding of a decision, which is why it is the least flexible way to vary behaviour.
- **Anti-corruption layer.** When integrating with an external system, translate its concepts into yours at the boundary rather than letting its vocabulary spread inward. This is what stops a vendor's data model from becoming your data model, and it is the difference between changing a provider in a day and in a quarter.
- **Feature flags.** A switch that separates deploying code from releasing behaviour, so new behaviour can be turned on for one customer and off in seconds if it misbehaves. Flags are also debt: every one is a branch in production, and a codebase with two hundred stale flags has traded one rigidity for another.
- **Versioned interfaces.** When others depend on your contract, changing it in place breaks them. Adding `v2` beside `v1` lets change happen without coordination, which at system scale is the only kind of change that actually completes.

Underlying all of them is the **last responsible moment**: defer a decision until the cost of deferring exceeds the cost of deciding, and no longer. Deciding early with poor information is how Shalini got a rupee symbol in eleven templates. Deferring past the responsible moment is how a team ends up with three incompatible half-built abstractions and no product.

## What Is Likely to Change, and What Is Not

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Likely to vary</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Because</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Unlikely to vary</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tax rates, pricing, discounts</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Owned by governments and marketing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">That an invoice has a total</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Third-party providers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prices rise, companies fold</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">That a message needs a recipient</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Report formats, message wording</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whoever reads them keeps asking</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">That an order belongs to a customer</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Geography, currency, locale</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Growth is the point of the business</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">That a payment succeeded or did not</td>
    </tr>
  </tbody>
</table>

The right column is not a promise; it is a bet with much better odds. Domain concepts do occasionally change, and when they do the change is genuinely expensive, which is precisely why they are the things you should model carefully and then leave alone.

## Your Turn

Run `git log --format=%n --name-only | sort | uniq -c | sort -rn | head -20` on a repository you have worked in for at least six months. That command prints your twenty most-changed files, which is an empirical map of where change actually arrives.

Look at the top five and ask, for each, *why* it keeps changing. If the answer is that it holds a fact somebody outside engineering owns, that fact wants to be configuration or a policy object. If the answer is that it collects several unrelated responsibilities, it wants splitting, and you already have the tools from the earlier lessons. If the answer is that it is a genuinely central piece of the domain that is still being understood, leave it and keep it well tested.

Then do the reverse and more uncomfortable half. Find a place in your code where you built flexibility that has never been used: a strategy with one strategy, an interface with one implementation, a configuration key nobody has ever set to anything but the default. Delete it and watch nothing break. Doing both exercises in the same afternoon is what calibrates the judgement this lesson is about, because designing for change is not a bias toward flexibility, it is the ability to spend it where it returns. The next lesson gives you the vocabulary for spotting the places that need attention without waiting for a five-month migration to point them out.
