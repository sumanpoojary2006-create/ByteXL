## Introduction

Divya's team loses its primary database region on a Tuesday morning, and discovers that the backups have never been restored.

The backup job has run nightly for two years and reported success every time. What nobody verified is whether the resulting files can be turned back into a working database. Under pressure the team finds that the backup excludes a schema added eighteen months ago, that the encryption key lives in the region that is down, and that the one person who set up the process left in March.

The backups existed. The capability to recover did not, and those are different things that look identical on a dashboard.

**Definition:** `Disaster recovery` is the planned restoration of systems and data after a disruption severe enough that normal redundancy does not handle it, defined by how much data may be lost and how long restoration may take.

![A backup that exists but has never been restored](images/04_intro_divya_untested_backup.png)

## Two Numbers Decide Everything Else

**Recovery point objective** is how much data you can afford to lose, measured in time. An RPO of one hour means losing up to an hour of recent writes is tolerable.

**Recovery time objective** is how long restoration may take before the impact becomes unacceptable.

Every other decision follows from these two, which is why they must come from whoever owns the business consequence rather than from engineering. An RPO of zero with an RTO of five minutes is achievable and expensive. An RPO of twenty-four hours is nearly free. Teams that skip this conversation invariably build to an implied objective nobody agreed to, and discover the mismatch during an incident.

The numbers should also be per system rather than organisation-wide. The payment ledger and the internal reporting dashboard do not deserve the same investment, and treating them identically means overpaying for one or under-protecting the other.

## Matching Strategy to Impact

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
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Backup and restore</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data backed up; environment rebuilt on demand</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hours to days</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Lowest</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Pilot light</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Core data replicated; minimal services always running</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tens of minutes to hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Low to moderate</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Warm standby</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A scaled-down but complete environment running</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minutes to tens of minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">High</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Active-active</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Full capacity in more than one region, serving traffic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Near zero</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Highest</td>
    </tr>
  </tbody>
</table>

Three points make this table usable rather than decorative.

**The cost of each step up is not incremental.** Moving to warm standby means running and maintaining a second environment continuously, including its patching, monitoring, and configuration drift. Active-active additionally requires the application to tolerate multi-region data consistency, which is an application design problem rather than an infrastructure purchase.

**Different workflows deserve different strategies.** Placing an order may warrant warm standby while internal reporting warrants backup and restore.

**A strategy is only worth its stated RTO if it has been exercised.** An untested warm standby typically delivers something closer to the pilot-light figure, because the gaps, a certificate, a DNS record, a firewall rule, a credential, only surface under test.

![RPO and RTO determining the recovery strategy and its cost](images/04_concept_rpo_rto_strategies.png)

## Correlated Failure Is What Breaks Plans

Redundancy fails to deliver resilience when the copies share a dependency with the thing they are meant to survive.

Production and backup fail together if they share an account, an encryption key, an identity provider, a region, or a set of credentials. A second copy inside the same failure domain is not resilience; it is a second copy.

The instances that recur are worth listing, because Divya's team hit two of them:

- Backups in the same account as production, so an account compromise reaches both.
- Encryption keys held only in the region that failed, making replicated data unreadable.
- A recovery environment depending on the identity provider that is down.
- Infrastructure-as-code in a repository whose access depends on the compromised identity system.
- Runbooks in a wiki hosted in the affected region.

The way to find these is to walk the recovery procedure step by step and ask, at each step, what it depends on to work. Most plans fail this reading somewhere in the first five steps.

## Ransomware Changed the Requirements

Traditional disaster recovery assumed accidental disasters: hardware failure, flood, regional outage. A deliberate attacker changes two things.

The attacker **targets the backups**, because destroying them removes the alternative to paying. This makes immutability essential rather than optional: retention locks that cannot be lifted within the retention window even by an administrator, and a copy held under separate credentials.

The attacker is also often **present before the damage appears**. That makes the recovery point a security question rather than an operational one, because restoring from a backup taken after the compromise began reinstates the attacker along with the data. Establishing the earliest point of compromise is therefore part of choosing which backup to use.

## A Restore You Have Not Performed Is a Hypothesis

The single most useful practice in this lesson is also the least practised: restore from backup on a schedule, time it, and record the result.

That exercise answers questions no amount of configuration review can. Does the backup contain everything? Can the key be retrieved? How long does it actually take at current data volume? Does the restored system pass its own health checks? Can somebody who did not build it follow the runbook?

Treat a failed drill as a success, because it found the gap in a rehearsal rather than in an emergency. And measure RTO from the start of the incident rather than from the moment someone starts typing, since real recovery time includes detection, the decision to declare a disaster, and the twenty minutes spent deciding who is allowed to make that call.

## High Availability and Disaster Recovery Are Different Problems

The two get conflated, and conflating them produces systems protected against the failure that was easy to imagine.

**High availability** handles expected, small-scale failures automatically and continuously: an instance dies, a replica is promoted, a zone becomes unreachable. The system stays up and usually nobody is paged. Its mechanisms are the ones from the fault tolerance lesson.

**Disaster recovery** handles the rare, large-scale event that exceeds those mechanisms: a whole region, a corrupted dataset replicated everywhere, a ransomware encryption, a deletion that propagated. It is invoked deliberately, involves a decision, and accepts downtime and data loss within agreed limits.

The distinction matters because **replication provides high availability and does not provide disaster recovery.** Replication faithfully copies a mistaken `DELETE` to every replica within seconds. Point-in-time backups, immutable and separately credentialed, are what cover that, and they are a different mechanism entirely. A team that has three replicas and no tested backup is protected against hardware failure and not against its own worst mistake.

## Somebody Has to Declare It

The commonest cause of slow recovery is not technical. It is the hour spent deciding whether the situation warrants invoking the plan.

The hesitation is rational, since failing over is disruptive and sometimes hard to reverse, and nobody wants to invoke it for an outage that would have resolved in twenty minutes.

The remedy is to remove the judgement from the moment. Define **declaration criteria** in advance as observable conditions with thresholds: the primary region unreachable for more than fifteen minutes with no provider estimate, or data integrity in question. Name who may declare, with alternates, and give them authority to act without assembling a committee. Then define **failback criteria** too, which are almost always omitted and are how organisations end up running indefinitely in an environment never intended to be permanent.

## Your Turn

Find out when your most important system's backup was last restored and verified. If the answer is never, or nobody knows, that is the finding, and it is the same one Divya's team made at the worst possible moment.

Then write the two numbers twice: as they are today, measured rather than assumed, and as the business would ask for them. The gap between the two pairs is your disaster recovery project, expressed in a form a budget holder can act on.

Now walk your recovery procedure and, at each step, name what it depends on. Mark every dependency that lives in the same failure domain as the thing you are recovering from. Those are your correlated failures, and they are usually identity, keys, and DNS rather than the database everyone plans around.

Finally, check the security case: is the backup protected against someone who has the same access your production administrators have? If not, you are protected against accident and not against attack, and the next lesson is about being able to tell which one is happening.
