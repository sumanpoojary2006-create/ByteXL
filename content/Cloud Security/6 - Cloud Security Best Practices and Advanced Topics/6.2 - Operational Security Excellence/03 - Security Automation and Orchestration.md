## Introduction

An analyst receives an alert about a suspicious IP address. She copies it into a threat intelligence tool, searches the SIEM for related activity, looks up which asset the address contacted, finds the owner in a spreadsheet, opens a ticket, and messages an administrator to revoke a token.

The work is entirely predictable, takes twenty-five minutes, and produces different results depending on who is on duty, because the third analyst does not know about the spreadsheet.

Automation can perform the individual steps. Orchestration connects the steps, the tools, the approvals, and the people into one workflow. The distinction is like an automatic door and an airport journey: one performs a single action, and the other coordinates many actions toward an outcome.

**Definition:** `Security automation` performs defined actions with technology, while `orchestration` coordinates tools, data, approvals, and human decisions across a complete workflow.

![An analyst spends twenty-five repetitive minutes looking up one suspicious IP across siloed tools and inconsistent ownership data](./images/03_intro_automate_lookups.png)

## Automate Stable Decisions, Not Ambiguity

Good automation candidates share five properties: they are frequent, **deterministic**, auditable, reversible, and low-risk.

Deterministic means the same known inputs produce the same decision. Enriching an alert with the asset owner and its classification is deterministic, because the answer is a lookup. Deciding whether a senior employee's unusual access pattern is malicious is not, because it depends on context that is not in any system.

That distinction sets the boundary. Automate the lookup, the correlation, the evidence gathering, and the ticket creation, which is most of the twenty-five minutes. Leave the judgement to the analyst, and give them the assembled context so the judgement takes two minutes instead of twenty-five.

The mistake to avoid is automating a process nobody has yet defined. **Automating an unclear process makes inconsistent decisions faster and at greater scale.** Document and stabilise the manual decision first; if two analysts disagree about what to do, the playbook will encode whichever one wrote it.

## The Machinery, by Provider

Orchestration does not require a dedicated product. Every cloud assembles the same three pieces: something that emits a finding, something that routes it, and something that runs the steps.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Piece</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">AWS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Azure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Google Cloud</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Emits the finding</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">GuardDuty, Security Hub, Config</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Defender for Cloud, Sentinel</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Command Center</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Routes it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">EventBridge rules</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sentinel automation rules</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pub/Sub notifications</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Runs the steps</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Step Functions, Lambda, SSM Automation runbooks</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Logic Apps playbooks</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Functions, Workflows, Chronicle SOAR</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Lets a human trigger it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Hub custom actions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Run playbook from an incident</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SCC finding actions</td>
    </tr>
  </tbody>
</table>

The fourth row is underrated and worth building early. A **custom action** puts a button next to a finding that an analyst presses to run the playbook on that specific case. It gives you the whole workflow with a human as the trigger, which is the safest possible starting point: the automation does the twenty-five minutes of work, and a person still decides that it should happen at all.

A concrete routing rule shows how little there is to it.

```json
{
  "source": ["aws.guardduty"],
  "detail-type": ["GuardDuty Finding"],
  "detail": {
    "severity": [{"numeric": [">=", 7]}],
    "type": ["UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.*"]
  }
}
```

That rule, attached to a Step Functions state machine, is the skeleton of the leaked-credential playbook this lesson keeps returning to.

## Levels of Automation, With Their Guardrails

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Level</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Guardrail required</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Enrichment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Add identity, asset owner, and classification to an alert</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Trusted data sources; stale data produces confident errors</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Triage</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Set priority from deterministic rules</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Analyst can override, and overrides are measured</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Containment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Revoke an exposed key, isolate a workload</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Approval gate or a tightly bounded risk threshold</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remediation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Correct a known configuration drift</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reversible action, validation, and notification to the owner</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reporting</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assemble an evidence package</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity protection and access control on the output</td>
    </tr>
  </tbody>
</table>

The progression matters. Teams that begin at the enrichment level and move down as trust is earned end up with automation that is used. Teams that begin at containment produce an incident of their own within the first quarter.

## The Approval Gate Is a Design Pattern, Not a Delay

Containment actions usually want a human decision without losing the speed of the automation. The pattern that achieves both is a workflow that pauses and waits for a callback.

In Step Functions this is the task token pattern: the workflow performs all the enrichment, posts a message to the responder with the assembled context and two buttons, and holds its state until one is pressed or a timeout expires. Logic Apps and Workflows have equivalent approval steps.

Three details make the difference between a gate people use and one they resent.

**Present the decision, not the alert.** The message should say what was found, what will be done, what the blast radius is, and who owns the affected resource. An analyst approving with all of that in front of them is making a judgement in thirty seconds.

**Set a timeout with a defined default.** What happens at 3 am when nobody presses anything? For a high-confidence leaked key, timing out into containment may be correct. For isolating a production workload, timing out into escalation is correct. Decide deliberately, because leaving it undefined means the workflow hangs and nothing happens at all.

**Record who approved and on what evidence**, which turns the gate into the audit trail as well as the control.

## Bounded, Reversible, and Observable

Three properties keep automated action from becoming its own outage.

An **idempotent** action is safe to repeat: disabling an already-disabled token succeeds quietly rather than erroring or doing something new. This matters because workflows retry after timeouts and partial failures, and the same alert can fire twice. A non-idempotent containment action executed three times is three times the blast radius. In practice this means designing steps around a stable identifier for the case, so a repeated execution recognises work it has already done.

**Reversibility** means every automated change can be undone, and the undo path is tested. Quarantining a workload should be a single command to reverse, and someone should have run that command in a drill.

**Observability** means each step records what it changed, on what evidence, and under whose authority. Without this, an automated action becomes an unexplained change that the owning team discovers as a mystery, which destroys trust in the platform quickly.

To these, add two operational controls: a **timeout** on every step, so a hung dependency does not leave the workflow half-completed, and a **human stop control** that halts all running playbooks, because the failure mode you cannot predict is the one you most need to be able to interrupt.

![A guarded orchestration playbook automates deterministic work, reserves judgment for people, contains reversibly, and records evidence](./images/03_concept_guarded_orchestration.png)

## Containment Without Destroying Evidence

A specific tension appears the first time a playbook touches a compromised resource, and it is worth resolving in the design rather than during the incident.

The instinct is to remove the problem: delete the access key, terminate the instance, drop the role. Every one of those destroys evidence the investigation will need, which is the point Module 5's incident response material makes at length.

The pattern that satisfies both is to **neutralise rather than delete**. For a leaked access key, deactivating it stops its use while preserving the key's identity and history for the investigation.

```bash
# Neutralise, preserving the identity and its history for investigation
aws iam update-access-key \
  --user-name build-svc --access-key-id AKIAEXAMPLE --status Inactive

# Stronger, and still reversible: attach a deny-everything quarantine policy
aws iam attach-user-policy --user-name build-svc \
  --policy-arn arn:aws:iam::aws:policy/AWSCompromisedKeyQuarantineV3
```

The quarantine policy in the second command is provided by AWS for exactly this purpose, and it is the better default: it stops the identity acting while leaving every artefact in place. The equivalent instinct applies to compute, where isolating an instance by moving it to a restrictive security group preserves memory and disk for forensics, whereas terminating it does not.

## Least Privilege Applies to Robots Too

An automation identity that can revoke any credential, isolate any workload, and modify any policy is the most powerful identity in the environment, and it authenticates without a human present.

It deserves stricter treatment than a human administrator, not looser. Scope its permissions to exactly the actions its playbooks perform, on exactly the resources they touch. Use short-lived platform-issued credentials rather than a stored key, as Module 2 argued. Log every action it takes to a store it cannot write to. And alert on its use outside expected patterns, since an attacker who captures the automation identity has captured a tool designed to make sweeping changes quickly.

Two additional restrictions are worth applying specifically to this identity. Constrain it by condition so that it can only act on resources carrying particular tags, which prevents a correct action from reaching the wrong estate. And give each playbook its own role rather than sharing one automation identity across all of them, so that a flaw in the low-risk enrichment playbook does not inherit the containment permissions.

This is the machine identity point from the zero trust lesson arriving with unusually high stakes, because this particular machine identity was built to act.

![A SOC engineer contrasts one overprivileged automation role with separate least-privileged playbook roles, tagged scope, short-lived credentials, approval gates, and immutable logs](./images/03_concept_robot_least_privilege.png)

## Failure Modes With Large Blast Radius

Automation failures are qualitatively different from manual ones, because they execute at machine speed across the whole estate before anyone notices.

The recurring patterns: an overprivileged bot performing a correct action on the wrong resources; a non-idempotent step executed repeatedly by retries; a missing timeout leaving workflows half-completed with resources in an inconsistent state; errors swallowed silently so the playbook reports success; and no rollback, so recovery is manual and slow at exactly the moment speed matters.

Two more are specific to cloud and catch people out. **API throttling**: a playbook that fans out across four hundred accounts will be rate-limited, and a version without backoff will fail on an unpredictable subset, leaving partial containment that nobody can see. And **cross-account assumptions**: a playbook tested in the security account behaves differently when the target resource is in a member account with a different role path.

The defence is to test the unhappy paths before deploying. Run the playbook with a dependency unavailable, with stale data, with the same alert delivered twice, with the API throttling, and with an action that fails halfway. A playbook that has only ever been tested on the success path will meet its first failure in production.

## Measure Time Saved and Errors Avoided

Automation is easy to justify with intuition and hard to justify with evidence, which is why programmes lose funding after the initial enthusiasm.

Three measures make the case honestly. **Analyst time returned**, calculated as the frequency of the case multiplied by the minutes saved, which for the opening scenario is a straightforward twenty-five minutes per occurrence. **Consistency**, measured as variance in how the same case is handled across analysts and shifts, which automation reduces to zero by construction. And **time to containment** for the specific case, which is the measure that connects to actual risk reduction.

Set the baseline before automating. Teams routinely skip this and are then unable to demonstrate improvement, which makes the next investment harder to argue for.

## Start With the Case You Handle Most

Choosing the first playbook well determines whether the programme survives.

The right first candidate is high-frequency, low-ambiguity, and low-risk, which usually means enrichment of a common alert type rather than any containment action. It builds the integrations, establishes the audit trail, and demonstrates value without the possibility of a large mistake.

The wrong first candidate is the dramatic one: automatically isolating hosts on detection of a suspicious process. It is appealing, it is high-risk, and a single false positive that takes down a production service in the first month will end the programme regardless of how sound the concept was.

The general sequence is to automate the gathering, then the recommending, then the acting, and to earn each step by demonstrating the previous one is reliable.

## Playbooks Are Code and Decay Like Code

A playbook depends on API shapes, log formats, tool versions, permission models, and organisational processes, all of which change. A playbook written a year ago and never exercised has probably stopped working, and it will fail at the moment it is most needed.

The consequence is that automation requires the same lifecycle discipline as any other software. Version it in source control, review changes, test it against a representative environment on a schedule, and monitor its execution success rate as a signal in its own right.

That last measure is the practical one. A playbook whose success rate has quietly fallen from ninety-eight percent to sixty is telling you that something upstream changed, and it is far better to learn that from a dashboard than from an incident.

Two further habits help. **Retire playbooks that are no longer used**, since an unused playbook still holds permissions and still presents an attack surface. And **document what each playbook assumes**, because the assumption that a particular field exists in an alert is exactly what breaks silently when the alert source is upgraded.

## Automation Does Not Reduce Headcount

A claim frequently made when funding these programmes, and worth correcting because it sets an expectation that will not be met.

What automation changes is what analysts spend their time on. The twenty-five minutes of copying identifiers between tools is not skilled work, and removing it does not remove the analyst; it moves them to the judgement, the hunting, and the detection engineering that only a person can do.

Programmes sold on headcount reduction tend to be measured against that promise, fail to meet it, and lose support. Programmes sold on faster containment and consistent handling are measured against outcomes they actually deliver.

## Your Turn

Design a playbook for a leaked cloud access key, which is frequent, deterministic, and high-value.

Separate it into five phases and be explicit about which are automatic and which require a person: enrichment, analyst decision, containment, verification, and audit. Most teams automate the first, fourth, and fifth immediately, gate the third, and never automate the second.

Write the containment step as an actual command, and check it against the evidence question: does your step neutralise the credential or destroy it? If it deletes anything the investigation would want, replace it with the reversible equivalent.

Then specify the automation identity's permissions as a list of exactly the actions it needs. If your list includes anything broader than the playbook uses, narrow it, and decide whether this playbook should have its own role rather than sharing one.

Finally, answer four failure questions in writing. What happens if the identity service is unavailable halfway through? What happens if the same alert fires twice within a minute? What happens at 3 am when the approval gate times out and nobody has pressed anything? And what does the owning team see when their key is revoked? The last is the one that determines whether the automation is welcomed or quietly disabled after its first success.
