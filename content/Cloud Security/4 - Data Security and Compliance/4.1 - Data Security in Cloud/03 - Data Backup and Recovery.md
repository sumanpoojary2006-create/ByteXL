## Introduction

Ransomware reaches a logistics company at twenty past two on a Saturday morning. By four, every production database and file store is encrypted.

The operations director is calm about it, because the company takes backups. Nightly, automated, to cloud storage, for six years without a missed run.

At half past five the team discovers that the backups are encrypted too. The attacker had been inside the environment for eleven days, and one of the first things they did with the administrator credentials they obtained was to find the backup storage and encrypt its contents, because that is a standard step in modern ransomware operations and has been for years. The backup account was reachable with the same directory credentials as everything else. Nothing separated it.

They find one usable copy: a quarterly archive kept on a disconnected drive by an engineer who did not trust the automated process. It is eleven weeks old. Restoring it takes four days, because nobody had ever restored the whole environment before and the runbook described a system that had been replaced in the intervening period.

The company survives, at enormous cost. What it did not have was not backups. It had backups. What it did not have was **recovery**, and the distinction between those two words is the whole of this lesson.

**Definition:** A `backup` is a copy of data kept so it can be restored later. `Recovery` is the demonstrated ability to return a working service from that copy, within a known time, using a procedure someone has actually performed. A backup that has never been restored is a claim rather than a control.

![A logistics company discovers that shared administrator access encrypted both production and nightly backups](./images/03_intro_backup_not_recovery.png)

## The Two Numbers That Drive Every Design

Before any technology is chosen, two questions have to be answered by the business rather than by engineering.

`Recovery point objective`, the RPO, asks how much data you can afford to lose, measured in time. An RPO of twenty-four hours means a nightly backup is sufficient and you accept losing up to a day of work. An RPO of five minutes means continuous replication or frequent log shipping.

`Recovery time objective`, the RTO, asks how long the service may be unavailable. An RTO of four hours and an RTO of four days lead to completely different architectures and completely different bills.

Two things go wrong with these numbers in practice, and both are worth anticipating.

The first is that everybody's first answer is zero. Asked how much data they can lose, business owners say none, and asked how long they can be down, they say no time at all. That combination is technically achievable and financially absurd for most systems. The productive version of the conversation attaches money to it: continuous replication with automatic failover costs this much per year, nightly backup with a one-day restore costs this much, and the difference is what you are paying to avoid that scenario. Owners choose sensibly once the trade is visible.

The second is that RPO and RTO differ per system and are almost always set globally. The order database and the internal wiki do not deserve the same recovery investment. Classification from the first lesson of this unit is what lets you assign them differently and defensibly.

## The Rule Worth Memorising

The traditional guidance was three copies, on two different media, with one off site. Ransomware made two additions necessary, and the modern form is worth learning as a checklist.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Element</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Means</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What the logistics company had</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">3 copies</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Production plus at least two backups</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">2 different media or platforms</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Not all eggs in one service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Partly</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1 off site</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Another region or another provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1 immutable or offline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A copy that cannot be altered or deleted, by anyone</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only by accident, on one engineer's drive</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">0 errors on restore test</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Verified by actually restoring, on a schedule</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No</td>
    </tr>
  </tbody>
</table>

The last two rows are the ones that failed, and they are the two that most organisations are missing today.

## Immutability, the Control That Beats Ransomware

An `immutable` backup cannot be modified or deleted before its retention period expires, by any credential, including the account's own administrator and including the person who created the policy.

Cloud object storage implements this as object lock or immutable blob storage, in two modes worth distinguishing.

`Governance mode` prevents deletion but allows a sufficiently privileged identity to override it. This protects against mistakes and does not protect against an attacker who has obtained that privilege, which is exactly the attacker you are worried about.

`Compliance mode` allows no override at all. Nobody can shorten the retention or delete the object, including the provider's support team and including you. This is the mode that survives a full administrative compromise, and its cost is real: you will pay to store data you have decided you no longer want, and a mistaken retention setting cannot be undone.

For backups of important systems, compliance mode is the correct choice, and the honest way to present it internally is that you are deliberately removing your own ability to make a catastrophic mistake.

Three companion controls complete the picture, all of them drawn from earlier modules.

**Put backups in a separate account, with separate identity.** The backup account should not be administrable by the production directory. If the same credential that runs production can reach the backups, they are one compromise away from gone. This is the single most important structural fix in this lesson, and it is the one the logistics company lacked.

**Write in one direction.** Production identities should be able to write backups and not to read, alter, or delete them. Restores are performed by a separate, privileged, deliberately awkward path with approval, which is exactly the just-in-time model from Module 2.

**Alert on backup deletion and policy change**, loudly and to humans. Mass deletion of backups is one of the highest-quality intrusion signals available, because there is almost no legitimate reason for it to happen quickly.

![Recovery objectives, resilient backup copies, and restore drills turn backup claims into demonstrated recovery](./images/03_concept_rpo_rto_32110.png)

## Testing, and What Testing Really Means

A backup that has never been restored has an unknown status, and the failure modes are numerous enough that assuming success is unreasonable. The backup may be of the wrong database. It may exclude a directory nobody thought about. It may be corrupt. It may be encrypted with a key nobody can now use. The restore procedure may reference systems that no longer exist, which is what cost the logistics company four days.

Testing has levels, and they are worth doing in order.

- **Restore a file.** Weekly, automated, cheap. Confirms the pipeline works at all.
- **Restore a database to a scratch environment and run integrity checks.** Monthly. Confirms the data is usable, not merely present.
- **Restore a whole service and have someone use it.** Quarterly. Confirms that the application, its configuration, its secrets, and its dependencies all come back together.
- **Restore into a clean environment, assuming the original is compromised and unavailable.** Annually. This is the exercise that finds out whether your runbook, your credentials, and your knowledge live somewhere that survives the incident.

That last one deserves emphasis. If the recovery procedure is documented in a wiki that is itself encrypted, and the credentials needed are in a password manager that authenticates through the directory the attacker controls, you have a plan you cannot reach. Recovery documentation and emergency credentials belong outside the environment they are meant to recover, which is the same reasoning that produced the break-glass account in Module 2.

## Backup Is Not the Same as Replication

A distinction that costs organisations dearly when it is confused.

`Replication` keeps a second copy continuously synchronised with the first. It is excellent for hardware failure, zone failure, and region failure, because the copy is current.

That currency is precisely its weakness for the threats in this lesson. Replication faithfully copies corruption, accidental deletion, and encryption by ransomware, usually within seconds. A replica is not a backup, because it does not preserve a previous state.

A backup keeps point-in-time copies, so you can go back to before the damage. You need both, and for different reasons: replication for availability, backups with history for integrity.

The related trap is retention that is too short. If your backups are kept for seven days and an attacker was in your environment for eleven days before acting, every backup you hold may contain their persistence mechanisms. Retention should exceed your realistic detection time, which for most organisations is considerably longer than a week.

## Recovering in the Right Order

When everything is down, the order of restoration is a decision that should already be written down, because dependencies make some sequences impossible.

Identity and directory services come first, since nothing else can authenticate without them. Then networking and DNS. Then the systems that other systems depend on: databases before the applications that query them, message queues before their consumers. Then the highest-value business services, in an order the business has agreed in advance. Internal tools last, however loudly they are missed.

Two additions specific to a security incident matter. Restore into a clean environment rather than onto the compromised one, so you are not rebuilding on top of an attacker's foothold. And restore from a point known to be before the intrusion began, which requires knowing when it began, which is why the logging and detection material in Module 5 is a prerequisite for a competent recovery rather than a separate subject.

## Your Turn

Take any system you rely on, including a personal one such as your own laptop or a project repository.

Write down its RPO and RTO as actual numbers, then check them against reality: when did you last verify that a restore works, and how long would it genuinely take, including finding the credentials and remembering the procedure?

Now walk the five-part checklist against that system, one row at a time, and mark each as yes, no, or partly. Most people can answer the first three rows and fail the last two, exactly as the logistics company did.

Finally, do the exercise that makes this lesson stick. Assume an attacker gains full administrative control of your environment at midnight tonight and spends an hour deliberately destroying every copy of your data that they can reach. List what survives, and say why it survives: because it is in an account they do not control, because it is under a retention lock nobody can override, or because it is physically disconnected.

If your list is empty, you do not yet have backups in the sense this lesson means. Write down the single cheapest change that would put one item on that list, and note how modest it is compared with the four days the logistics company spent finding out.
