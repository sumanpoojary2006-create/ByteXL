## Introduction

A product team schedules its security review for the week before launch. The review finds three things.

One service account can read every customer record, because it was created early for convenience and never narrowed. Several internal components are directly reachable from the internet, because the network was laid out before anyone asked which parts needed to be public. And an upload feature accepts any file from any signed-in user and processes it with elevated permissions.

None of the three is a missing tool. Each is a consequence of an architecture chosen without asking how the system could be misused, and each would now require changing that architecture to fix. The team has a week.

Security by design moves those questions to the point where the answers are still cheap: while requirements, data flows, identities, and boundaries are being decided.

**Definition:** `Security by design` integrates risk reduction, safe defaults, and verifiable controls into requirements and architecture from the beginning, rather than adding controls to a finished system.

![A security review one week before launch discovers architectural risks that now require expensive redesign](./images/01_intro_late_design_findings.png)

## The Principles, With a Concrete Example

The core principles are least privilege, defence in depth, secure defaults, complete mediation, separation of duties, simplicity, minimising attack surface, and designing for failure. They become far easier to hold with one worked example.

Take an image-processing service that needs to read uploaded files.

**Least privilege** gives it read access to one bucket, not to storage generally. **Secure defaults** make new buckets private, so a forgotten setting fails closed rather than open. **Defence in depth** adds an independent check, validating the file before processing, so that a flaw in one control is not the whole defence. **Complete mediation** ensures every access is checked rather than only the first, which is why a permission cached at login is a design weakness. **Separation of duties** means the identity that processes images cannot also delete the audit log. **Simplicity** keeps the boundary small enough to reason about, because a control nobody understands is a control nobody can verify. And **designing for failure** asks what happens when the validator is unavailable: does the service process the file anyway, or refuse?

That last question is the one teams answer badly. **Fail closed for security decisions and fail open for availability decisions**, and be explicit about which you are making, because a system that grants access when the authorisation service is down has quietly decided that availability outranks security.

## Turn Principles Into Testable Criteria

A principle that is not attached to a boundary, a control, an owner, and a test is a slogan.

The conversion device is a security acceptance criterion, written beside the functional ones. "The upload is secure" is untestable. "A signed-in user cannot download a file owned by another account" is a test somebody can write and a tester can run.

Good criteria share three properties: they describe observable behaviour, they name the actor and the resource, and they can fail. Written that way they survive handover, appear in the pipeline, and stop being a matter of opinion in review.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Principle</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Architecture move</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Benefit</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Least privilege</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Narrow roles and scopes to one purpose</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reduced blast radius when a credential leaks</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Defence in depth</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Independent control layers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One control failing is not the whole defence</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Secure default</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private and denied initially</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Forgotten settings fail closed</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separation of duties</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Split sensitive authority across identities</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A single compromise cannot complete the action</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Simplicity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Small, understandable boundary</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fewer hidden flaws, easier verification</td>
    </tr>
  </tbody>
</table>

![Security-by-design principles protect an image-processing service through least privilege, private defaults, layered validation, separation, and safe failure](./images/01_concept_security_by_design.png)

## Abuse Cases Belong Beside User Stories

Requirements work captures what a user wants to do. Security requires also capturing what someone might want to do that you would rather they could not, and this is the step most often skipped.

An **abuse case** is a user story written from an adversary's point of view: as an attacker, I want to change the account number in the URL so that I can read another customer's order. Written down, it becomes a test. Left unwritten, it becomes the finding in the week before launch.

Three prompts generate most of them. What would someone gain by accessing this data? What would they gain by changing it? What would they gain by making it unavailable? Running those three questions across each user journey takes an hour and produces most of the security requirements the system needs.

## Embed It in the Lifecycle

1. During discovery, identify the protected assets, the user journeys, privacy obligations, abuse cases, and the failure outcomes that would be unacceptable.
2. Mark the trust boundaries on the design, and apply least privilege, secure defaults, separation of duties, and defence in depth at each crossing.
3. Write security acceptance criteria alongside functional requirements, in testable language.
4. Choose approved building blocks, and record the significant security decisions, their assumptions, and the residual risks accepted.
5. Verify through threat modelling, pipeline checks, adversarial testing, and production telemetry, rather than by reviewing the diagram.

The fourth step deserves emphasis because it is the one that pays off years later. A recorded decision with its assumptions lets a future team see that the decision has expired, which is the architecture decision record idea applied to security.

## When Security Arrives After the Design

Late review has predictable consequences beyond the obvious one of finding problems too late.

It encourages complex custom controls, because the clean structural fix is no longer affordable and a compensating mechanism is bolted on instead. It verifies diagrams rather than production behaviour, since running systems are harder to inspect than documents. It misses privacy and abuse cases entirely, because those had to be captured during requirements to be captured at all. And it positions security as the function that blocks launches, which is how teams learn to involve it as late as possible, completing the cycle.

## Threat Modelling Is Where the Principles Get Applied

Principles describe what good looks like. Threat modelling is the activity that works out where to apply them, and without it the principles stay general.

The lightweight version is four questions, asked over a design sketch, and it takes an hour rather than a week. What are we building, expressed as a diagram with trust boundaries marked? What can go wrong, using the STRIDE prompts from the threat modelling lesson? What are we going to do about it, as specific controls at specific boundaries? And did we do a good job, meaning has anyone tested that the controls hold?

Two habits make this productive rather than theatrical. **Model the design, not the organisation chart**, since attackers do not respect team boundaries and the interesting weaknesses usually sit between two teams' components. And **timebox it**, because a threat model that takes three weeks will be done once and never repeated, whereas an hour at each significant design change compounds.

The output that matters is not the document. It is a short list of decisions: this boundary needs mediation, this identity needs narrowing, this failure mode needs a defined behaviour, and this assumption needs verifying before we build on it.

## Secure Defaults Do More Than Any Other Principle

If you can act on only one principle, choose defaults, because defaults determine outcomes at a scale no review process reaches.

Every setting has a value that applies when nobody thinks about it, and in a large estate the overwhelming majority of resources are created by people who are thinking about something else. A platform where new storage is private, new databases refuse public network paths, new roles start with no permissions, and new accounts arrive with logging enabled produces a secure estate without anyone being diligent.

The reverse is equally reliable. A platform where any of those defaults is permissive will accumulate exposure in proportion to how many resources it has, and no amount of training corrects it, because training competes with deadlines and defaults do not.

This is why the guardrail work from the governance lesson belongs in this chapter as well. The organisation-level policy that refuses public storage is a secure default expressed at the scale of the whole estate, and it is the mechanism that makes the principle real rather than aspirational.

## Recording What You Decided and Why

A security design decision that is not recorded will be reversed by someone who does not know it was made.

The artefact does not need to be elaborate. For each significant choice, record the decision, the threat it addresses, the assumption it rests on, and the residual risk accepted. Four lines is usually enough.

The assumption line is the one that earns its place. A decision to allow a service direct database access because it sits in an isolated network segment is sound while the segment is isolated. Two years later, when the segment has been merged for an unrelated reason, the original reasoning is invisible and the exposure is silent. Recording the assumption converts a hidden dependency into something a future reviewer can check.

This also gives security review a tractable job. Rather than re-deriving the whole design, a reviewer can read the recorded decisions and test whether their assumptions still hold, which is a question that can be answered in an afternoon.

## Your Turn

Sketch a file-upload feature from the user's browser through to stored data, and mark every trust boundary: the point where data crosses from something you do not control into something you do, and each point where privilege changes.

Write one abuse case using the three prompts above, one least-privilege decision, one secure default, and one independent backup control that would still hold if the first one failed.

Then write two security acceptance criteria that a tester could execute without asking what "secure" means. Aim for the form: a specific actor attempts a specific action on a specific resource, and a specific thing happens.

Finally, answer the failure question explicitly. If the component that validates uploads is unavailable, does your design accept the file or refuse it? Whichever you choose, note who made that choice and what it costs, because that is the sentence the team in the opening scenario never wrote down.
