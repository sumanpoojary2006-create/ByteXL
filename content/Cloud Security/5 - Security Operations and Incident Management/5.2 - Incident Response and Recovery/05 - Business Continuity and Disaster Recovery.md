## Introduction

A cyberattack disrupts a critical cloud region, and the technical team does its job well: the database is restored in a second region within ninety minutes.

The business is still down. Customer support cannot sign in, because the identity provider was reachable only through the affected region. The payment provider is unreachable, so orders cannot complete. Nobody can determine which orders were accepted during the outage, because the queue that recorded them was in the failed region too. And the staff who would coordinate the response cannot use their normal collaboration tools, so they are organising over personal phones.

The database was never the point. Restoring technology and restoring the business are different achievements, and a plan that measures only the first will produce exactly this outcome.

**Definition:** `Business continuity` keeps essential business functions operating during a disruption, while `disaster recovery` restores technology and data to agreed service levels. The first is about the work continuing; the second is about the systems coming back.

![A restored database cannot restore the business while identity, payments, queues, support, and collaboration remain unavailable](./images/05_intro_database_not_business.png)

## Start From the Workflow, Not the System

Continuity planning begins with a business activity that must continue, such as accepting an order or dispensing a prescription, and works backwards through everything it depends on: people, suppliers, applications, identity, network, DNS, and data.

This ordering is what catches the dependencies that system-first planning misses. Nobody lists the identity provider as part of the ordering workflow until they trace the workflow and discover that a support agent cannot authenticate.

Two targets, agreed with the business rather than chosen by engineering, drive every subsequent decision. **Recovery time objective** is how quickly the service must be restored. **Recovery point objective** is the maximum acceptable amount of recent data that may be lost. An RTO of two hours with an RPO of fifteen minutes means restoring service within two hours using data no more than fifteen minutes old.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Discipline</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Focus</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Key output</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Business impact analysis</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What breaks, how fast it hurts, and what it costs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Priorities, maximum tolerable disruption, RTO and RPO</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Continuity planning</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Keeping the work happening during disruption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Alternate procedures, including manual ones</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Disaster recovery</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Restoring technology and data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tested recovery runbook</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Crisis communication</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Coordinating staff, customers, regulators</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pre-approved messages and channels</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exercise</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Validating that the assumptions hold</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Gaps, actions, and measured recovery times</td>
    </tr>
  </tbody>
</table>

## Correlated Failure Is the Assumption That Breaks Plans

A **correlated failure** affects several supposedly independent components at once. It is the reason redundancy so often fails to deliver resilience.

Production and backup fail together if they share an account, an encryption key, an identity provider, a region, or a set of credentials. A second copy in the same failure domain is not resilience; it is a second copy.

The cloud-specific instances are worth listing because they recur:

- Backups stored in the same account as production, so an account compromise reaches both.
- A recovery environment that depends on the same identity provider that has just failed or been compromised.
- Encryption keys held in the failed region, making the replicated data unreadable.
- DNS or a certificate authority that only the primary region can reach.
- Infrastructure-as-code stored in a repository whose access depends on the compromised identity system.
- Recovery runbooks in a wiki that is itself unavailable.

The countermeasure is separation of the dependencies that could fail together, and the way to find them is to trace the recovery procedure asking, at each step, what it depends on to work.

![Workflow-first continuity maps every people, identity, network, application, data, supplier, payment, and communication dependency](./images/05_concept_workflow_first_continuity.png)

## Ransomware Changed the Requirements

Traditional disaster recovery assumed the disaster was accidental: hardware failure, flood, regional outage. A deliberate attacker changes two things.

The attacker targets the backups, because encrypting or deleting them removes the alternative to paying. This makes **immutability** essential rather than optional: retention locks that cannot be lifted within the retention window even by an administrator, and a copy in a separate account with separate credentials.

The attacker is also often present before the damage appears. This makes the recovery point a security question rather than only an operational one, because restoring from a backup taken after the compromise reinstates the attacker. Determining the earliest point of compromise, from the analysis lesson, decides which backup is safe.

## Exercise the Workflow, Not the Restore

The exercise most organisations run is a database restore, timed and recorded, and it validates the smallest part of the problem.

A meaningful exercise ends when a real user completes a real business workflow in the recovered environment: a support agent signs in and answers a query, an order is placed and paid for, a record is retrieved and updated. Anything short of that leaves the gaps in the opening scenario undiscovered.

Two further disciplines make exercises honest. **Include the people**, since a plan that assumes three named engineers are available fails when one is on leave. And **compare achieved times against the targets**, then either fund the gap or revise the target, because a documented RTO of two hours and a demonstrated recovery of nine is not a plan, it is a statement of intent that somebody will rely on.

## Choosing a Strategy Against Cost

Recovery strategies form a spectrum, and choosing sensibly means matching the strategy to the recovery targets rather than to the aspiration.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Strategy</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How it works</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical RTO</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Relative cost</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Backup and restore</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data backed up; environment rebuilt on demand</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hours to days</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Lowest</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pilot light</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Core data replicated, minimal services always running</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tens of minutes to hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Low to moderate</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Warm standby</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A scaled-down but complete environment running</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minutes to tens of minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">High</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Active-active</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Full capacity in more than one region, serving traffic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Near zero</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Highest</td>
    </tr>
  </tbody>
</table>

Three points make this table usable rather than decorative.

**The cost of each step up is not incremental.** Moving from backup and restore to warm standby means running and maintaining a second environment continuously, including its patching, its monitoring, and its configuration drift. Active-active additionally requires the application to tolerate multi-region data consistency, which is an application design problem rather than an infrastructure purchase.

**Different workflows deserve different strategies.** Placing an order may warrant warm standby while the internal reporting dashboard warrants backup and restore. Applying one strategy uniformly is how organisations end up paying for resilience they do not need in one place while lacking it in another.

**A strategy is only worth its stated RTO if it has been exercised.** An untested warm standby usually delivers something closer to the pilot light figure, because the gaps, a certificate, a DNS record, a firewall rule, a credential, are only discovered under test.

## The Plan Must Survive Its Own Scenario

A last check that catches more gaps than any other: read the recovery plan and ask, at each step, whether that step is possible in the scenario the plan is for.

If the plan says to retrieve credentials from the password manager, is the password manager available? If it says to deploy from the pipeline, does the pipeline depend on the failed region? If it says to notify staff through the usual channel, does that channel work? If it says the security team will authorise the failover, can they authenticate to do so?

Each of those questions has ended a plan that read well. The answer is not to avoid dependencies, which is impossible, but to know them and to hold the small number that matter, credentials, communications, and runbooks, outside the failure domain they are meant to recover from.

## Somebody Has to Declare It

The most common cause of a slow recovery is not a technical failure. It is the hour or two spent deciding whether the situation warrants invoking the plan at all.

The hesitation is understandable. Failing over is disruptive, and it is sometimes irreversible in practice, because writes accumulate in the second region and coming back becomes its own project. Nobody wants to invoke it for an outage that would have resolved in twenty minutes.

The remedy is to remove the judgement from the moment. Define **declaration criteria** in advance, as observable conditions with thresholds: the primary region has been unreachable for more than fifteen minutes with no provider estimate, or data integrity is in question, or the identity provider is compromised. Name the person who may declare, with alternates, and give them the authority to act without assembling a committee.

Then define the reverse. **Failback criteria** matter as much and are almost always omitted, which is how organisations end up running indefinitely in a recovery environment that was never intended to be permanent and is not maintained to the same standard.

One further point specific to cloud. A regional outage affects many customers at once, so provider support queues are long and capacity in neighbouring regions can be constrained precisely when everyone fails over into them. A recovery plan that assumes capacity will be available on demand is making an assumption worth testing, and reserved capacity in the recovery region is the standard answer where the workflow genuinely cannot wait.

## Your Turn

Choose one critical workflow you understand well, such as placing an order or accessing a patient record, and set a plausible RTO and RPO for it in numbers.

Then map its dependencies completely, walking through the workflow as a user rather than listing systems: who does it, what they sign in with, which applications and APIs are involved, which data stores, which external suppliers, and how the people involved would communicate if the usual tools were down.

For each dependency, ask the correlated-failure question: would this survive the loss of the primary region, and would it survive the compromise of the primary identity system? The dependencies that fail both tests are your real single points of failure, and they are usually identity, DNS, and keys rather than the database everyone plans around.

Finally, design an exercise that ends only when a real person completes the workflow successfully, and write down what you expect to discover. The discrepancy between that prediction and the actual result is the most useful output of the whole exercise, and it is why the next module turns from responding to incidents toward designing systems that produce fewer of them.
