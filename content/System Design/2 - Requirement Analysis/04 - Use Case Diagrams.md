## Introduction

Sneha is designing a workshop management system for a chain of car service centres, and she has a problem that is entirely about communication rather than technology.

Her requirements document runs to fourteen pages of prose. The service manager who must approve it has read four of them and stopped. The two developers who must build it have each read all fourteen and formed different mental pictures: one believes the insurance surveyor logs into the system, the other believes the surveyor's report is emailed in by a clerk. Both readings are supported by the text, because the sentence in question says "the surveyor's assessment is recorded", and English does not distinguish who did the recording.

Sneha's fourteen pages contain the right information and communicate almost none of it, because prose is bad at exactly two things this project depends on: showing who is outside the system, and showing the complete set of things each of them can ask it to do. A picture that shows only those two things, and deliberately shows nothing else, would settle both arguments in a minute.

**Definition:** A `use case diagram` is a UML picture that shows the `actors` outside a system, the `use cases` the system offers them, and the boundary between the two, giving a single-page answer to the question of who can do what with the system, without describing how any of it works.

![Sneha replaces fourteen ambiguous pages and two conflicting interpretations with one clear workshop use case diagram](images/04_intro_sneha_use_case_clarity.png)

## The Four Things a Use Case Diagram Contains

The notation is small, which is its virtue. There are only four elements to learn.

An **actor** is a role outside the system that interacts with it. Two points are routinely got wrong. An actor is a *role*, not a person, so one human can be two actors and one actor can be many humans. And an actor need not be human at all: the payment gateway and the SMS provider are actors too, since they sit outside the boundary and interact with the system. Actors are drawn as stick figures.

A **use case** is a complete, valuable goal that an actor can achieve using the system, drawn as an oval. The word doing the work is *valuable*. "Book a service appointment" is a use case because the actor leaves with something they wanted. "Validate phone number" is not a use case, it is a step inside one, and filling a diagram with steps is the most common way of ruining it.

The **system boundary** is a rectangle drawn around all the use cases with the system's name on it. Beginners omit it and lose the diagram's main insight, which is not the list of features but the line separating what you are building from what you are not.

**Relationships** are lines. A plain line between an actor and a use case is an association, meaning that actor participates in that goal. Three further relationships have arrows and stereotypes, and are covered below.

Here is Sneha's diagram, rendered as text:

```text
                    Workshop Management System
        +--------------------------------------------------+
        |                                                   |
        |    ( Book service appointment )                   |
   O    |               |                                   |
  /|\---+---------------+                                   |
  / \   |    ( Track repair status )                        |
Customer|               |                                   |
        |                                                   |
        |    ( Record vehicle inspection )                  |
   O    |               |                                   |
  /|\---+---------------+---( Generate estimate )           |
  / \   |               |         |                         |
Service |    ( Assign mechanic )  | <<include>>              |
Advisor |                         v                         |
        |               ( Apply labour rate card )          |
        |                                                   |
        |    ( Submit assessment )                          |
   O    |               |                                   |
  /|\---+---------------+                                   |
  / \   |                                                   |
Insurance                                                   |
Surveyor|    ( Take payment )---+                           |
        |                       | <<extend>>                |
   O    |                       v                           |
  /|\---+       ( Apply loyalty discount )     ------> O    |
  / \   |                                            Payment|
Cashier +--------------------------------------------------+ Gateway
```

Read what this settles instantly. The insurance surveyor is an actor, so the surveyor uses the system directly and the developer who assumed an emailing clerk was wrong. The payment gateway is an actor on the right, so it is outside the boundary and is somebody else's software. And the service manager, scanning it for thirty seconds, can see that nowhere on this diagram can a customer see a price before approving work, which was his real concern and which fourteen pages of prose had buried.

## Include, Extend, and Generalization

Three relationships let a diagram avoid repeating itself, and each one means something specific.

**Include** points from a larger use case to a smaller one that it always performs, drawn as a dashed arrow labelled `<<include>>`. "Generate estimate" always applies the labour rate card, so the rate card logic is factored out and can be included by other use cases too. Include is for mandatory, reusable behaviour, and the arrow points from the including use case toward the included one.

**Extend** points from an optional use case to the one it may add behaviour to, drawn as a dashed arrow labelled `<<extend>>`. "Apply loyalty discount" extends "Take payment", meaning payment is complete on its own, and the discount happens only under some condition. The arrow direction confuses everyone at first, and the reliable way to remember it is that the arrow always points at the thing that would still work without it.

**Generalization** says one actor or use case is a specialised form of another, drawn as a solid line with a hollow triangle. If a Senior Service Advisor can do everything a Service Advisor can plus approve warranty claims, draw the specialised actor inheriting from the general one rather than duplicating six associations.

A caution learned by every team that has tried: **use include and extend sparingly.** They are the part of the notation most likely to turn a communication tool into a puzzle. If your service manager has to ask what a dashed arrow means, the diagram has stopped doing its job. A diagram with ten plain associations and no stereotypes is usually better than a clever one.

![Sneha explains actors, the system boundary, use cases, associations, include, extend, and generalization](images/04_concept_use_case_anatomy.png)

## The Diagram Is the Index, the Description Is the Content

Here is the point most courses skip, and it is the one that matters in practice. **A use case diagram carries almost no information by itself.** The oval labelled "Book service appointment" tells you nothing about what booking involves. The real content lives in a use case *description*, a short structured document per oval, and the diagram is the index to that set.

A workable description for one of Sneha's ovals:

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Field</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Content</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Name</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Book service appointment</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Primary actor</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customer</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Precondition</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The customer is registered and has at least one vehicle on file</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Main flow</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Selects vehicle, selects service type, sees available slots, chooses one, confirms; system reserves the bay and sends a confirmation</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Alternate flows</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No slots available in the chosen week; vehicle is under an open repair order; customer abandons before confirming</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Postcondition</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A booking exists, one bay-hour is reserved, and a confirmation has been sent</td>
    </tr>
  </tbody>
</table>

The alternate flows row is where the value is concentrated. Anyone can write the main flow, and the main flow is the part that would have worked anyway. "Vehicle is under an open repair order" is precisely the kind of business rule that never surfaces in a demo and always surfaces in production.

## Where Use Case Diagrams Go Wrong

Four failure modes account for nearly every bad use case diagram, and they are worth recognising by sight.

- **The functional decomposition.** The diagram fills with ovals like "validate input", "save to database", "send email". These are steps, not goals, and the giveaway is that no actor would ever say they came to the system to do that.
- **The CRUD explosion.** Every entity gets four ovals: create customer, read customer, update customer, delete customer. The diagram becomes a table of contents for the database schema and communicates nothing about intent.
- **The flowchart in disguise.** Arrows are drawn between use cases to show sequence. Use case diagrams have no notion of ordering, and the moment you draw sequence you are using the wrong diagram; an activity or sequence diagram is what you want.
- **The missing boundary.** Without the rectangle, nobody can tell which ovals you are building and which already exist, which is the single most valuable thing the diagram offers.

It is also fair to say what the notation cannot do, since honesty about limits is what stops a tool being over-applied. Use case diagrams say nothing about ordering, nothing about data, nothing about timing or volume, and nothing about non-functional requirements at all. They are a map of scope and roles, and their popularity in industry has faded somewhat in favour of user stories, which the next lesson covers. They remain unbeatable for one specific job: getting a non-technical approver to see the whole scope on one page and notice what is missing.

## Your Turn

Draw a use case diagram for a system you use regularly, a college examination portal or a hostel mess management system, on paper, in twenty minutes.

Begin with actors, and set yourself a rule that at least five must appear and at least one must be a non-human system. Then add use cases, holding every oval to the value test: could the actor plausibly say "I came here to do this"? If not, it is a step and it belongs inside a description, not on the diagram. Draw the boundary rectangle before you draw a single association, so that you are forced to decide what you are not building.

Then write the full description table for exactly one of your use cases, and put at least three alternate flows in it. Push yourself on the third one, because the first two will be obvious and the third is where the real requirement usually hides: what happens when the actor abandons halfway, when two actors act at once, or when a precondition that held a second ago no longer does. Finally, show the diagram to someone who has never seen your system and ask them to describe, in their own words, who can do what. Everything they get wrong is a defect in the diagram, not in them.
