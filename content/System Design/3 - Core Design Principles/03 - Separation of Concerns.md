## Introduction

Priyanka maintains her college's placement portal, and the placement officer asks for something modest: a CSV of eligible students, to email to a visiting company.

There is no function that answers the question "is this student eligible". The rule exists, and it exists inside the function that draws the HTML table, in the middle of a loop that is also building table rows. To produce a CSV, Priyanka copies the condition into a second function.

Two weeks later the placement cell relaxes the attendance requirement from 75 percent to 70. Priyanka updates the portal, checks the page, and confirms it looks right. The CSV she wrote is a separate function and nobody remembers it exists. A company receives a shortlist generated under the old rule, and eleven students who are now eligible are not on it. Two of them find out and complain, correctly.

The rule was not wrong. It was in the wrong *place*: welded to the job of producing HTML, when it had nothing to do with HTML at all. Two entirely different kinds of thinking, what makes a student eligible and how a table is drawn, occupied the same eight lines, so neither could be used or changed without the other.

**Definition:** `Separation of concerns` is the design principle that each distinct area of interest in a system, such as business rules, data storage, presentation, and security, should be handled by a separate part, so that each can be understood, changed, and reused without disturbing the others.

![Priyanka updates an eligibility rule in the portal but a forgotten CSV copy still excludes eleven students](images/03_intro_priyanka_duplicated_rule.png)

## A Concern Is a Kind of Reason to Change

A "concern" sounds vague until you attach it to something measurable. The workable version: **a concern is a distinct reason the code might have to change, arising from a distinct source.**

In Priyanka's portal there are at least three, and each has a different owner in the real world:

- **The eligibility rule** changes when the placement cell changes policy. Owner: the placement officer.
- **The HTML presentation** changes when the college redesigns the portal. Owner: whoever handles the website.
- **The data access** changes when the student records move from one database to another. Owner: the IT department.

Three sources, three timelines, three sets of people. Mixing them in one function means every one of those three unrelated events lands in the same place, and each change risks the other two. That is what happened: a policy change, made correctly, silently invalidated a report.

This gives you a way to find concerns rather than guess at them. Look at a block of code and ask who in the real world could cause it to change. If the answers are different people in different departments, you are looking at more than one concern.

## The Rule Trapped Inside the Page

Reading the code below: the loop mixes two things that have no relationship. The `if` line is placement policy, expressed as arithmetic. The `append` lines are HTML. There is no way to reach the first without executing the second.

```python
students = [
    {"name": "Asha", "cgpa": 8.2, "backlogs": 0, "attendance": 88},
    {"name": "Bilal", "cgpa": 6.4, "backlogs": 1, "attendance": 91},
    {"name": "Chitra", "cgpa": 7.9, "backlogs": 0, "attendance": 71},
]

def placement_page(students):
    rows = []
    for s in students:
        if s["cgpa"] >= 7.0 and s["backlogs"] == 0 and s["attendance"] >= 75:  # policy
            rows.append(f"  <tr><td>{s['name']}</td><td>Eligible</td></tr>")   # presentation
        else:
            rows.append(f"  <tr><td>{s['name']}</td><td>Not eligible</td></tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"

print(placement_page(students))
```

```
<table>
  <tr><td>Asha</td><td>Eligible</td></tr>
  <tr><td>Bilal</td><td>Not eligible</td></tr>
  <tr><td>Chitra</td><td>Not eligible</td></tr>
</table>
```

Three consequences follow, and they are the standard consequences of mixing concerns everywhere, not just here. The rule cannot be reused, so the CSV had to copy it. The rule cannot be tested without producing HTML and reading strings back out. And the rule cannot be *found*: a new developer asked "what makes a student eligible?" has to know to look inside a function whose name promises a page.

## Pulling the Concerns Apart

Reading the code below: the change is small and the leverage is large. The rule becomes a named function that returns a boolean and knows nothing about output. The two renderers know about output and nothing about policy. The thresholds move into one named structure, so a policy change has exactly one address.

```python
students = [
    {"name": "Asha", "cgpa": 8.2, "backlogs": 0, "attendance": 88},
    {"name": "Bilal", "cgpa": 6.4, "backlogs": 1, "attendance": 91},
    {"name": "Chitra", "cgpa": 7.9, "backlogs": 0, "attendance": 71},
]

ELIGIBILITY = {"min_cgpa": 7.0, "max_backlogs": 0, "min_attendance": 75}   # policy, in one place

def is_eligible(student, rule=ELIGIBILITY):        # business rule: no HTML, no CSV, no database
    return (student["cgpa"] >= rule["min_cgpa"]
            and student["backlogs"] <= rule["max_backlogs"]
            and student["attendance"] >= rule["min_attendance"])

def render_html(students):                          # presentation only
    rows = [f"  <tr><td>{s['name']}</td><td>{'Eligible' if is_eligible(s) else 'Not eligible'}</td></tr>"
            for s in students]
    return "<table>\n" + "\n".join(rows) + "\n</table>"

def render_csv(students):                           # a second presentation, same rule
    lines = ["name,eligible"]
    lines += [f"{s['name']},{'yes' if is_eligible(s) else 'no'}" for s in students]
    return "\n".join(lines)

print(render_html(students))
print()
print(render_csv(students))
print()
print("Eligible count:", sum(1 for s in students if is_eligible(s)))
```

```
<table>
  <tr><td>Asha</td><td>Eligible</td></tr>
  <tr><td>Bilal</td><td>Not eligible</td></tr>
  <tr><td>Chitra</td><td>Not eligible</td></tr>
</table>

name,eligible
Asha,yes
Bilal,no
Chitra,no

Eligible count: 1
```

| What changed | Effect |
|---|---|
| `is_eligible` extracted | The rule has a name, so it can be searched for, tested, and reused |
| `ELIGIBILITY` named | A policy change is a one-line edit with one place to audit |
| `render_csv` added | A whole new output, and the rule was not touched |
| The final `sum(...)` line | A third use, a count, obtained for free without a third copy |

Notice what the last line demonstrates. Once a concern is separated, uses of it appear that nobody planned for. Priyanka's dashboard, her audit report, and her email to the department can all now ask the same question and get the same answer, which is precisely the property that was missing when eleven students were left off a shortlist.

## Separation Happens at Every Scale

The principle is not only about functions. It repeats at each level of a system, and recognising it in its various costumes is useful.

**Within a function**, it means a function either decides something or does something, not both. A function that computes a discount and also writes to the database is two concerns in one body.

**Between classes**, it is the previous lesson's cohesion, seen from the outside.

**Between layers**, it is the familiar three-layer arrangement: a presentation layer that only formats and accepts input, a business logic layer that only applies rules, and a data access layer that only reads and writes storage. The discipline that makes it real is a dependency rule, presentation may call business logic, business logic may call data access, and nothing calls upward. The moment a business rule imports an HTML helper, the layering is decorative.

**Between systems**, it is the module boundary that Module 4 of this course is about. A payments service and a catalogue service are separated concerns at the scale of whole programs.

The most familiar named application of the principle is **Model-View-Controller**: the model holds data and rules, the view presents, the controller translates user actions into model operations. Every web framework you meet is some variation on it, and every variation is fundamentally this lesson applied to one particular kind of program.

![Priyanka separates presentation, business rules, data, and infrastructure while observability crosses every layer](images/03_concept_separated_concerns.png)

## The Honest Difficulty: Cross-Cutting Concerns

Here is the part that textbooks tend to skip, and it is where separation of concerns stops being easy.

Some concerns refuse to sit in a layer. Logging, authentication, authorisation, caching, transactions, error handling, auditing, and metrics are needed at *every* layer, in nearly every function. They are called **cross-cutting concerns**, and the naive response, writing a log line and an authorisation check into every method, is exactly the mixing this lesson forbids, only now spread across the entire codebase instead of one function.

Real systems handle them with mechanisms that let the concern be applied from the outside:

- **Decorators**, which wrap a function with behaviour without editing it.
- **Middleware**, a pipeline every request passes through, where authentication and logging live once for the whole application.
- **Interceptors or aspects**, in languages built for it, which attach behaviour to whole categories of method by rule.
- **Context objects**, which carry the current user or request identifier so that deeper layers need not each fetch it.

The unifying idea is that the cross-cutting concern gets one home and is *applied* to many places, rather than being copied into them. That is separation of concerns holding even when the concern genuinely does touch everything, and it is the design behind the request pipeline in every web framework you will use.

## Separation of Concerns at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Concern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Answers the question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Changes when</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Must not know about</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Presentation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How is it shown?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The interface is redesigned</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tables, queries, storage</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Business logic</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is true and allowed?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Policy or the domain changes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">HTML, JSON, SQL dialects</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Data access</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where is it kept?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Storage or schema changes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Screens, user wording</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Cross-cutting</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who did it, and was it logged?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Policy, audit, or ops needs change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The specifics of any one feature</td>
    </tr>
  </tbody>
</table>

A caution against over-applying this. Separation has a cost: more files, more indirection, and a longer path from a symptom to its cause. For a fifty-line script that will be run twice and deleted, three layers are ceremony. The signal that separation has become worth its cost is repetition of *reasons to change*: the second time a policy change forces you to edit a presentation function, the concern deserves its own home. Not before.

## Your Turn

Find a function in your own code that is longer than about thirty lines, and annotate it line by line with a single letter: `P` for presentation, `B` for business rule, `D` for data access, `X` for cross-cutting work such as logging or permission checks.

If the letters come out in clean blocks, the function is doing several things in sequence and splitting it is mechanical. If they are interleaved, `B`, `P`, `B`, `P`, as Priyanka's loop was, the concerns are genuinely tangled and untangling them is the exercise worth doing.

Extract the `B` lines into their own function that returns a value and prints nothing. Then prove the separation earned something: write a second, different consumer of that function, a count, a CSV, a different message, and confirm you did not have to copy a single rule to do it. Finally, change one threshold in the rule and count how many places you edited. If the answer is one, you have this principle. If it is two, find the copy, because a second copy is exactly what put eleven students on the wrong side of a shortlist, and the next lesson is about the contract that keeps such copies from forming in the first place.
