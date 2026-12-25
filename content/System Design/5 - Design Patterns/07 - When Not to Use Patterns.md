## Introduction

Imran's team is three weeks from a pilot launch with one customer, one country, and one tax rate.

Instead of shipping, they are building a tax strategy framework: an abstract base class, a regional strategy implementation, a factory that selects by region code, and a calculator that holds the strategy. The reasoning was sound at the time, since the company intends to expand and nobody wants to rewrite tax handling later.

The pilot is cancelled before launch. The framework supports one region and always will. The three weeks bought flexibility for a future that did not arrive, at the cost of the launch that would have determined whether the future arrived at all.

**Definition:** A pattern should be **omitted** when its structural cost exceeds the value of the variation, isolation, or communication it provides, which is the ordinary case rather than the exception.

![A prototype delayed by an extensible framework built before anyone needed it](images/07_intro_imran_premature_framework.png)

## Four Classes for One Tax Rate

Reading the code below: this is Imran's framework at its smallest. Everything in it is competent, and all of it supports a single value.

```python
from abc import ABC, abstractmethod


class TaxStrategy(ABC):
    @abstractmethod
    def rate(self): ...


class IndiaGstStrategy(TaxStrategy):
    def rate(self):
        return 0.18


class TaxStrategyFactory:
    @staticmethod
    def for_region(region):
        if region == "IN":
            return IndiaGstStrategy()
        raise ValueError(f"no strategy for {region}")


class TaxCalculator:
    def __init__(self, strategy):
        self._strategy = strategy

    def tax_on(self, amount):
        return round(amount * self._strategy.rate(), 2)


calc = TaxCalculator(TaxStrategyFactory.for_region("IN"))
print("tax:", calc.tax_on(1000.0))
```

```
tax: 180.0
```

Reading the code below: the same behaviour, plus the second region already handled, in five lines. The default argument is the entire extension mechanism, and it costs nothing until it is used.

```python
GST_RATE = 0.18


def tax_on(amount, rate=GST_RATE):
    return round(amount * rate, 2)


print("tax:", tax_on(1000.0))
print("tax:", tax_on(1000.0, rate=0.15))     # the second region, when it actually arrives
```

```
tax: 180.0
tax: 150.0
```

This is the comparison worth sitting with. The five-line version is not a compromise that sacrifices future flexibility; it *already supports* a second rate. The framework's four classes bought the ability to attach behaviour to a region, which the second version would gain by passing a different rate or, when regions genuinely acquire different rules rather than different numbers, by introducing the seam then.

## The Asymmetry That Decides This

The strongest argument for waiting is not aesthetic, it is about the cost of being wrong in each direction.

**Adding a pattern later, to well-factored direct code, is usually a contained refactor.** The tax calculation lives in one function with one caller; introducing a strategy is an afternoon.

**Removing a pattern that has acquired callers is not.** Every caller has shaped itself around the abstraction, tests mock it, and documentation describes it. The wrong abstraction gets harder to undo with every month it survives.

So the expected cost of waiting too long is an afternoon, and the expected cost of building too early is a structure you will live with. Faced with that asymmetry and genuine uncertainty about the future, waiting is the better bet, and it remains the better bet even when you turn out to have been wrong.

![Situations where direct, simple code beats a pattern](images/07_concept_direct_code_wins.png)

## Four Questions Before Adding Structure

1. **Has this actually varied, or do I expect it to?** Only the first is evidence. Check the commit history rather than your intuition.
2. **If I am wrong, what does this cost?** Apply the asymmetry above.
3. **Can I get the benefit more cheaply?** A default argument, a dictionary, or a function passed in frequently does what a class hierarchy does, with a tenth of the structure.
4. **Would a competent newcomer follow the flow without asking?** If not, the structure must justify the confusion it creates.

Question three is the one that resolves most cases in practice. Much of what the classical catalogue expresses as class hierarchies is a value or a callable in a modern language, and reaching for the lighter form is not a compromise on the pattern's intent.

## The Situations Where Direct Code Wins

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Situation</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Prefer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Reason</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One stable implementation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Direct construction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">There is no variation to absorb</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Simple linear workflow</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Plain functions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Easier to trace end to end</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Short-lived experiment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minimal structure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Learning speed is the only goal that matters</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Performance-critical hot path</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Measured simple design</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Indirection has a cost you must measure</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Domain still being understood</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Delay abstraction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Boundaries drawn early are drawn with the least information</td>
    </tr>
  </tbody>
</table>

The last row is the most important and the least intuitive. Early in a project you know less about the domain than you ever will again, and an abstraction encodes your current understanding permanently. Waiting until the third occurrence is not laziness; it is waiting until you have enough information to draw the boundary in the right place.

## The Opposite Error Is Real Too

Being honest about the other direction keeps this from becoming an argument for never structuring anything.

Refusing structure long after the trigger has fired is equally a failure. A file that has grown a twelfth branch, where each new case requires reading eleven others, is not being kept simple; it is being neglected because a rule was applied without judgement.

The evidence-based triggers are worth stating plainly. Structure is due when the same kind of change arrives a third time, when a second implementation genuinely exists, when a test cannot be written without a seam, or when a measured quality problem points at a specific boundary. One of those firing is the signal; none of them firing is Imran's framework.

## Keeping the Option Open Costs Nothing

The argument for waiting is much stronger when the direct code is written so that adding the pattern later is easy, and this is the discipline that makes restraint safe rather than reckless.

Three habits preserve the option at no cost.

**Keep the varying thing in one place.** Imran's tax rate is one named constant used by one function. When a second region genuinely arrives, there is exactly one site to change. Had the rate been inlined at eleven call sites, the later refactor would be the expensive kind.

**Keep the signature honest.** A function taking the values it needs, rather than reaching for globals or constructing collaborators, can be wrapped, passed a different implementation, or moved behind an interface whenever that becomes worthwhile.

**Keep the behaviour tested.** A characterisation test around the direct version is what makes the later extraction a safe, mechanical change rather than a rewrite, which is the whole argument of the refactoring lesson.

Code with those three properties is not "unpatterned code that will need rework". It is code that has deliberately deferred a decision while keeping it cheap, which is the last responsible moment principle from Module 3 applied at the scale of a function.

The failure to avoid is the opposite: direct code that is also badly factored, with the varying value scattered, dependencies constructed inline, and no tests. That genuinely is expensive to pattern later, and it is what gives premature abstraction its apparent justification.

## What to Tell a Reviewer Who Wants the Pattern

You will sometimes be on the other side of this argument, asked in review to add structure you believe is premature, and the useful response is not to cite a principle.

Ask for the second case, as the anti-patterns lesson suggested, and then offer the cheaper alternative explicitly: a default argument, a dictionary entry, a function parameter. Most reviewers proposing a Strategy class are proposing flexibility rather than a class, and are satisfied when the flexibility exists in a lighter form.

If the disagreement survives that, the resolution is to write down what would trigger the change, in the form the architecture module used: revisit when a second region exists, or when this branch is edited a third time. That converts an argument about taste into a condition either party can check later, and it is how the decision gets made once rather than every sprint.

## Your Turn

Find something in a codebase you know that was built to be extended and check whether it ever was. Count the implementations, the registered plugins, the strategies, and the configuration keys that have ever held a non-default value.

Where the count is one, estimate how long that flexibility took to build and roughly how much longer every subsequent change has taken because of it. That figure is what speculative generality has cost you in your own hours, and it is usually the first time anyone has measured it.

Then do the reverse, because the exercise only calibrates you if you do both. Find the file with the longest conditional chain and check its history for how many times a branch has been added in the past year. If the answer is three or more, the trigger has fired and the structure is overdue.

Holding both findings at once, one place with too much structure and one with too little, is the judgement this module has been building toward. Neither "always use patterns" nor "avoid patterns" survives contact with a real codebase, and the ability to tell the two situations apart is what the whole of Module 5 exists to teach.
