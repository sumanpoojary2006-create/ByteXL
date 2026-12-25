## Introduction

Vivek is three months into his first job, working on the payroll system of a mid-sized IT services company, and he is losing an argument he does not understand.

His change is small: payroll must now be exportable as a Markdown table, because the finance team pastes it into a wiki. He finds `ReportExporter.export`, which already handles CSV and TSV through an `if` chain, and adds a third branch. The logic is correct and the output is right.

His reviewer rejects it, and the comment says only "OCP". Vivek looks it up, finds "software entities should be open for extension but closed for modification", and is no wiser. It sounds like a rule against editing files, which cannot be right, because editing files is the job.

What the reviewer meant is concrete, and it takes one sentence to say properly: every time anyone adds an export format, they edit a function that every existing format already depends on, so a mistake in the Markdown branch can break the CSV that goes to the bank. There have been four such incidents in two years. The principle is a compressed name for that experience, and the compression is why it sounds like nonsense to someone who has not had the experience yet.

**Definition:** `SOLID` is a set of five object-oriented design principles, Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion, each of which names a specific way that code becomes expensive to change, along with the structural move that avoids it.

![Vivek learns why adding Markdown by editing a shared export switchboard puts the existing bank CSV at risk](images/06_intro_vivek_ocp_export.png)

## S: Single Responsibility

The usual phrasing is "a class should have one reason to change", and the usual misreading is "a class should do only one thing", which is too vague to act on. Robert Martin later sharpened it, and the sharpened version is the useful one: **a module should be answerable to one actor**, one person or role in the business who can demand a change.

Consider a `Payslip` class that calculates net pay, formats the payslip for printing, and saves it to the database. Three actors can demand a change: the finance controller when tax rules change, the HR head when the layout changes, and the database administrator when storage changes. Three actors means three independent streams of change arriving at one file, which means three chances of one team's change breaking another team's feature, and three teams needing to review each other's work.

The reason to prefer the actor formulation is that it gives you an answer when two responsibilities seem related. Calculating gross pay and calculating tax both sound like "pay calculation", but if the finance controller sets one and a government notification sets the other, they are two responsibilities regardless of how similar they look.

## O: Open for Extension, Closed for Modification

The principle says a module should let you add new behaviour without editing its existing source.

Vivek's exporter fails it plainly. Reading the code below: every format lives inside one method, so adding a format means editing code that the other formats run through.

```python
class ReportExporter:
    def export(self, rows, fmt):
        if fmt == "csv":
            head = ",".join(rows[0].keys())
            body = "\n".join(",".join(str(v) for v in r.values()) for r in rows)
            return head + "\n" + body
        elif fmt == "tsv":                            # a third format means editing here again
            head = "\t".join(rows[0].keys())
            body = "\n".join("\t".join(str(v) for v in r.values()) for r in rows)
            return head + "\n" + body
        else:
            raise ValueError(f"unsupported format: {fmt}")

rows = [{"name": "Asha", "hours": 168}, {"name": "Bilal", "hours": 152}]
print(ReportExporter().export(rows, "csv"))
print()
print(ReportExporter().export(rows, "tsv"))
```

```
name,hours
Asha,168
Bilal,152

name	hours
Asha	168
Bilal	152
```

Reading the code below: the same behaviour, restructured so that a format is a class rather than a branch. `write_report` is now closed, nobody will edit it again, while the set of formats is open, since a new one is a new file that touches nothing.

```python
from typing import Protocol

class Exporter(Protocol):
    def export(self, rows: list[dict]) -> str:
        """Render rows as text. Never raises for a non-empty, uniform rows list."""

class DelimitedExporter:                       # covers CSV and TSV without a branch
    def __init__(self, sep):
        self.sep = sep

    def export(self, rows):
        head = self.sep.join(rows[0].keys())
        body = "\n".join(self.sep.join(str(v) for v in r.values()) for r in rows)
        return head + "\n" + body

class MarkdownExporter:                        # Vivek's change: a new file, no edits
    def export(self, rows):
        keys = list(rows[0].keys())
        head = "| " + " | ".join(keys) + " |"
        rule = "|" + "|".join("---" for _ in keys) + "|"
        body = "\n".join("| " + " | ".join(str(r[k]) for k in keys) + " |" for r in rows)
        return "\n".join([head, rule, body])

def write_report(rows, exporter: Exporter) -> str:   # closed: never edited again
    return exporter.export(rows)

rows = [{"name": "Asha", "hours": 168}, {"name": "Bilal", "hours": 152}]
print(write_report(rows, DelimitedExporter(",")))
print()
print(write_report(rows, MarkdownExporter()))
```

```
name,hours
Asha,168
Bilal,152

| name | hours |
|---|---|
| Asha | 168 |
| Bilal | 152 |
```

| Move | What it buys |
|---|---|
| Formats become classes | A new format cannot break an existing one, because it shares no code path |
| `Exporter` Protocol | The contract every format must honour, stated once |
| `DelimitedExporter(sep)` | Two former branches collapse into one class parameterised by real data, not by a mode flag |
| `write_report` takes an exporter | The decision moves to the caller, which is the only place that knows what is wanted |

One caution, since this is the principle most often over-applied. Open/Closed is worth paying for along an axis that has *already* varied. Formats have varied three times, so formats deserve extension points. Guessing at future axes and building extension points for all of them produces a codebase where every behaviour is a plugin and nothing can be read straight through. Wait for the second variation, build for the third.

## L: Liskov Substitution

Barbara Liskov's principle says that any object of a subtype must be usable wherever the supertype is expected, without the caller needing to know the difference. It is the deepest of the five and the one with real teeth, because violations pass every compiler and type checker and fail in production.

Reading the code below: `UpiPayment` is a perfectly valid subclass by the rules of the language. It also removes a capability the parent promised, so any code written against `Payment` is now conditionally wrong.

```python
class Payment:
    def refund(self, amount):
        return f"refunded {amount}"

class UpiPayment(Payment):
    def refund(self, amount):
        raise NotImplementedError("UPI refunds are not supported")   # withdraws a promise

def close_order(payment, amount):
    return payment.refund(amount)

for payment in [Payment(), UpiPayment()]:
    label = type(payment).__name__
    try:
        print(label, "->", close_order(payment, 500))
    except NotImplementedError as exc:
        print(label, "-> broke the contract:", exc)
```

```
Payment -> refunded 500
UpiPayment -> broke the contract: UPI refunds are not supported
```

The damage is not the exception, it is what the exception forces. Every caller of `refund` must now check what kind of payment it holds, which reintroduces exactly the type-branching that inheritance was supposed to remove, in every caller rather than in one place.

The practical rules that follow from Liskov are worth memorising, because they are checkable by inspection. A subtype **may not strengthen a precondition**, so if the parent accepts any positive amount, the child may not demand amounts under a thousand. A subtype **may not weaken a postcondition**, so if the parent guarantees a refund, the child may not silently skip it. A subtype **may not raise new categories of exception** the parent did not declare. And a subtype **must preserve the parent's invariants**.

The fix here is not clever code, it is honest modelling: if not all payments can be refunded, then "refundable" is a separate capability rather than a property of all payments, and the type hierarchy should say so. Most Liskov violations are a wrong model wearing an inheritance keyword.

## I: Interface Segregation

No client should be forced to depend on methods it does not use.

Consider an `EmployeeSystem` interface with `calculate_pay`, `save`, `report_hours`, and `send_payslip`. A read-only dashboard that only wants `report_hours` now depends on payroll calculation and email delivery. When the payslip signature changes, the dashboard recompiles, gets reviewed, and gets redeployed, for a method it never calls.

Fat interfaces spread change. The remedy is several small interfaces named after the client's need rather than the provider's capability: `HoursReporter`, `PayCalculator`, `PayslipSender`. One class may implement all three, and no client is coupled to more than it uses.

This is also why the `MessageSender` protocol in the previous lesson had exactly one method. The vendor's library had forty; the application needed one, so the contract has one.

## D: Dependency Inversion

Two statements, and the second is the one people forget. High-level modules should not depend on low-level modules, both should depend on abstractions. And abstractions should not depend on details, details should depend on abstractions.

The word "inversion" refers to what happens to the arrow. Ordinarily payroll logic depends on a PostgreSQL repository class, so the business rules point at the database. Invert it, and payroll defines the interface it needs, `EmployeeRepository`, and the PostgreSQL class implements it. The business rule now owns the contract, and the database is a plug-in to it. The arrow between them has been turned around, which is why the important half of the principle is the second sentence: **the abstraction belongs to the high-level module, not to the low-level one.**

An interface defined in terms of what the database can do, with methods like `run_query`, is not dependency inversion, it is the same dependency wearing a Protocol. An interface defined in terms of what payroll needs, `employees_active_in(month)`, is.

This is distinct from dependency injection, which people often conflate with it. Injection is the mechanism, passing a collaborator in rather than constructing it. Inversion is the direction of the design dependency. You can inject a concrete class and gain nothing but testability; you have only inverted when the abstraction is expressed in the language of the caller.

![Vivek applies three contract tests for Liskov substitution, interface segregation, and dependency inversion](images/06_concept_lsp_isp_dip_contract_tests.png)

## SOLID at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Principle</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The pain it names</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The move</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Single Responsibility</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Three teams' changes collide in one file</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One module per actor</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Open/Closed</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adding a case risks breaking existing ones</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">New behaviour as a new class, not a new branch</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Liskov Substitution</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Callers must check the concrete type</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Subtypes keep every promise of the parent</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Interface Segregation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Clients redeployed for methods they never call</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Small interfaces named for the client's need</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Dependency Inversion</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Business rules chained to a vendor or a database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The caller defines the interface; details implement it</td>
    </tr>
  </tbody>
</table>

![Vivek examines the five SRP, OCP, LSP, ISP, and DIP pillars supporting an adaptable system](images/06_concept_solid_pillars.png)

## When SOLID Becomes Ceremony

Worth saying plainly, because the failure mode is common and rarely taught. SOLID applied without judgement produces codebases with three hundred single-method classes, an interface for every class, a factory for every interface, and a dependency injection container wiring it all together, in which no reader can trace a request from entry to database without twenty file jumps. That code satisfies all five principles and is harder to change than the mess it replaced, which means it has failed at the only thing the principles exist for.

The principles are answers to pains. If a module has one actor, it does not need splitting. If a behaviour has never varied, it does not need an extension point. If a dependency is a standard library function that will outlive your career, it does not need inverting. The discipline is to apply each principle where its specific pain is present or clearly coming, and the honest way to know is to look at the last six months of commits: the files that changed most often, for the most different reasons, are exactly where SOLID pays, and the files nobody has touched since they were written are where it costs.

## Your Turn

Take the largest class in a project of yours and audit it against all five, writing one line per principle rather than a general impression.

For **S**, list the real-world actors who could demand a change to it, by role. Two or more is your answer. For **O**, find the longest `if`/`elif` chain on a type or a mode string and ask whether that chain has grown in the last year; if it has, it is an axis of variation asking for classes. For **L**, look at any subclass and check whether any method raises where the parent did not, returns `None` where the parent promised a value, or rejects inputs the parent accepted. For **I**, pick one caller and count how many of the class's public methods it actually uses. For **D**, list the imports and mark which ones name a specific vendor, driver, or framework inside code that expresses business rules.

Then do the part that keeps this from becoming ceremony: for each violation you found, write the concrete incident it would cause or has already caused. "Adding a format could break the bank CSV" is a reason. "It violates OCP" is not, and a reviewer who says only that, as Vivek's did, has not yet explained anything. The next lesson generalises all five into the single habit they are approximations of.
