## Introduction

Arun's team maintains a service that sends greeting messages, and adding a full stop to the greeting took two days.

The change itself was one character. Finding where to make it required opening an interface, an abstract base class, a concrete strategy, a factory that selects the strategy, and a service class that holds the strategy. Five files, four of which exist to support a single implementation that has never had a sibling and never will.

Nobody did anything wrong. Each layer was added by a competent developer applying something this module has taught. The interface was added for testability, the factory because a second variant seemed likely, the strategy because the greeting might vary by locale one day. Every decision was locally reasonable, and the accumulation is worse than the code it replaced.

**Definition:** An `anti-pattern` is a commonly repeated solution that appears helpful but produces recurring negative consequences, usually because it was applied without the pressure that justifies it.

![A small service buried under factories, observers, and singletons it did not need](images/05_intro_arun_excess_structure.png)

## Four Classes to Say Hello

Reading the code below: this is Arun's service reduced to its skeleton. Read it as a reviewer and count how many of the five constructs earn their place.

```python
from abc import ABC, abstractmethod


class GreetingStrategy(ABC):
    @abstractmethod
    def build(self, name): ...


class StandardGreetingStrategy(GreetingStrategy):
    def build(self, name):
        return f"Hello, {name}"


class GreetingStrategyFactory:
    @staticmethod
    def create(kind="standard"):
        if kind == "standard":
            return StandardGreetingStrategy()
        raise ValueError(kind)


class GreetingService:
    def __init__(self, strategy=None):
        self._strategy = strategy or GreetingStrategyFactory.create()

    def greet(self, name):
        return self._strategy.build(name)


print(GreetingService().greet("Asha"))
print("classes defined:", 4)
```

```
Hello, Asha
classes defined: 4
```

Reading the code below: the same observable behaviour, with every construct that had no second case removed.

```python
def greet(name):
    return f"Hello, {name}"


print(greet("Asha"))
print("classes defined:", 0)
```

```
Hello, Asha
classes defined: 0
```

The second version is not simply shorter. It is *findable*. A developer looking for the greeting text finds it by searching for "Hello", which is the first thing anyone tries. In the first version that search lands in a class whose name suggests it is one of several, which is the moment the two days begin.

And the flexibility that was purchased is real but unused: four classes bought the ability to add a second greeting style, which nobody has requested in the service's lifetime.

## Five Families of Pitfall

![Warning signs that structure has outgrown the problem it was added for](images/05_concept_pitfall_warning_signs.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pitfall</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Warning sign you can see</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it costs</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Correction</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Pattern obsession</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every class has an interface and a factory</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reading time, forever, for flexibility never used</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Collapse layers with one implementation</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>God object</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One class owns several unrelated domains</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every team's changes collide in one file</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Split by responsibility, per Module 3</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Singleton abuse</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tests pass alone and fail together</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order-dependent bugs that reproduce rarely</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Construct once, inject explicitly</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Observer cascade</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An event handler publishes another event</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Loops nobody can trace; surprising side effects</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Define event ownership; forbid cycles</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Speculative generality</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A plugin system with one plugin</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Indirection with nothing absorbing it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Delete it; nothing will break</td>
    </tr>
  </tbody>
</table>

The second column is the useful one. Each of these is detectable by looking rather than by reasoning, which makes them checkable in a review.

## Five Questions That Separate Structure From Ceremony

Applied to your own code rather than someone else's, these give an answer within ten minutes.

1. **Count implementations.** An interface with one implementation, no second in prospect, and no testing difficulty is ceremony.
2. **Count jumps.** If following a simple request end to end takes more than about four file jumps, the indirection is costing more than it returns.
3. **Count reasons.** If a layer exists because layers are good rather than because something specific varies, it has no justification to state.
4. **Run the tests in a different order.** If results change, you have hidden shared state, whatever it is called.
5. **Ask what would have to be true for this to pay off**, then ask whether it is true yet. "If we ever support a second greeting style" is a hypothesis, not evidence.

Arun's service fails one, two, three, and five. Notably it passes four, which is why nobody noticed: the code is correct, tested, and stable. Anti-patterns rarely announce themselves with failures.

## Why This Is Hard to See From Inside

The mechanism deserves naming, because understanding it is the only real defence.

Anti-patterns of this kind are invisible to the people who created them, because each step was locally reasonable and separated in time from the others. The interface was added in March for a genuine testing need. The factory arrived in July when a second variant was discussed and then cancelled. The strategy came in November from a developer who had just read this module. No single commit looks wrong, and no reviewer sees the accumulation, because reviewers see diffs rather than totals.

There is also a status asymmetry. Adding structure looks like engineering maturity and removing it looks like carelessness, so the incentive at every individual decision points one way. Nobody is praised for the factory they did not write.

Two habits counteract this. **Record why each abstraction exists**, in one sentence beside it, so that a structure whose reason can no longer be stated becomes visibly removable. And **periodically read a whole file rather than a diff**, since the accumulation is only visible from the total.

## Over-Correction Is Also a Pitfall

A team burned by excess structure sometimes swings to none at all, and the result is the god object arriving from the other direction: one module holding four responsibilities because splitting felt like ceremony last time.

The position to hold is neither. Structure is justified by evidence of variation, and the evidence is repetition: the same change arriving a third time, a second implementation genuinely existing, a test that cannot be written without a seam. Absent evidence, prefer the direct version, and keep it well factored so that extracting a pattern later is a fifteen-minute change rather than a migration. That is the argument the next two lessons develop from opposite directions.

## The Review Question That Catches This Early

Anti-patterns of the kind Arun's team produced are cheap to prevent and expensive to remove, and one question in code review does most of the prevention.

When a change adds an abstraction, ask: **what is the second case?**

If the author can name it, existing in the codebase today or committed on a roadmap, the abstraction has evidence behind it. If the answer is a hypothetical, "if we ever support another greeting style", the abstraction is a bet, and the reviewer's job is to make that visible rather than to block it. Frequently the author, asked directly, realises there is no second case and removes it themselves.

The question works because it is neutral. It does not accuse anyone of over-engineering; it asks for the evidence that the pattern's own consequences section requires. And it produces a written answer, so if the abstraction is kept, the reason is now recorded next to it, which is the documentation that lets a future team judge whether it has expired.

A complementary habit for existing code: when you find an abstraction and cannot determine why it exists, ask the version control history. A commit message explaining the second case that was anticipated tells you whether it ever arrived.

## Deleting Is a Legitimate Contribution

A cultural point, because the technical argument is not usually what stops teams from fixing this.

Adding structure reads as competence and removing it reads as risk, so the incentives at every individual decision point one way. An engineer who deletes a factory has produced a diff that looks like they took something away, and nobody is thanked for the abstraction they did not write.

Teams that keep this under control make simplification visible and celebrated: they count files removed alongside features shipped, they treat a successful deletion as a result worth mentioning, and they let anyone open a pull request that removes an unused seam without needing a justification longer than "nothing referenced it".

Arun's five files will not be reduced by better judgement alone. Somebody has to be willing to delete four of them and have that read as good work.

## Your Turn

Take a module you have written and run the five questions above, writing the count for each rather than an impression. Doing it on your own code is the exercise; doing it on somebody else's is entertainment.

Then choose the single piece of structure with the weakest justification and actually attempt to delete it. Do not reason about whether it is safe. Let the compiler and the tests answer, because the answer is frequently that nothing depended on it.

Finally, write one sentence beside every remaining abstraction stating the specific pressure it absorbs, in the form "this exists because X varies, and it has varied N times". Any abstraction where N is zero and no second case is in prospect is Arun's factory. Any where you can state N confidently has earned its keep, and you have just written the documentation that stops the next developer from removing it by mistake.
