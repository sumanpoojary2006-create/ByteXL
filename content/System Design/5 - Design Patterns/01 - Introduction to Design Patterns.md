## Introduction

Ishita is reviewing three pull requests from three different teams, and she has the uncomfortable feeling that she is reading the same idea written three times.

The catalogue team has added a class that decides which pricing rule to apply based on a customer type. The notifications team has added a dictionary mapping event names to handler functions. The shipping team has added a base class with three subclasses that each override one method.

Structurally these look nothing alike. One is a conditional, one is a lookup table, one is inheritance. But all three exist for the same reason: something varies at runtime, and the surrounding code should not have to know which variant it is dealing with.

Ishita cannot say that in review, because none of the three has a name. So the discussion stays at the level of "this file calls that file", and the three teams continue to solve the same problem differently for another year.

**Definition:** A `design pattern` is a named, reusable approach to a recurring software design problem in a specific context, describing the intent, the structure, the collaborators, and the consequences rather than supplying code to copy.

![Three teams solving one recurring problem three different ways, with no shared name for it](images/01_intro_ishita_three_solutions.png)

## A Pattern Is Vocabulary Before It Is Structure

The most underrated benefit of patterns is linguistic. Saying "these are all Strategy" transmits in four words what Ishita otherwise needs a diagram and ten minutes to explain, and it carries the trade-offs with it, because anyone who knows the pattern also knows what it costs.

This is why patterns are worth learning even if you never deliberately implement one. You will meet them in unfamiliar codebases, and recognising the shape tells you what the original author was protecting against, which is usually invisible from the code alone.

The matching danger is that a name makes a thing sound obligatory. A pattern is a description of a solution that has worked repeatedly. It is not a target to hit, and a codebase is not better for containing more of them.

## Read the Forces Before You Reach for a Name

Every pattern exists to resolve a tension between competing forces, and naming the forces is the step that decides whether a pattern applies at all.

Before naming anything, state three things: what varies, what must stay stable, and which quality you are protecting.

For Ishita's three pull requests, the answers are nearly identical. What varies is a rule chosen at runtime. What must stay stable is the code that invokes it. The quality under threat is modifiability, because each team expects to add more variants. That shared answer is why all three are the same pattern, and it is a stronger argument in review than "these look similar".

Compare it with a case where the answer differs. If what varies is the *shape of an external system's data* rather than a business rule, the forces point somewhere else entirely, and the answer will be a translation at a boundary rather than a swappable rule. Same instinct, different pattern, and the forces are what separate them.

![What varies, what stays stable, and the trade-off each pattern category resolves](images/01_concept_pattern_categories.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pattern category</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Primary concern</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical examples</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The pain that signals it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Creational</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How objects are created</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Factory, Builder, Prototype, Singleton</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Setup logic for third-party clients spreading into business code</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Structural</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How parts are composed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adapter, Facade, Decorator, Proxy, Composite</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Two components cannot work together without one knowing the other's internals</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Behavioural</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How responsibilities interact</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strategy, Observer, Command, State, Chain</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A rule keeps changing, or several parties must react to one event</td>
    </tr>
  </tbody>
</table>

## Which Category the Symptom Points To

The three categories map onto three kinds of pain, and in practice the symptom identifies the category well before you know the specific pattern.

1. If the pain is in **construction**, look at creational patterns. The tell is a function that does real work but spends its first fifteen lines assembling objects.
2. If the pain is in **composition**, look at structural patterns. The tell is a vendor's field names or status codes appearing in code that has nothing to do with that vendor.
3. If the pain is in **interaction**, look at behavioural patterns. The tell is a conditional that has grown a branch every quarter, or a function that calls six other services after doing its own job.
4. If the pain is that one class has grown to own several unrelated jobs, **no pattern applies yet**. That is a cohesion problem, and the answer is the responsibility work from Module 3.

The fourth case is worth dwelling on because it is the most common misdiagnosis. A four-hundred-line class does not need a pattern; it needs splitting. Applying a pattern to it produces a four-hundred-line class with an interface in front of it.

## The Anatomy of a Pattern Description

Patterns are conventionally described in four parts, and knowing the parts tells you what to look for when you meet an unfamiliar one.

**Intent** states the problem it solves in one sentence. This is the part to read first and the only part worth memorising.

**Structure** describes the participants and how they relate. This is the part most tutorials show and the least transferable, because the structure changes considerably between languages.

**Collaborators** name what else must exist for it to work. A Strategy needs something to select the strategy; an Observer needs a mechanism for subscription.

**Consequences** state what you gain and what you pay. This is the part beginners skip and the part experienced developers read first, because it is where the trade-off lives. A pattern description with no consequences section is advocacy rather than engineering.

## Patterns Are Language-Dependent

One correction worth making early, because it prevents a great deal of unnecessary code.

The classic catalogue was written for languages without first-class functions, and several of its patterns exist to work around that absence. In Python, Strategy is frequently a function passed as an argument, Command is often a closure or a partial, and the Iterator pattern is a generator. Implementing them as class hierarchies reproduces the workaround without the constraint that justified it.

This does not make the patterns wrong. The *intent* survives, and the intent is what you are learning. What changes is how much machinery the intent requires, and in a language with functions as values the answer is usually far less than the diagrams suggest. The next three lessons show both forms, and the code will consistently be shorter than the classical structure implies.

## Where Patterns Sit Relative to the Rest of This Course

One orientation point before the specific patterns, because it explains why this module comes where it does.

Module 3 gave you principles: cohesion, coupling, the SOLID set, designing for change. Principles state what good looks like and do not tell you what to build. Module 4 gave you architectural styles, which arrange whole programs and say nothing about the code inside them.

Patterns sit between the two. They are the named, mid-scale solutions that apply a principle to a recurring situation. Strategy is Open/Closed applied to a varying rule. Adapter is dependency inversion applied to a vendor boundary. Observer is loose coupling applied to notification.

That relationship gives you a useful check. **If you cannot say which principle a pattern is serving in your specific case, you are probably applying it from its name.** The principle is the reason; the pattern is the shape the reason takes when a particular situation recurs often enough to deserve a word.

## Your Turn

Open a codebase you know and find one place where the same problem has been solved twice in different ways, which is the situation Ishita is in.

For each of the two solutions, write down what varies, what stays stable, and which quality it protects. If those three answers match, you have one problem with two solutions, and the inconsistency is worth removing. If they differ, you have two problems that merely look alike, and merging them would be the wrong-abstraction mistake from the DRY lesson.

Then name the category the symptom points to, using the four-way test above, and stop there. Do not choose a specific pattern yet.

Finally, do the harder half: write the consequences you would accept. Name what the pattern would cost in indirection, in files, and in reading time for someone new. Being able to say "this is a behavioural problem at the pricing rule, and the cost is one extra lookup and one more place to look" is exactly the argument Ishita could not make in review, and it is the skill the next three lessons build on.
