## Introduction

An organisation runs dozens of cloud accounts. Over eighteen months, small changes accumulate: one storage bucket becomes publicly readable, one administrative role is granted a broad trust relationship, and one test server is left reachable from the internet.

No individual change looked dramatic, and each was made by someone with a reason. Together they form a path: the internet-facing test server can assume the broadly trusted role, and that role can read the bucket.

Nobody made that path deliberately. It emerged, and the only way to see it is to look at the relationships between resources rather than at the resources one at a time.

**Definition:** `Cloud security posture management`, usually shortened to CSPM, continuously discovers cloud resources, evaluates their configuration and exposure against policy, prioritises the findings by real risk, and tracks remediation.

![A public bucket, broad trust role, and exposed test server become one serious attack path when their relationships are connected](./images/04_intro_three_changes_attack_path.png)

## A Finding Means Nothing Without Context

Consider two identical warnings that a resource permits open network access.

The first belongs to a public web server that is intended to be reachable and sits behind a content delivery network with rate limiting. The second belongs to a database holding customer records.

Configuration alone makes these look identical, and a tool that reports them identically has transferred the entire analytical burden to whoever reads the list. Purpose, data sensitivity, and reachable paths are what separate them, and supplying that context is the difference between a posture tool that reduces risk and one that generates a backlog.

Four kinds of context change a finding's priority: whether the resource is genuinely reachable from the internet, whether it holds classified data, which identities can reach it, and whether the workload is active or dormant.

Three of those four come from work done in earlier chapters. Reachability comes from the network design of Module 3 and tools such as IAM Access Analyzer or Reachability Analyzer. Classification comes from the tagging discipline of Unit 4.1. Ownership comes from the governance work of Unit 4.2. **A posture tool deployed into an estate without tags and owners will produce findings that nobody can prioritise or route**, which is the single most common reason these programmes stall.

## The Acronyms, Briefly

The market uses four terms that describe overlapping views of the same estate, and knowing which is which prevents expecting the wrong thing from a product.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Term</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Looks at</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Answers</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CSPM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Configuration of cloud resources</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is this set up safely?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CWPP</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Inside running workloads</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is executing, and is it vulnerable?</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CIEM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identities and their effective permissions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who can actually reach what?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CNAPP</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">All three, plus the pipeline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where is the real path to something valuable?</td>
    </tr>
  </tbody>
</table>

The useful framing is that posture covers configuration, workload protection covers execution, and entitlement analysis covers reachability through identity. An estate monitored only for configuration has two of the three blind, and the attack path in this lesson's opening scenario needed the identity view to be visible at all.

Native implementations exist on every platform: AWS combines Security Hub, Config, IAM Access Analyzer, Inspector, and GuardDuty; Azure combines these into Defender for Cloud with its Secure Score, attack path analysis, and Cloud Security Explorer; Google Cloud provides Security Command Center with posture management and attack path simulation. Third-party platforms such as Wiz, Orca, and Prisma Cloud sell the combined view across providers, which is their main argument in a multi-cloud estate where the native tools do not speak to each other.

## The Attack Path Is the Real Finding

The most valuable capability in modern posture tooling is not the rule engine. It is the relationship graph that connects resources, identities, network paths, and data.

An individually low-severity finding is often a link in a chain, and the chain is what an attacker uses. In the opening scenario, three findings rated medium, low, and medium combine into a complete route from the internet to customer data. Reported separately they sit in a backlog. Reported as a path, they become a single high-priority item with an obvious first fix: break the chain at its weakest link, which is usually the trust relationship rather than the bucket.

This reframes prioritisation usefully. Instead of ranking hundreds of independent findings, ask which findings lie on a path to something that matters, and fix those first. Most estates have a small number of such paths and a very large number of findings that lead nowhere.

The querying interfaces make this concrete. Azure's Cloud Security Explorer and Security Command Center's asset queries both let you ask graph questions directly rather than reading a list.

```
// The shape of the question worth asking, in plain terms
Internet-exposed compute
  that can assume a role
    that can read storage
      tagged classification = restricted
```

Running that against a real estate for the first time is usually a short list and an uncomfortable meeting, which is exactly what it is for.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Capability</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question it answers</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Output</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Discovery</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What resources exist, across every account and region?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Inventory with owners</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assessment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which settings violate policy?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Findings</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Relationship graph</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can several weaknesses combine?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attack paths</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prioritisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What should be fixed first?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Risk-ranked queue</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remediation tracking</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Was it actually corrected?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Verified change and recurrence rate</td>
    </tr>
  </tbody>
</table>

![Cloud security posture management continuously discovers, evaluates, maps paths, enriches context, prioritizes, remediates, verifies, and tracks drift](./images/04_concept_cspm_loop.png)

## How the Tool Sees Your Estate

One practical decision shapes both coverage and friction: whether the tool reads the cloud's own APIs, installs agents, or scans disk snapshots.

**API-based assessment** reads configuration through the provider's control plane. It requires only a read-only role, covers everything the API exposes, and sees nothing inside a running machine.

**Agent-based inspection** installs software on the workload. It sees running processes and can act at runtime, and it must be deployed, maintained, and patched on every host, which is a real operational cost and a reason coverage is often partial.

**Agentless workload scanning** takes a snapshot of a disk volume and analyses it out of band. It gives most of the visibility of an agent with none of the deployment burden, and it is why the newer platforms achieve broad coverage quickly. Its limits are that it is periodic rather than continuous and it cannot see live process behaviour.

Most mature estates run API-based assessment everywhere, agentless scanning broadly, and agents only where runtime detection genuinely matters. Knowing which mode is in use also tells you what a green dashboard actually means, which is the coverage question from the monitoring lesson.

## Tune the Policies, or Drown

Every posture tool ships with hundreds of default rules reflecting a generic notion of best practice, and enabling all of them against a real estate produces thousands of findings on the first day.

That first report is where most posture programmes fail. Faced with an unrankable backlog, teams either bulk-suppress or stop looking, and both produce a dashboard that is cleaner than the architecture.

Tuning means deciding which rules reflect your approved architecture. If your organisation has deliberately chosen provider-managed encryption keys for non-regulated data, the rule demanding customer-managed keys everywhere should be scoped to classified resources rather than suppressed globally or left to generate noise. Every rule should have an owner who can explain why it applies here.

The discipline that keeps this honest is that **suppression requires a documented risk acceptance with an expiry**, exactly as exceptions do in the governance lesson. Bulk suppression without that is how a posture tool becomes decorative. Most tools support this natively: Security Hub allows a finding to be set to suppressed with a note, and the note should carry the accepting person and the review date, not the word "known".

## Prevent Recurrence, or Fix the Same Thing Forever

Correcting a misconfiguration removes one instance. It does nothing about the process that produced it, which is why the same finding reappears in a different account the following month.

**Policy as code** expresses the rule in a form an automated system evaluates, such as a requirement that databases must not accept traffic directly from the internet. Applied at deployment, it prevents the misconfiguration from ever existing, which is a preventive control rather than a detective one.

There are two places to apply it, and using both is the pattern that works.

At the **pipeline**, infrastructure templates are scanned before anything is created. Tools such as Checkov, tfsec, and Terrascan evaluate Terraform, CloudFormation, and Kubernetes manifests against policy, so the finding arrives as a failed pull request check with the offending line highlighted, which is the cheapest possible moment to fix it.

At the **platform**, the guardrails from the governance lesson refuse the action even if it reaches the API, which covers everything created outside the pipeline.

The productive pattern is to let the posture tool tell you what to prevent. Findings that recur are the ones worth encoding as deployment policy and building into the secure modules of the paved road. A team that does this converts its posture backlog into a shrinking set of classes rather than an endless stream of instances.

The metric that shows whether this is working is the **recurrence rate**: the proportion of findings that are of a type previously fixed. A high or steady rate means you are remediating instances and not addressing causes.

## Programmes That Grow Backlogs Instead of Reducing Risk

Four patterns account for most disappointing posture programmes.

Default policies are left untuned, so the finding count reflects the tool's opinions rather than your risk. Findings are counted as a metric, which rewards discovering more rather than fixing what matters. Findings have no owner, so they age in a shared queue. And closure is recorded when a ticket changes state rather than when the deployed configuration is re-checked.

All four produce the same outcome: a dashboard that improves while the architecture does not.

There is a fifth worth adding for multi-cloud estates. Findings from three providers arrive in three vocabularies, with three severity scales, and normalising them by hand produces a queue nobody trusts. Either adopt a platform that normalises, or pick one internal severity definition and map to it deliberately, but do not present engineers with three incompatible scales and expect consistent prioritisation.

## Compliance Mapping Is a By-Product, Not the Purpose

Posture tools advertise compliance dashboards showing conformance against frameworks, and these are genuinely useful for the evidence problem from the compliance lesson: they are precisely the continuous record that turns an audit into a query.

They also create a temptation worth naming. Optimising the compliance score is not the same as reducing risk, and the two diverge whenever a framework requirement is generic while your specific risk is not. A control that raises the score by satisfying a documentation requirement does less for security than one that breaks an attack path and moves no score at all.

Use the mapping for what it is good at: producing evidence continuously so that audits become queries rather than scrambles. Prioritise by attack path and business impact, then report compliance as a consequence.

## Getting Value in the First Month

A posture tool deployed against a mature estate will produce an intimidating first report, and the way that first month is handled determines whether the programme is trusted afterwards.

A sequence that works: **restrict the initial scope** to production accounts holding classified data, which cuts the finding count sharply and concentrates on what matters. **Enable a small set of high-confidence rules** covering public exposure of data stores, unencrypted classified data, publicly reachable administrative interfaces, and identities with unconstrained administrative permissions. Fix those, which is usually a tractable list.

Then **route by ownership rather than by severity**, so that each team receives their own small set rather than everyone seeing one large list that belongs to nobody. And only then widen the rule set, one category at a time, tuning as you go.

The instinct to enable everything immediately comes from a reasonable desire not to miss anything. What it produces is a backlog large enough that nobody engages with it, which misses everything more reliably.

## Your Turn

Take the finding "storage bucket allows public access" and enrich it into something a responder can prioritise.

Add the owner, the business purpose, the data classification, whether it is genuinely reachable from the internet, when it was last accessed and by whom, and which identities have permissions on it. Notice how many of those you could not answer without inventory and tagging in place, which is why those chapters came first.

Then look for the path. Ask what could reach this bucket, and what could reach that. If you can build a chain of two or three links from an internet-facing resource to classified data, you have found something more important than any single finding on the list. Write the chain out and mark which link is cheapest to break, which is usually a trust policy rather than a storage setting.

Next, take one finding you would suppress and write the suppression properly: the rule, the reason it does not apply to your architecture, the person accepting the risk, and the date it will be reviewed. Compare that with what your organisation currently writes in the notes field.

Finally, write one deployment-time policy that would have prevented the misconfiguration from being created, and say whether it belongs in the pipeline scan, the platform guardrail, or both. Estimate how many existing findings that single policy would stop from recurring. That number is the argument for spending effort on prevention rather than on clearing the same backlog again next quarter.
