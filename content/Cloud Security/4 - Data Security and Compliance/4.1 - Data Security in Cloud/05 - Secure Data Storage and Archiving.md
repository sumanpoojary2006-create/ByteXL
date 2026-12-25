## Introduction

A company shuts down a product. The team is redeployed, the servers are terminated, the domain is allowed to lapse, and the project is marked closed in every internal system.

Three years and two months later, a security researcher contacts them about a storage bucket containing eight hundred thousand identity documents: photographs of driving licences and passports, uploaded by users of that product during its verification flow.

Nobody had made the bucket public deliberately. It had been readable by a partner integration in 2021, through a permission granted for a legitimate reason, and when the product was decommissioned the application was deleted, the database was deleted, the accounts were closed, and the bucket was not, because it was not attached to anything anybody remembered.

It had no owner, because the owner had left. It had no cost signal, because eight hundred thousand images in an infrequent-access tier cost a few thousand rupees a month, which is invisible in a bill of any size. It had no monitoring, because monitoring had been configured per application and this bucket no longer belonged to one.

Data outlives the systems that created it, and it outlives the people who understood why it existed. That is the underlying problem in **secure data storage and archiving**, and almost every control in this lesson is a way of ensuring that a decision made today still holds when nobody is watching.

**Definition:** `Secure storage` applies access control, encryption, versioning, and integrity protection to data at rest. `Archiving` moves data that is no longer in active use into cheaper, more durable storage under explicit retention rules, and `lifecycle management` automates the movement and, eventually, the deletion.

![Eight hundred thousand identity documents remain accessible years after their cloud product closes](./images/05_intro_data_outlives_system.png)

## Object Storage and the Ways It Leaks

Object storage is where most cloud data lives, and its exposure history is well known enough that the defaults have changed. New buckets at every major provider now block public access, which has helped considerably. The remaining exposures come from four places, and only the first is the famous one.

**Direct public access**, still possible when someone deliberately turns the block off, usually to serve a website or share a file quickly.

**Over-broad resource policies.** A policy naming a whole account, or a wildcard principal, rather than a specific role. This is what happened to the decommissioned bucket: a partner integration granted in a hurry and never revisited.

**Presigned URLs.** A time-limited link that grants access to a specific object without any credential. They are an excellent mechanism, and they fail in two ways: an expiry set to years rather than minutes, and a link that gets forwarded, posted in a ticket, or indexed. Anyone holding the link is authorised, exactly like the bearer tokens in Module 2.

**Sharing at the wrong layer.** Making a snapshot, an image, or a backup available to another account without noticing that it contains everything, which the previous lesson covered.

The controls that address these are unglamorous and they work. Enable the account-wide public access block at the organisation level, using the guardrail mechanism, so that an individual team cannot switch it off. Grant access to named roles rather than accounts. Prefer private endpoints so the bucket can refuse any request that did not arrive through your network. Keep presigned URL lifetimes in minutes. And run the provider's access analyser, which reports every resource reachable from outside the account, on a schedule rather than once.

## Versioning, and the Deletion You Did Not Intend

`Versioning` keeps previous copies of an object when it is overwritten or deleted. It is one of the highest-value settings in cloud storage and one of the least enabled, because it costs storage.

What it buys is protection against the most ordinary of disasters. An engineer overwrites a file with a broken version. A synchronisation script deletes what it should have copied. Ransomware encrypts objects in place, replacing each one with an encrypted version, and with versioning enabled the original is still there underneath.

Two companion settings complete it. Deletion of a version should require additional authorisation, so that a compromised credential cannot quietly remove the history. And a lifecycle rule should expire old versions after a defined period, or your storage grows without limit and someone eventually turns versioning off to reduce the bill.

## Tiers, and the Availability Trade

Storage classes trade cost against retrieval speed, and the trade is a security decision as well as a financial one, because availability is a security property.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Tier</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Suits</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Retrieval</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Security consequence</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Standard</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data in active use</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Most exposed, because most reachable</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Infrequent access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Occasional reads, kept for reference</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate, charged per read</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cheap enough to be forgotten, as in the introduction</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Archive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Compliance retention, rarely read</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minutes to hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Retrieval time counts towards your RTO</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deep archive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Long legal retention</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Up to twelve hours or more</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unusable for recovery; excellent for records</td>
    </tr>
  </tbody>
</table>

The fourth column contains a mistake worth avoiding explicitly. Teams sometimes place their backups in deep archive because it is inexpensive, and then discover during a ransomware recovery that restoring will begin in nine hours. Backups intended for recovery belong in a tier whose retrieval time fits the RTO from the previous lesson; deep archive is for records you must keep and expect never to need.

The second row explains the decommissioned bucket. Cheap storage removes the cost signal that would otherwise prompt someone to ask what this is, which is a rare case of a control being weakened by an efficiency improvement.

## Retention, Legal Hold, and Deliberate Deletion

Two opposite obligations sit in tension here, and mature organisations manage both explicitly.

**You must keep some data.** Financial records, tax documents, medical records, and audit trails carry statutory minimum retention periods, often seven years or longer. `Retention locks`, the immutability mechanism from the backup lesson, enforce this so that no credential can delete a record early. A `legal hold` is a stronger and more specific version: when litigation or an investigation is anticipated, affected data must be preserved regardless of any normal deletion policy, and the hold is applied and released deliberately rather than by a timer.

**You must delete other data.** Privacy law expects personal data to be kept only as long as it is needed for the purpose it was collected for. Keeping identity documents for three years after a product is shut down is not merely careless, it is a breach of that principle whether or not anybody ever reads them.

These obligations meet in one place, and it is worth knowing the resolution. When an erasure request arrives for a customer whose records are under a statutory retention requirement or a legal hold, retention usually wins for the data covered by the obligation, and the correct response is to erase everything not covered and to record why the remainder was kept, with the specific legal basis. An organisation that has never worked this out answers such requests inconsistently, which is itself a finding.

The practical control on the deletion side is a `lifecycle policy`: a rule attached to the bucket that transitions objects between tiers on a schedule and deletes them at the end of it. It executes forever, without anybody remembering, which is exactly the property the decommissioned bucket needed. A lifecycle rule set in 2021 would have deleted those identity documents automatically in 2022.

Where deletion must be provable and complete across replicas and backups, the crypto-shredding technique from Module 2 is the mechanism: destroy the key and every copy becomes unreadable at once.

![Storage objects move from active to cool to archive to verified deletion under protective lifecycle controls](./images/05_concept_storage_lifecycle_controls.png)

## Orphaned Data

The decommissioned bucket has a name, and it is worth treating as its own risk category rather than as an anecdote, because every organisation older than a few years has some.

`Orphaned data` is data whose owner, purpose, or dependent system no longer exists. It accumulates from shut-down products, completed migrations, departed teams, one-off analyses, and proofs of concept that were never cleaned up. It is dangerous for a specific reason: it carries all of the liability of live data and none of the attention, so it is neither monitored, nor patched, nor reviewed, nor included in anybody's mental model of what the company holds.

Four controls address it, and none of them is technically difficult.

**Require an owner tag on every data store**, enforced at creation, with the owner being a team rather than a person so that it survives resignations.

**Reconcile ownership against the directory quarterly.** Any resource whose owning team no longer exists is flagged automatically, which is what would have caught this bucket in 2021.

**Make decommissioning a checklist that includes data.** Shutting a product down should end with an explicit decision about each data store: delete, archive under retention with a stated expiry, or transfer ownership to a named team. Silence is the failure mode.

**Run discovery across the whole organisation, not per application.** The scanning services from the classification lesson find sensitive data in places nobody thought to point them at, which is precisely where orphaned data lives.

## Integrity and Durability

Two properties are often assumed and worth being precise about.

`Durability` is the provider's guarantee against losing an object to hardware failure, and the numbers offered are extremely high because objects are replicated across devices and facilities automatically. This genuinely removes a class of worry that on-premises storage carried.

`Integrity` is a different question, and durability does not answer it. The provider guarantees it will return the bytes it stored; it does not guarantee that those were the bytes you intended, or that nobody with valid permissions altered them since. For records that must be provably unaltered, such as audit logs and legal archives, the controls are checksums recorded at write time and verified on read, object lock so the data cannot be replaced, and versioning so that any change leaves the previous state visible.

## Your Turn

Take an organisation you know and list every place it stores files, not databases: object storage buckets, shared drives, document systems, ticketing attachments, email archives, and backup targets.

For each one, answer three questions: who owns it, what is the oldest thing in it, and what would happen to that oldest thing if nobody ever touched it again. In most lists, at least one entry has no clear owner and contains something from before the current team existed.

Now pick the store holding the most sensitive material and write its lifecycle policy in plain English: what class of object, moved to which tier after how long, deleted after how long, and which categories are exempt because of a retention obligation. Note the exemptions carefully, since that is where the two opposing obligations in this lesson meet.

Finally, run the decommissioning test on a system you know is being retired or has been. List its data stores and write, for each, which of the three outcomes applies: delete, retain with an expiry date, or transfer to a named owner. If any store has none of the three, you have found an orphan in the making, and it costs one sentence today to prevent the letter that arrives three years from now.
