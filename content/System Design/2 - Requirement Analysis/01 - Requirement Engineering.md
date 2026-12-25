## Introduction

Nithya's first assignment at her new job is one sentence long. The head of HR wants "a leave management system for our two hundred employees, something simple, we are drowning in emails."

She builds it in five weeks and it is, by any code-quality measure, good. Employees apply for leave, managers approve, a dashboard shows balances. She demonstrates it on a Thursday, and the room is quiet in a way she has not anticipated.

The HR head asks what happens when a manager is themselves on leave. Nithya has not considered it. The finance controller asks whether unused leave carries into the next financial year, because the audited accounts depend on that number, and she has not considered it either. A regional manager mentions that his factory staff work a six-day week on a different leave policy from the office staff, which the system has no concept of. Someone from the legal team asks whether an employee can see another employee's medical leave, and the honest answer is yes, because Nithya never imagined anyone would object.

Five weeks of correct code, and it cannot go live. Not one of these problems is a bug. Every one of them is a fact about the business that existed all along, that nobody wrote down, and that nobody asked for. The work of asking, systematically and before building, has a name.

**Definition:** `Requirement engineering` is the disciplined process of discovering, analysing, documenting, validating, and managing what a system must do and how well it must do it, so that the description the team builds against is complete, agreed, and testable rather than assumed.

![Nithya discovers that correct leave-management code cannot launch because essential business rules were never gathered](images/01_intro_nithya_missing_requirements.png)

## Why the Hardest Part Is Not the Building

Beginners assume requirements are given, the way a textbook problem is given, and that engineering begins afterwards. In real work the requirement is never given. It exists in fragments distributed across several people's heads, and most of those fragments have never been said aloud because the people holding them do not know they are unusual.

Three properties of human beings make this genuinely hard, and none of them is anyone's fault.

- **People cannot describe what they do.** The finance controller has carried forward unused leave every March for eleven years. It is so routine that it does not register as a rule worth mentioning. This is called tacit knowledge, and it is invisible precisely in proportion to how well-established it is.
- **People describe solutions, not needs.** "We need an Excel export" is a proposed solution. The need underneath might be "I have to send a headcount summary to the auditor every quarter," which a scheduled report would serve better. Taking the solution at face value builds the wrong thing efficiently.
- **People disagree without knowing it.** The HR head means "simple" as "few screens". The regional manager means "simple" as "works the way our factory already works". Both agree the system should be simple, and they have agreed on nothing.

To this add the reason requirement work pays for itself, which is the cost-of-change curve. A misunderstanding caught during a conversation costs a conversation. The same misunderstanding caught in code costs a rewrite of a module. Caught after launch, it costs a data migration, an apology, and often a rollback of decisions that other teams have already built on. The multipliers people quote vary, but the shape does not: **the cost of fixing a requirement defect rises by roughly an order of magnitude at every stage it survives.** The six-day factory week would have cost Nithya one question in week one. It will now cost her a change to the leave-accrual model, which every existing record already depends on.

## The Five Activities

Requirement engineering is not a phase that finishes. It is five activities that recur, and naming them is what lets you notice which one you are currently skipping.

**Elicitation** is discovery: getting requirements out of people, documents, and existing systems. It is active, not receptive. You are not taking dictation, you are investigating.

**Analysis** is making sense of what you gathered: resolving contradictions, spotting gaps, grouping related needs, and separating a real requirement from a preference. This is where you find that the HR head and the regional manager disagree.

**Specification** is writing it down in a form the team can build against and the stakeholder can check. This is where use cases, user stories, and context diagrams, the next three lessons, do their work.

**Validation** is confirming with the people who asked that the written thing is what they meant, before anyone builds it. The critical question is not "does this look right" but "how would we test that this is satisfied", because a requirement nobody can test is a sentence, not a requirement.

**Management** is handling the fact that requirements change. New regulation arrives, the company acquires a factory, priorities shift. Management means every requirement has an identity, a version, a rationale, and a trace to the code and tests that satisfy it, so that when it changes you can find everything it touches.

## How Requirements Are Actually Elicited

Elicitation has techniques, and choosing between them matters more than doing any of them thoroughly.

**Interviews** are the default, and their weakness is that people report their process rather than perform it. Ask open questions first ("walk me through the last leave request you handled") and closed ones only to confirm. The single most productive interview question in this entire field is "when was the last time this went wrong?", because exceptions are where the undocumented rules live.

**Observation** means watching the work happen. It is the only reliable way to surface tacit knowledge. If Nithya had sat beside the HR executive for one afternoon, she would have seen the separate spreadsheet for factory staff within twenty minutes, because it is on screen constantly and nobody thinks to mention it.

**Document and system analysis** means reading the forms, policies, and spreadsheets already in use. The existing leave-application email template encodes more rules than anyone can recite from memory.

**Prototypes and mockups** work because people are far better at criticising something concrete than at describing something abstract. A clickable screen showing a leave request with no approver assigned would have raised the manager-on-leave problem immediately.

**Workshops** put the disagreeing parties in one room deliberately. The HR head and the regional manager will resolve "simple" in ten minutes face to face, and never by email.

## What Separates a Requirement From a Wish

A statement earns the name requirement when it has a specific set of properties. Learn these as a checklist and run every sentence you write through it.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it demands</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">A statement that fails it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Unambiguous</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exactly one reading is possible</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"The system should be user friendly"</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Testable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A pass or fail can be demonstrated</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"Leave approval should be fast"</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Complete</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Covers the exception, not just the happy path</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"A manager approves the request" (and if absent?)</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Consistent</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does not contradict another requirement</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"All staff get 24 days" beside "factory staff get 18"</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Feasible</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Achievable within budget, time, and technology</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"Zero downtime, ever, on one server"</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Traceable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Has an identity, an owner, and a stated reason</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An unattributed line in a chat message</td>
    </tr>
  </tbody>
</table>

The testability property does most of the work. Rewrite "leave approval should be fast" as "a submitted leave request appears in the approver's queue within five seconds, measured at p95" and three things happen at once: the ambiguity dies, an argument about whether five is the right number becomes possible, and a test can be written. Every vague requirement is a disagreement that has not surfaced yet.

## The Requirement Nobody States

A theme worth carrying for the rest of your career: **the requirements that hurt you are almost never the ones that were stated wrongly, they are the ones nobody thought to state at all.**

Every one of Nithya's five failures is of this kind. Not one stakeholder gave her a wrong instruction. They gave her incomplete ones, and incompleteness is invisible by construction, since you cannot notice the absence of a thing you have never heard of.

This is why elicitation leans so hard on exceptions, edge cases, and history. Useful habits that surface the unstated:

- Ask what happens when the normal actor is unavailable, which finds the manager-on-leave gap.
- Ask who else sees this data, which finds the medical-leave privacy gap.
- Ask what is different for any group that is not the group in front of you, which finds the factory staff.
- Ask what happens at year end, month end, or shift change, because periodic processes hide the most rules.
- Ask what someone downstream does with the output, which finds the finance controller's audit dependency.

Five questions, none technical, and each one would have saved a week. That ratio is why requirement engineering is not paperwork standing between you and the interesting part. It is the highest-leverage engineering there is, precisely because it is done before anything expensive exists.

![Nithya examines visible feature requests above an iceberg and hidden business rules below it before following the five requirement-engineering stages](images/01_concept_hidden_requirements_iceberg.png)

## Your Turn

Take the same one-line brief Nithya was given, "a leave management system for two hundred employees, something simple", and spend twenty minutes turning it into an elicitation plan rather than a design.

List every distinct kind of person who touches leave in a company: the employee, the approving manager, HR, finance, legal, the payroll processor, the auditor, and anyone else you can justify. Beside each, write the one question you would ask them that you believe no other person on your list could answer. The discipline is in the uniqueness: if two people could answer the same question, you have not yet found what that person specifically knows.

Then take any three of your questions and write, for each, the requirement sentence you would expect to result, in the testable form described above with real numbers in it. Finally, mark which of your three would have been most expensive to discover after launch, and note what it was about that requirement that made it both easy to miss and costly to fix. That combination, low visibility and high reversal cost, is the exact profile of the requirement that ends projects, and the next lesson gives you a vocabulary for sorting requirements so that fewer of them slip through.
