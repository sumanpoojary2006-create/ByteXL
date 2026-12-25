## Introduction

A security review runs after deployment and finds a public storage bucket, a vulnerable dependency, and a secret committed to the repository.

All three were detectable earlier. The bucket configuration existed in an infrastructure file that a policy check could have evaluated before it was applied. The dependency was flagged in a public advisory two months before the release. The secret would have been caught by a scanner in the editor, before it ever entered version history.

Found where they were found, each requires an emergency release. Found where they could have been found, each takes minutes. The difference is not better tooling; the same tools would have found them. It is where in the workflow the feedback arrives.

**Definition:** `DevSecOps` integrates security ownership, automation, feedback, and evidence into development and operations workflows, so that the people making a change receive security feedback while they still have the context to act on it.

![Public storage, a vulnerable dependency, and a committed secret cost far more when discovered only after deployment](./images/04_intro_cost_of_late_findings.png)

## The Cost of a Finding Rises With Its Age

A leaked secret detected in the editor is removed before it enters version history, and the incident is over.

The same secret found after deployment must be revoked, rotated everywhere it was used, investigated for any use by others, and removed from a history that has been cloned to every developer's machine. One is a keystroke; the other is an afternoon and a report.

This is the cost-of-change curve from requirements engineering, applied to security, and it is the entire argument for the practice. **DevSecOps is not about adding security steps; it is about moving existing ones earlier.**

## Place Each Control Where It Is Actionable

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Lifecycle point</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Security activity</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Feedback form</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Should it block?</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Plan</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Abuse cases, security acceptance criteria</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Acceptance criteria in the ticket</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Not applicable</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Secret detection, static analysis in the editor</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate, to the author</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, but fix before commit</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pull request</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dependency scan, targeted code analysis</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Comment on the change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only high-confidence findings</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Build</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Artefact scan, SBOM generation, signing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Build result</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes for critical, verified findings</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deploy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Infrastructure policy evaluation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Blocked unsafe change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, this is the guardrail</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Operate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Runtime detection, posture findings</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Incident or backlog item with an owner</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Not applicable</td>
    </tr>
  </tbody>
</table>

The principle behind the table is that **fast, high-signal checks belong near the developer, and slower or deeper checks belong at controlled gates.** A scan taking twelve minutes cannot run on every keystroke; a secret detector taking fifty milliseconds should.

![DevSecOps places fast security feedback, risk-based gates, and evidence throughout planning, coding, building, testing, deployment, and operation](./images/04_concept_devsecops_feedback.png)

## Gates Must Be Trustworthy to Be Tolerated

A **gate** is a rule that must pass before a change proceeds. Gates are the most contested part of this practice, and the contest is usually justified.

If every low-confidence warning blocks delivery, developers learn to bypass the system, and the bypass becomes routine. Once that happens the gate has negative value, because it produces both friction and false assurance.

Three rules keep gates credible. **Block only on findings that are both important and reliable**, meaning high severity and low false-positive rate; route everything else to a backlog with an owner. **Give every blocking finding a remediation path**, not just a rule identifier, because a developer who cannot tell what to do will ask for an exception. And **make exceptions time-bounded and visible**, since a waiver with no expiry is a permanent decision made by whoever was in a hurry.

## Measure Escape, Not Activity

The most common measurement error in this area is counting scans, findings, or tools, all of which reward activity rather than risk reduction. A team can double its findings by adding a noisier scanner and has improved nothing.

Better measures ask whether problems are being caught earlier and fixed faster:

- **Escaped defects**: security issues found in production that an earlier stage could have caught. This is the direct measure of whether the pipeline is working, and it should fall over time.
- **Time to remediate**, segmented by severity, which shows whether findings turn into fixes.
- **Stage of detection**, the proportion caught at editor, pull request, build, deploy, and runtime. Movement leftward is the goal.
- **Gate bypass rate**, which reveals whether the gates are trusted or routed around.

The last one is the honest one. A rising bypass rate means the gates are wrong, not that the developers are, and treating it as a discipline problem rather than a design problem is how these programmes fail.

## Ownership Stays With the Team

A final point that determines whether any of this works. DevSecOps is not a security team embedded in a pipeline. It is the delivery team owning the security of what it ships, with automation and specialists supporting them.

That has a specific implication for how findings are routed. A finding sent to a central security queue becomes someone else's problem and ages there. A finding sent to the team that introduced it, with enough context to act, gets fixed in the same week, because the people who wrote the code still remember it.

The security specialists' role shifts accordingly: building the paved road, writing the policies as code, tuning the gates, and handling the cases that genuinely need expertise, rather than triaging a queue of other teams' findings.

## Supply Chain Integrity Is Now Part of the Pipeline

A change in the threat landscape has made the build pipeline itself a target. Compromising a widely used dependency or a build system reaches every downstream consumer at once, which is a far better return for an attacker than compromising one application.

Four controls address this, and they have moved from advanced to expected.

A **software bill of materials** lists every component and version in a build. Its value appears when a widely used library is found vulnerable and the question is which of your two hundred services contain it. Without an SBOM that question takes days; with one it takes a query.

**Artefact signing** proves that the thing being deployed is the thing your pipeline built. Without it, an attacker who can write to your artefact repository can substitute a modified image and the deployment will accept it.

**Provenance attestation** records how an artefact was built: which source commit, which builder, which parameters. It lets a deployment gate refuse anything not produced by the trusted pipeline from reviewed source.

**Isolated, ephemeral builders** prevent one build from contaminating the next, and stop a compromised build from persisting.

The connecting idea is that the pipeline holds credentials to production and is therefore a production system. It deserves the same access control, logging, and review as the workloads it deploys, and in many organisations it currently receives less.

## Why Teams Resist, and What Changes It

Technical arguments rarely fail on their merits here. They fail because a pipeline that produces noise costs the team more than it saves, and people respond rationally to that.

Three changes convert resistance into adoption, and none is about persuasion.

**Make the secure path the fast path.** A vetted base image, an infrastructure module with sensible defaults, and a pipeline template that already includes the checks mean the compliant route is less work than the alternative. This is the paved road from the governance lesson, and it is the single most effective intervention available.

**Tune before enforcing.** Run new checks in reporting mode, measure the false-positive rate against real changes, fix the rule, and only then let it block. A gate that is trusted from the first day it blocks is worth ten that were switched on early and are now routed around.

**Give findings context and an owner.** A finding that names the file, the line, the fix, and the person is actionable. One that names a rule identifier and a severity is a ticket somebody will close as won't-fix.

The measure that tells you whether this is working is not how many checks exist. It is whether developers report that the pipeline helps them, and whether the bypass rate is falling.

## Start With One Check, Not a Platform

Organisations adopting this practice frequently attempt to install everything at once: scanners at five stages, gates on all of them, a dashboard, and a policy. The result is noise, resistance, and a bypass culture that takes years to undo.

The reliable sequence starts with the single highest-value check and earns the right to add the next.

Secret detection is usually the correct first choice. It has an extremely low false-positive rate, the finding is unambiguous, the fix is clear, and the cost of the failure it prevents is high. Running it in the editor and at the pull request, with no gate at first, establishes that the pipeline produces useful signal.

Infrastructure policy evaluation is often second, because it prevents the misconfiguration class that dominates cloud incidents, and because it can run against a plan before anything is applied.

Dependency scanning comes later than teams expect, not because it is unimportant but because it produces high volume and needs prioritisation by reachability and exposure to be actionable. Introducing it early, ungated and untuned, is the most common cause of a team concluding that the whole practice is noise.

The general rule is to add a check only when the previous one is trusted, tuned, and being acted on. A pipeline with three trusted checks outperforms one with nine that everybody routes around.

## Your Turn

Take these five checks and place each at the stage where it would be most useful: secret detection, dependency scanning, infrastructure policy evaluation, artefact signing, and runtime anomaly detection. For each, choose editor, pull request, build, deployment, or production, and justify the choice by how quickly the result arrives and how reliable it is.

Then decide, for each, whether it should block a release or create follow-up work, and write the condition. "Block on critical severity with a known exploit, create a backlog item otherwise" is a policy; "block on anything critical" usually is not, because it will be bypassed within a month.

Finally, take a real security issue that reached production in a system you know. Work backwards through the stages and identify the earliest one that could have caught it, and what would have had to exist there. That single trace is the most useful DevSecOps exercise available, because it converts an abstract pipeline discussion into a specific missing check.
