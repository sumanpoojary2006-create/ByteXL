## Introduction

Nandini is reviewing a pull request on the billing code of a bus ticketing site, and she spots two functions that are character-for-character identical apart from their names. One computes the student discount, one computes the senior citizen discount, and both return ten percent.

She leaves the review comment that any conscientious developer would leave: this is duplication, merge them. The author agrees. One function, one parameter naming the kind of passenger, two call sites updated. The pull request is cleaner by six lines and everyone is satisfied.

Four months later the transport department revises its concession policy. Senior citizens now get fifteen percent, capped at two hundred rupees. Students stay at ten percent with no cap. The merged function grows a branch. Two months after that, a first-order promotion is added for students and a coupon scheme for seniors, and the function grows two more parameters and four more branches. It is now forty lines long, takes four arguments, and a change to the student rule requires a developer to read and understand the senior rule to be sure they have not broken it.

The two functions were never the same function. They were two different policies, set by two different authorities, that happened to produce the same number in the year they were written. Nandini deduplicated a coincidence, and coincidences drift apart.

**Definition:** `DRY`, or Don't Repeat Yourself, states that every piece of knowledge must have a single, unambiguous, authoritative representation within a system. It is a principle about duplicated *knowledge*, not about duplicated *characters*.

![Nandini merges two identical ten-percent discounts that later evolve into different policies and tangled branches](images/05_intro_nandini_coincidental_duplication.png)

## The Principle Is Misquoted Almost Universally

Andy Hunt and Dave Thomas wrote the definition above, and the word doing the work is **knowledge**. Almost every classroom restatement drops it and leaves "don't write the same code twice", which is a different rule, and a worse one.

The distinction is worth making concrete. Two pieces of code represent the same knowledge when a single fact about the world would force both to change. Two pieces of code merely look alike when they would change independently, for reasons decided by different people.

Nandini's two functions failed this test in the clearest possible way. The student rate is set by one policy. The senior rate is set by another. There is no fact that changes both, which is precisely what the following four months demonstrated. Meanwhile, real knowledge duplication in that same codebase, the fact that rupee amounts are rounded to two decimal places, appeared in a dozen places and nobody noticed, because rounding calls do not look alike enough to trip the pattern-matching part of a reviewer's brain.

**Duplication of appearance is easy to see and often harmless. Duplication of knowledge is hard to see and always expensive.** DRY is a call to hunt the second kind, and most developers spend their effort on the first.

![Nandini contrasts duplicated knowledge needing one authoritative source with coincidentally similar policies that should remain separate](images/05_concept_knowledge_vs_coincidence.png)

## Watching a Wrong Merge Grow

Reading the code below: this is the pull request Nandini approved. The condition treats two policies as one because they agree numerically today.

```python
def discount(amount, kind):
    if kind in ("student", "senior"):        # "the same rule", or so it looked
        return round(amount * 0.10, 2)
    return 0.0

print("Student on 1800:", discount(1800.0, "student"))
print("Senior  on 1800:", discount(1800.0, "senior"))
```

```
Student on 1800: 180.0
Senior  on 1800: 180.0
```

Reading the code below: the same function six months later, after two independent policy changes. Nothing here is badly written. Each branch was added correctly, by a careful person, under the constraint that the merge imposed.

```python
def discount(amount, kind, is_first_order=False, has_coupon=False):
    if kind == "student":
        if is_first_order:
            return round(amount * 0.15, 2)
        return round(amount * 0.10, 2)
    if kind == "senior":
        capped = min(amount * 0.15, 200.0)
        if has_coupon:
            capped = min(amount * 0.20, 200.0)
        return round(capped, 2)
    return 0.0

print("Student on 1800:", discount(1800.0, "student"))
print("Senior  on 1800:", discount(1800.0, "senior"))
```

```
Student on 1800: 180.0
Senior  on 1800: 200.0
```

Look at what the merge actually produced. The two policies share no logic at all now, only a function name and a dispatching `if`. The parameters `is_first_order` and `has_coupon` are meaningless to half the callers, so every caller must pass arguments that do not apply to it. That is **control coupling** from the cohesion lesson, arrived at honestly: the caller is now steering the callee's internal branching. And the two rules are joined at the hip in review and in testing, so a change to student pricing touches a function that seniors depend on.

## The Same Behaviour, With the Real Duplication Removed

Reading the code below: the two policies go back to being two functions, each readable on its own. What gets extracted instead is `to_rupees`, which represents a genuine single piece of knowledge, how this system renders money.

```python
def to_rupees(value):                       # one fact: money is 2 decimal places here
    return round(value, 2)

def student_discount(amount, is_first_order=False):
    rate = 0.15 if is_first_order else 0.10
    return to_rupees(amount * rate)

def senior_discount(amount, has_coupon=False):
    rate = 0.20 if has_coupon else 0.15
    return to_rupees(min(amount * rate, 200.0))     # the cap belongs only here

print("Student on 1800:", student_discount(1800.0))
print("Student on 1800, first order:", student_discount(1800.0, is_first_order=True))
print("Senior  on 1800:", senior_discount(1800.0))
print("Senior  on 1800, with coupon:", senior_discount(1800.0, has_coupon=True))
```

```
Student on 1800: 180.0
Student on 1800, first order: 270.0
Senior  on 1800: 200.0
Senior  on 1800, with coupon: 200.0
```

| Decision | Reasoning |
|---|---|
| Two discount functions, not one | Two policies, two owners, two independent reasons to change |
| Each takes only its own flags | No caller passes an argument that is meaningless to it |
| `to_rupees` extracted | One fact about the system, changed in one place if the rule ever changes |
| The cap lives inside `senior_discount` | It is senior policy, and putting it anywhere else would leak that knowledge |

The line count barely differs. What differs is that a change to student pricing now touches four lines nobody else reads, and the reviewer of that change does not need to understand concession policy for senior citizens.

## Telling the Two Kinds of Duplication Apart

Three tests, in increasing order of reliability.

**The single-fact test.** Ask what change in the world would force this code to change. If the answer is the same sentence for both copies, it is one piece of knowledge, so merge them. If the answers are different sentences with different authors, leave them alone.

**The rule of three.** Do not abstract on the second occurrence, abstract on the third. Two occurrences give you no evidence about which parts vary; three show you the shape of the variation, which is what an abstraction must accommodate. Early abstractions are guesses, and the cost of a wrong guess is what the previous section illustrated.

**The parameter test, applied afterwards.** If removing duplication requires adding a boolean or a mode string to control which branch runs, you have almost certainly merged two things that were not one. A parameter that means "behave like the other case" is the clearest signal that the merge was wrong.

Sandi Metz put the conclusion in a form worth memorising: **duplication is far cheaper than the wrong abstraction.** Duplicated code is visible, local, and easy to consolidate later when you understand it better. A wrong abstraction is invisible, non-local, and gets harder to undo with every caller that adapts itself around it. Nandini's merge cost four months of accumulating branches; leaving two five-line functions alone would have cost nothing at all.

## DRY Applies Beyond Code, and Mostly Bites There

The version of DRY worth carrying into system design is broader than functions, because the most damaging knowledge duplication is usually not in code at all.

- **Configuration.** A timeout of thirty seconds written into the application, the load balancer, and the client library. Someone changes one. The system now has three opinions about when to give up, and the shortest one wins in a way nobody predicted.
- **Schema.** A column's allowed values enforced by a database constraint, re-listed in a validation function, and re-listed again in a dropdown on the front end. Adding a value means three edits, and forgetting one produces a bug that looks like a mystery.
- **Documentation.** An API's behaviour described in a README, in a wiki page, and in the code. Two of the three are wrong within a year. This is the argument for generating documentation from the source rather than writing it beside the source.
- **Business rules across services.** The definition of "an active customer" implemented separately in billing, in analytics, and in the support tool. Three teams, three answers, one very confusing meeting.

The countermeasure in every case is the same: pick one authoritative representation and derive the others from it. Generate the front-end dropdown from the schema. Generate the client's timeout from the same configuration the server reads. Publish the rule as a shared library or a service call rather than a paragraph three teams reimplement.

## DRY at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Signal</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">True knowledge duplication</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Coincidental similarity</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One fact changes both?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, always</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, they change independently</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who owns it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The same person or policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Different departments or authorities</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Merging requires a mode flag</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, and more over time</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Right action</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Extract to one authority</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Leave duplicated, revisit at three</td>
    </tr>
  </tbody>
</table>

## Your Turn

Open a codebase you know and find two blocks that look similar enough that you would once have merged them on sight.

Apply the single-fact test in writing. For each block, complete the sentence "this code must change when ______", and be specific about who in the real world decides that. If the two sentences match, merge them and name the extracted thing after the fact rather than after the shape, `to_rupees` rather than `round_helper`, because a name describing the knowledge is what stops the next person merging something unrelated into it. If the sentences differ, write a one-line comment above each block recording why they are deliberately not shared, which is a comment that has saved more code than most.

Then go hunting for the invisible kind. Pick one fact your system depends on, a maximum file size, a timeout, a set of allowed status values, a tax rate, and search the entire project for it: code, tests, configuration files, front end, documentation, and the database schema. Count the places it appears. If the count is above one, decide which is the authority and make the others derive from it. That count, not the number of similar-looking functions, is the honest measure of how DRY your system is, and the next lesson takes on the five principles that most often get applied with the same reflexive enthusiasm Nandini brought to that review.
