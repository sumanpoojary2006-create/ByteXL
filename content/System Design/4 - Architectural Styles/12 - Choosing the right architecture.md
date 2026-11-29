## Introduction

Three engineers are in a room deciding the architecture for a new product, and each has arrived with an answer.

The first wants microservices, because that is what a company they admire uses. The second wants serverless, because they read a case study last month. The third wants a monolith, because the last microservices project they worked on was painful. All three arguments are about the arguer's experience, and none is about the product.

Nobody in the room has said how many engineers will work on it, what the traffic pattern looks like, whether any part of it handles money, what the team can operate at 3 a.m., or what happens if the choice turns out to be wrong.

This is the ordinary way architecture gets decided, and it is why so many systems end up with an arrangement nobody can justify six months later. The alternative is not a better opinion. It is a method, and the method is mostly a sequence of questions asked in a deliberate order.

**Definition:** `Choosing an architecture` is the act of selecting the arrangement whose strengths match your ranked quality requirements and whose weaknesses fall where your constraints can absorb them, then recording the decision with its reasoning so it can be revisited when the constraints change.

![Three engineers replace opinion-first architecture choices with evidence about team, load, consistency, operations, and reversibility](images/12_intro_constraints_first.png)

## There Is No Best, Only Fit

Every style in this module is right somewhere. Deepak's four-person team was ruined by microservices; Anjali's fourteen teams were rescued by them. The scholarship portal is ideal for serverless; a steady high-volume API would be bankrupted by it. Peer-to-peer distributes lecture videos brilliantly and could not run a bank.

So the first discipline is to stop asking "which architecture is best" and start asking **"best at what, and at whose expense?"** Every style buys certain qualities by spending others, and you cannot evaluate the purchase without knowing what you are shopping for.

That means the ranking of qualities comes before the choice of style, not after. This is where Module 1 returns: scalability, reliability, availability, performance, maintainability, security, and cost. A design conversation that begins with a style name has skipped the only step that could have decided anything.

## The Five Questions That Decide Most of It

In practice, five inputs account for the majority of architectural decisions, and they are all answerable before any technology is named.

**How many teams will work on this, and do they need to release independently?** This is the single strongest predictor. One or two teams: a monolith, ideally modular. Many teams blocked by a shared release: services. Recall from the microservices lesson that this is a coordination question, not a traffic question, and that most premature splits come from answering it with traffic.

**What is the load profile, and specifically its shape?** Not the average, the ratio of peak to average and how predictable it is. Ninety-eight percent idle with a three-day spike points to serverless. Steady and high points to provisioned capacity. Uneven across features, one component needing far more than the rest, points to extracting that component and nothing else.

**How much consistency does the domain genuinely require?** Money movement, seat allocation, and stock levels need strong guarantees, which are cheap inside one database and expensive across services. A feed, a recommendation, or a view count is fine being a second stale. Systems get into trouble by applying one answer to the whole product; the correct move is to identify the small number of operations that truly need strong consistency and keep those together, letting the rest be eventual.

**What can this team actually operate?** An architecture the team cannot run in production at 3 a.m. is not a good architecture, however elegant. Nine services need nine sets of monitoring, alerting, and on-call knowledge. This is the constraint most often ignored in design discussions and most often decisive in outcomes.

**How wrong can we afford to be?** From the first lesson of this course: spend design effort in proportion to reversibility. Choosing a web framework is reversible in weeks. Splitting into services, choosing a data model, or picking a database is reversible in quarters if at all. Put your analysis where reversal is expensive and take the fast path everywhere else.

![A lead architect compares the smallest sufficient options and records a decision that can be revisited when constraints change](images/12_concept_architecture_fit_method.png)

## A Method You Can Follow in an Afternoon

The steps, in order, with the output each produces.

**1. Rank the quality attributes.** Take the seven pillars and force a ranking of the top three for *this* system, with numbers where possible. Forcing a ranking is the point; a list where everything is important is a list that will not decide anything.

**2. Write the constraints and assumptions.** From Module 2: budget, deadline, team size and skills, regulatory requirements, systems you must integrate with, and the assumptions you have not verified. Mark the assumptions whose falsity would change the architecture.

**3. Name two or three candidate styles, not one.** A decision with one option is not a decision. Include the boring option deliberately, because the boring option frequently wins and is rarely argued for.

**4. For each candidate, write what it optimises and what it sacrifices**, in one sentence each, against your ranked attributes from step one. This is where most bad options eliminate themselves, since a candidate that sacrifices your top-ranked attribute is finished regardless of its other merits.

**5. Find the riskiest assumption and test it before committing.** Not the whole architecture, the one belief that would invalidate it. Can the existing database handle three thousand devices reporting every ten seconds? Does the team's cold-start budget survive a real deployment? A two-day spike answering that question is worth more than two weeks of documents.

**6. Write it down as a decision record.** Below.

## Architecture Decision Records

The most valuable habit in this lesson, and the cheapest. An **architecture decision record** is a short document, half a page, written when a significant decision is made. A workable template:

```text
ADR 007: Keep a modular monolith for the first year

Status:   Accepted, 2026-08-14
Context:  6 engineers, one team. Expected peak 400 requests/second,
          average 30. Booking and payment must be transactionally
          consistent. No dedicated operations staff. 9-month runway.
Decision: Single deployable application with enforced module
          boundaries (separate schemas, build-time dependency rules).
          Payments isolated as a module, not a service, for now.
Consequences:
  +  One pipeline, one on-call rota, real transactions across booking
     and payment, cheap refactoring while the domain is still moving.
  -  Whole-app scaling; one module's crash affects all; a future split
     will require work we are deliberately deferring.
Revisit when: more than two teams commit to this repository, or the
          release queue delays any team by more than two days.
```

Three things make this worth the twenty minutes it takes. The **context** section captures the facts that justified the decision, so that in a year, when the facts have changed, everyone can see that the decision has expired rather than arguing about whether it was ever right. The **consequences** section forces you to name the costs while you are still calm about them. And **revisit when** converts a decision into a trigger, which is what stops an architecture chosen for six engineers from being defended at sixty.

An architecture is the accumulated set of such decisions. Teams that write them can reason about their system's history; teams that do not spend their time reconstructing intent from code.

## The Ways This Goes Wrong

Four failure patterns, all common, all recognisable in the room described at the start.

**Resume-driven design.** Choosing a technology because it is valuable to have used it. Everyone denies doing this and the industry's adoption curves suggest otherwise. The tell is an inability to state what the choice sacrifices.

**Cargo-culting scale.** Copying the architecture of a company with a thousand engineers and a billion users. Their architecture is a solution to problems of organisational scale you do not have, and it carries operational costs they can afford and you cannot. Their earlier architecture, the one they had at your size, is the relevant reference.

**Premature distribution.** Splitting before the domain boundaries are understood, which is Deepak's story. Boundaries drawn on day one are drawn with the least information you will ever have, and a wrong boundary between services is far more expensive than a wrong boundary between modules.

**Architecture by default.** The most common of all: no decision is made, the shape emerges from whatever the first three tickets required, and by the time anyone notices, it is load-bearing. This is why writing even a short decision record matters, since the act of writing forces the decision to become explicit.

## A Starting Map

Not a rule, a set of defaults worth departing from consciously.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Situation</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Reasonable default</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Watch for</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One team, new product, unclear domain</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Modular monolith, layered inside</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Boundaries eroding without enforcement</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many teams blocked in a release queue</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Extract services incrementally, strangler style</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Distributed monolith if data stays shared</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Highly spiky or seasonal traffic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Serverless for the spiky paths only</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cold starts during the spike you cared about</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One action, many independent reactions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Publish an event; subscribers self-register</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Duplicate delivery, invisible flow</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Slow work inside a user request</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A queue and a worker</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Backlog age, poison messages</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Large immutable content, many recipients</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Content delivery or peer-to-peer distribution</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Anything requiring mutable shared state</td>
    </tr>
  </tbody>
</table>

One closing idea worth carrying forward. Architecture is not chosen once and inhabited forever; it is **evolutionary**. The useful discipline is to define what you will measure to know whether the architecture is still serving you, deployment frequency, lead time, p99 latency, cost per request, mean time to recovery, and to treat a sustained move in the wrong direction as the signal to revisit. That is what turns the "revisit when" line in a decision record from a good intention into an operating practice.

## Your Turn

Write an architecture decision record for a real system: a project you have built, one you are planning, or your college's examination portal treated as if you were about to rebuild it.

Follow the template exactly, and hold yourself to the discipline in three places. In **context**, use numbers: team size, expected peak and average load, the operations staff you actually have, the deadline. In **decision**, name at least one alternative you rejected and one sentence on why. In **consequences**, the negatives must be at least as long as the positives, because a record listing only benefits is advocacy rather than analysis.

Then write the **revisit when** line and make it a measurable trigger rather than a feeling: a number of teams, a lead time in days, a p99 in milliseconds, a monthly cost. Finally, identify the one assumption in your context section that you have not verified, and write down the two-day experiment that would confirm or refute it. If you cannot name such an assumption, look harder, because you have one, and every architecture in this module has been undone somewhere by a belief that nobody thought to check. The next module drops back down a level, to the named solutions that recur inside whichever of these arrangements you choose.
