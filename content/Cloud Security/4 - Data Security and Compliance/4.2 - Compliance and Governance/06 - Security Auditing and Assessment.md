## Introduction

A leadership team reviews a security dashboard showing green across every category. Two weeks later an internal test discovers that a developer account, using ordinary credentials, can read the production customer database.

The dashboard was not lying. It reported that a policy requiring approval for production database access existed, that it was assigned to the right group, and that it had not been modified. Every one of those statements was true. What the dashboard never tested was whether an account outside that group could reach the database anyway, through a role assumed by a build pipeline that had been granted broad permissions eighteen months earlier for a migration that finished long ago.

The control existed. It was correctly configured. It did not work.

That gap, between a control being present and a control being effective, is what auditing and assessment exist to close, and it is why an organisation can hold current certifications and still be compromised in a way its auditors never examined.

**Definition:** A `security audit` evaluates conformity against defined criteria and is usually formal and periodic. A `security assessment` examines whether controls are designed appropriately and operating effectively against actual risk, and is usually broader and more investigative.

![A green access-control dashboard misses an ordinary developer's production path through a stale build-pipeline role](./images/06_intro_green_dashboard_side_door.png)

## Design Effectiveness and Operating Effectiveness

The single most useful distinction in this field, and the one that explains the opening scenario.

**Design effectiveness** asks: if this control operated as described, would it achieve its objective? It is assessed by reading policy, examining configuration, and reasoning about coverage.

**Operating effectiveness** asks: did it actually achieve that, throughout the period, for every case? It is assessed by testing, sampling, and looking at what happened rather than at what was configured.

The dashboard measured design. The internal test measured operation. A control can pass the first and fail the second for entirely mundane reasons: an exception granted and never revoked, a second path nobody mapped, a service account outside the scope of the policy, or a change that took effect only for newly created resources.

The practical rule is that **any control whose failure would be serious deserves at least one test that attempts to defeat it**, not merely a review confirming it is switched on.

## Testing a Control Without Breaking Anything

The opening scenario would have been caught by a single question asked of the platform rather than of a person: can this principal perform this action on this resource? Every major cloud offers an answer, and this is one of the genuine advantages cloud has over traditional infrastructure for assurance work.

On AWS, the IAM policy simulator evaluates the full policy chain, including service control policies and permission boundaries, without performing the action.

```bash
# Ask the platform, rather than asking the team
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::111122223333:role/build-pipeline \
  --action-names rds-db:connect \
  --resource-arns arn:aws:rds-db:ap-south-1:111122223333:dbuser:prod-db/appuser \
  --query 'EvaluationResults[].{Action:EvalActionName,Decision:EvalDecision}'
```

A result of `allowed` for the build pipeline role is the finding, produced in seconds, with no risk and no coordination.

The equivalents are worth knowing by name. **AWS IAM Access Analyzer** goes further than simulation: its external access findings report every resource reachable from outside the account, and its unused access findings identify permissions granted and never exercised, which is the over-privilege problem from Module 2 turned into a report. **Azure** provides Check Access on a resource and the What-If evaluation for Conditional Access policies. **Google Cloud** provides the Policy Troubleshooter, which explains why a specific principal was allowed or denied, and Policy Analyzer, which answers who can do what across the resource hierarchy.

The habit to build is to treat these as tests rather than as debugging tools. A short suite that asserts the negative cases, meaning the things that must never be permitted, run on every infrastructure change, converts operating effectiveness from an annual discovery into a pipeline check.

## What Counts as Evidence

Assessors and auditors distinguish evidence by how much it can be trusted, and understanding the hierarchy tells you what to build.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Evidence type</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Strength</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Weakness</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assertion</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An engineer states that reviews happen quarterly</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weakest</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unverifiable; recollection is unreliable</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Screenshot</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An image of a settings page</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weak</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One moment, chosen by an interested party, easily stale</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Document</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A signed policy or a completed review form</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Moderate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Shows intent and process, not technical reality</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">System export</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A configuration query run by the assessor or exported from the API</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strong</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Point in time unless repeated</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Continuous record</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scheduled API export to an append-only store, timestamped</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strongest</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Requires engineering investment up front</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Test result</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An attempt to perform a forbidden action, and its refusal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strongest for operation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Must be designed carefully to be meaningful</td>
    </tr>
  </tbody>
</table>

The last row is the one most often missing, and the previous section is how you produce it cheaply.

The second-to-last row has a specific implementation worth naming. A continuous record needs somewhere the evidence cannot be edited by the people being assessed, which is the same requirement the backup and logging lessons established: a separate account, with object lock or immutable storage, holding timestamped exports. Evidence stored where an administrator can quietly amend it is a document, not a record.

Providers now supply much of this. **AWS Audit Manager** runs an assessment against a framework, collects evidence automatically from CloudTrail, Config, and Security Hub, and produces an assessment report. **Microsoft Purview Compliance Manager** does the equivalent across Microsoft services with improvement actions scored. **Google Cloud Audit Manager** generates evidence and reports for supported frameworks. Each converts a large part of evidence collection from a person's task into a scheduled job.

![Security assessment tests both control design and operation through evidence sampling, independent testing, remediation, and retesting](./images/06_concept_audit_assessment_lifecycle.png)

## Sampling, and Why the Population Matters More Than the Sample

One aspect of formal audit surprises engineers, and misunderstanding it causes avoidable findings.

An auditor rarely tests everything. They ask for a `population`, meaning the complete list of items a control applies to, then select a sample from it and test those. Twenty-five of last year's four hundred production changes. Ten of the sixty people who left the company. Fifteen of the two hundred new access grants.

The consequence is that **the completeness of the population is tested more rigorously than the sample itself.** If you cannot produce a defensible list of everyone who left the company last year, or every change deployed to production, the auditor cannot sample it, and the control is untestable regardless of how well it works. Populations come from systems of record: the directory for leavers, the pipeline for deployments, the ticketing system for approvals. Organisations that assemble populations by asking managers will fail this, and the failure is recorded as a control failure rather than as a record-keeping one.

A second consequence is arithmetic and unforgiving. If the sample of twenty-five contains one exception, the auditor generally cannot conclude the control operated effectively, because a single failure in a sample implies a rate across the population. One missed access removal out of ten sampled leavers is a finding about the control, not about that person.

## Who Assesses, and Why Independence Matters

Assessments come from three directions, and each catches different things.

**First party** is internal self-assessment. Cheap, frequent, and limited by the fact that people rarely find the assumptions they themselves made. Useful for continuous checking, insufficient for assurance.

**Second party** is a customer or partner assessing you, which is what the enterprise questionnaires and customer audits of the frameworks lesson are. It reflects what your customers actually worry about.

**Third party** is an independent assessor or auditor. It is what produces certifications and reports that others will accept, and its value comes entirely from independence, which is why the assessor must not have designed the controls they are testing.

Within an organisation, the equivalent principle is that the team operating a control should not be the sole judge of whether it works. This is not about distrust; it is that familiarity makes gaps invisible. It is also the separation of duties idea from Module 2, applied to assurance rather than to privilege.

## Methods, and What Each One Can and Cannot Find

Different techniques have genuinely different reach, and choosing the wrong one produces false confidence.

- **Configuration review** compares settings against a baseline such as a CIS Benchmark. Broad and cheap, and it finds only what you thought to check.
- **Vulnerability scanning** identifies known weaknesses in software versions and configurations. Automated and continuous, and it does not tell you whether a weakness is reachable or exploitable in your environment, which is the exposure question from the vulnerabilities lesson in Module 1.
- **Penetration testing** attempts to exploit weaknesses as an attacker would, and finds chained problems that scanning cannot, such as the build pipeline path in the opening scenario. It is a point-in-time exercise, bounded by scope and time.
- **Red teaming** goes further, testing not only whether an attack succeeds but whether the organisation notices and responds. Its finding is often about detection rather than about a vulnerability.
- **Purple teaming** runs attack and defence together deliberately, executing known techniques while the defenders watch, to map which are detected and which are invisible. It produces more improvement per rupee than a red team for organisations early in their detection maturity.
- **Log analysis** examines what actually happened, and is the only method that can show a control failing intermittently.
- **Interviews** reveal the gap between the documented process and the practised one, which is frequently where the real risk lives.
- **Tabletop exercises** test decision-making and authority under pressure, which no technical method reaches.

A common and expensive mistake is buying a penetration test annually and treating it as a security programme. It is a sample of one moment against a limited scope, and everything it did not test remains untested.

One practical note specific to cloud. You are testing infrastructure you do not own, so provider rules apply. All three publish a policy for customer penetration testing: testing your own resources within a defined list of services is generally permitted without prior approval, while denial of service simulation, testing another tenant's resources, and social engineering of provider staff are prohibited and require separate arrangements. Read the current policy before scoping an engagement, and give your tester the same document.

## Findings, and the Discipline of Closing Them

An assessment produces value only through remediation, and the tracking is where most programmes quietly fail.

A useful finding states the specific condition observed, the evidence, the risk in business terms, and a recommendation. Ratings should reflect risk rather than technical severity: an unpatched vulnerability on an isolated test system is not a critical finding, and a permissive role on a production data store is, regardless of what a scanner scored them. This is the severity-against-exposure judgement from Module 1, applied to audit output.

Three disciplines separate programmes that improve from those that generate paperwork.

**Assign every finding a named owner and a date**, since findings assigned to a team are assigned to nobody.

**Verify remediation by retesting**, not by accepting a statement that it was fixed, because the fix frequently addresses the instance rather than the class.

**Look for the pattern behind repeated findings.** Three separate over-permissive roles is not three findings, it is one finding about how roles are created, and fixing the module that generates roles removes the next thirty before they exist.

## Toward Continuous Assurance

The direction of travel in cloud security is away from periodic audit and toward continuous control monitoring, and cloud makes this possible in a way traditional infrastructure did not.

Because everything is API-addressable, the question "is this control currently effective" can be asked every hour rather than every year. The mechanism is the one introduced in the frameworks lesson and used again in governance: policy expressed as code, evaluated continuously, with results recorded immutably and drift raising an alert.

In practice this is an AWS Config conformance pack or Security Hub standard whose findings flow through EventBridge into a ticket, an Azure Policy initiative whose compliance state feeds Defender for Cloud, or a Security Command Center posture with findings routed to a workflow. In each case the evidence accumulates as a by-product of enforcement, which is the property that makes it trustworthy.

This does not eliminate periodic assessment, which still provides independence and the adversarial creativity that automation lacks. What it changes is what the assessor spends time on. When continuous evidence exists, an audit becomes a review of the monitoring system and an investigation of the interesting exceptions, rather than six weeks of screenshot collection, and the organisation gets an answer about its security posture on the days between audits, which is most days.

## Preparing for an External Audit

The first external audit is disproportionately painful, and most of the pain is avoidable with preparation that has nothing to do with security controls.

**Fix the scope statement before anything else.** Scope determines cost, duration, and what the resulting report actually says to a customer. An overly broad scope means testing systems that do not need to be in it; an artificially narrow one produces a report customers reject as meaningless. This is the single most consequential document in the engagement and it is often signed without engineering input.

**Assemble the evidence inventory early.** For each control, name the artefact, its source system, who can produce it, and how long it takes. Doing this a month before fieldwork converts the audit from a scramble into a retrieval exercise, and it exposes the controls where no evidence exists while there is still time to create some.

**Check your populations.** For every control an auditor will sample, confirm you can produce the complete list from a system of record rather than from memory. This is the failure described earlier, and it is discovered late unless it is checked deliberately.

**Run a readiness assessment.** Have someone internal, or a firm other than your auditor, test the controls first. Findings discovered in readiness are corrected; findings discovered in the audit are recorded in the report a customer will read.

**Prepare people, not just systems.** Auditors interview engineers, and a confident, accurate answer about how access reviews work is evidence. An engineer who has never heard of the process is also evidence, of a different kind. A short briefing on what will be asked and how to answer honestly, including saying "I do not know, let me find out", prevents a great deal of unnecessary damage. Volunteering information beyond the question asked is the other common self-inflicted wound.

**Agree the evidence period.** Operating effectiveness is tested across a window, and controls implemented halfway through it cannot be evidenced for the whole period. Knowing this early lets you set the window to start after your controls are in place, rather than discovering that a control you deployed in month four cannot be attested for months one to three.

## Your Turn

Pick one security control in a system you know that you believe is working, ideally one where failure would matter.

First test its design by writing down what it is meant to prevent and reading its configuration. Then test its operation properly, by attempting the thing it forbids using an account that should be refused. Use a policy simulator or troubleshooter if actually performing the action would be unsafe, and note that the command in this lesson gives you the answer without touching anything. It is common for this exercise to find a second path exactly like the build pipeline in the opening scenario.

Then examine your evidence position. For that control, what could you produce to show it operated continuously for the last six months? Rank what you have against the evidence hierarchy above, and note honestly whether your strongest artefact is a screenshot.

Next, take a control an auditor would sample, such as removing access when someone leaves, and try to produce the population: every person who left in the last twelve months, from a system of record. If you cannot, you have found a finding that has nothing to do with security and will be recorded as one anyway.

Finally, take your most recent set of security findings, from any source, and check two things: how many have a named individual owner with a date, and how many were closed after someone retested rather than after someone reported. The difference between those two numbers is the difference between an assessment programme and a filing system, and it is the note this module ends on before Module 5 turns to detecting the incidents that all of this is meant to prevent.
