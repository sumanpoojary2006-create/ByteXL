## Introduction

Kavya joins a team three weeks into building a fee collection system for a group of twelve schools, and she asks the question new joiners ask: what does this thing talk to?

Nobody can answer in one go. The tech lead names the payment gateway. A developer adds the SMS provider used for receipts. Someone remembers the accounting software the finance office exports to every month, though not how. Two days later, in an unrelated meeting, a school principal mentions that fee defaulters are automatically blocked from the examination portal, which is a different system, owned by a different vendor, that the team has never contacted.

By the end of Kavya's first week the list has grown to nine external systems. Three of them were unknown to the tech lead. One of them, the examination portal, imposes a constraint that changes the design: it polls for defaulter lists every night at 2 a.m. and expects a fixed file format that the team would otherwise never have produced.

Nothing was hidden. The information existed, distributed across six people, and no artefact in the project held all of it in one place. The artefact that does exactly that, and nothing else, takes an hour to draw.

**Definition:** A `system context diagram` shows the system being built as a single box, surrounded by every external actor and external system it exchanges data with, and the flows between them, deliberately revealing nothing about the system's internal structure.

![Kavya maps nine external dependencies around one fee-collection-system box and uncovers the examination portal's nightly fixed-file constraint](images/06_intro_kavya_external_dependencies.png)

## One Box, and Everything Around It

The discipline of the diagram is its restraint. Your system is drawn as one rectangle. You are not allowed to open it. Everything else on the page is outside your control, and every line is a dependency you own the consequences of.

Kavya's diagram, once the team had assembled it:

```text
    Parent                 Accounts Clerk            School Principal
       |                          |                          |
       | pays fee,                | records offline          | views collection
       | views receipt            | payment, issues waiver   | reports
       v                          v                          v
    +--------------------------------------------------------------+
    |                                                              |
    |                 SCHOOL FEE COLLECTION SYSTEM                 |
    |                                                              |
    +--------------------------------------------------------------+
       ^          ^            |            |            |
       |          |            |            |            |
  payment    student &     receipt SMS   nightly     monthly
  authorised roll data     and email    defaulter    ledger export
  or declined   |            |          list file       |
       |          |            |            |            |
       |          |            v            v            v
  +----------+ +--------+ +-----------+ +-----------+ +------------+
  | Payment  | | School | | SMS and   | | Exam      | | Accounting |
  | Gateway  | | ERP    | | Email     | | Portal    | | Software   |
  +----------+ +--------+ | Provider  | +-----------+ +------------+
                          +-----------+
```

Three kinds of information appear, and only three. **Who or what is outside**, drawn around the edge. **The direction of each flow**, drawn as an arrow. **What travels along it**, written on the arrow as a noun phrase, never as a verb like "sends data".

The last of those is where most of the value is. "Payment authorised or declined" tells you that your system depends on an answer from a third party in the middle of a user's request, which raises the question of what happens when that answer is slow or absent. An unlabelled arrow would have hidden it.

## What the Diagram Is Actually For

It looks almost too simple to be worth an hour, so it is worth being precise about what an hour buys.

**It fixes the scope boundary.** The rectangle is a contract about what you are building. The examination portal is outside it, so its behaviour is a constraint and not a feature you can change. Teams that skip this diagram routinely discover in month three that half the team believed something was in scope and half believed it was not.

**It produces a complete integration inventory.** Every arrow is an interface that must be specified, versioned, authenticated, monitored, and tested. Nine arrows means nine sets of credentials to manage and nine formats to agree. Counting them before estimating is how estimates stop being fiction.

**It exposes the failure surface.** This is the use I value most. Every external box is something that can be down, slow, or wrong while your code is perfectly correct. Read Kavya's diagram as a list of ways to fail and you get: the payment gateway can time out mid-payment, the school ERP can return stale roll data, the SMS provider can silently drop receipts, the exam portal can consume yesterday's file twice, the accounting export can be rejected for a format change nobody announced. Every one of those is a design conversation, and every one is invisible until the diagram exists.

**It assigns ownership.** Each external box belongs to someone with a name and a phone number, frequently outside your organisation. When the receipt SMS stops arriving at 11 p.m., knowing whose problem it is has real value.

**It onboards people in five minutes.** Kavya's first week would have been an afternoon.

## What It Deliberately Refuses to Show

A context diagram shows no internal components, no databases that belong to your system, no services, no sequencing, no technology choices. That refusal is the feature.

The moment you draw your own database inside the box, the diagram starts competing with the architecture diagram and the audience changes. A context diagram is meant to be readable by a school principal and a finance controller, neither of whom benefits from knowing you use a message queue. Its job is to answer one question completely rather than several partially.

This is formalised in the C4 model, which arranges architecture diagrams in four zoom levels: **Context** (this diagram, your system and its neighbours), **Container** (inside the box: the web app, the API, the database), **Component** (inside one container), and **Code** (classes, if anyone needs it). The discipline is to keep exactly one question per level. Almost every unreadable architecture diagram you have seen is two or three of these levels drawn on top of each other.

An older name for the same idea is the **level 0 data flow diagram**, from structured analysis. The notation differs slightly, the intent is identical.

## Context Diagram Against Use Case Diagram

These two get confused because both draw a boundary with people around it. They answer different questions.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Aspect</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Use case diagram</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">System context diagram</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Question answered</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who can do what with it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What does it exchange with the outside world?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Inside the boundary</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many ovals, one per goal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nothing, a single opaque box</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Emphasis</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Functional scope and roles</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dependencies, data flows, failure surface</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Best read by</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The approver checking nothing is missing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The architect and the operations team</td>
    </tr>
  </tbody>
</table>

Draw both. They take ninety minutes together and they disagree with each other productively: an external system on the context diagram with no corresponding use case usually means a background integration nobody has specified, which is exactly the examination portal.

![Kavya compares a one-black-box context diagram with a use case diagram of actors and goals](images/06_concept_context_vs_use_case.png)

## How to Draw One Without Missing Anything

A repeatable procedure, since completeness is the entire point:

1. **Name the system precisely** and draw one box. If you cannot name it in three words, your scope is not settled and no diagram will settle it for you.
2. **List every human role** that interacts with it, using the stakeholder work from the earlier lesson. Roles, not job titles.
3. **List every external system**, using three prompts that catch what memory misses: where does data come *from* that you do not create, where does data *go* that you do not consume, and who is notified when something happens. The third prompt is what surfaces SMS providers and audit systems.
4. **Follow the money and the paperwork.** Anything involving payment, tax, statutory reporting, or an audit trail almost always crosses a boundary you have not drawn yet.
5. **Label every arrow with a noun phrase and a direction.** If you cannot say what travels along it, you do not yet understand the integration.
6. **Walk it with two people who were not in the room**, ideally one from operations and one from the business side. The nine boxes on Kavya's final diagram came from six people, and no smaller number would have produced all nine.

The commonest mistakes are drawing internal components inside the box, drawing arrows without labels, omitting systems that only receive data because they feel passive, and treating the diagram as a one-time artefact. It should be updated whenever an integration is added, and reviewed at the start of every significant piece of work, because a new arrow is always a new failure mode.

## Your Turn

Draw the system context diagram for your college's examination system, or any system whose workings you can reason about from the outside.

Put one box in the middle and give it a precise name. Then place every human role and every external system around it, and hold yourself to finding at least seven external boxes, because the first four will come easily and the last three are where the exercise teaches. Use the three prompts above to hunt for the ones you missed: data you do not create, data you do not consume, and parties who get notified.

Label every arrow with a noun phrase and a direction, and then do the part that turns a drawing into design work. Beside each external box, write one sentence describing what your system should do when that box is unavailable for two hours. For some of them the answer is comfortable, such as queueing the SMS receipts and sending them later. For at least one it will not be, and that box, the one whose failure you have no answer for, is the riskiest dependency in your architecture. The next lesson is about naming those hard edges explicitly, as constraints and assumptions, before they name themselves.
