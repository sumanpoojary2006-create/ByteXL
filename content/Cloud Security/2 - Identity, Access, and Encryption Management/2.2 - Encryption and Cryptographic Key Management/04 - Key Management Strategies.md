## Introduction

A cleanup task runs on a Saturday night at a media company. Its job is to remove resources that have not been accessed in one hundred and eighty days, and it works exactly as written.

Among the resources it removes is an encryption key. Nobody had called that key directly in six months, because the archive it protected was cold storage: four years of original video masters, kept for licensing renewals and legal obligations, read perhaps twice a year.

On Monday, the archive is still there. Every file is present, every byte intact, and every one of them permanently unreadable. There is no recovery procedure, no support ticket, and no vendor escalation that helps, because the entire design goal of a key management service is that nobody, including the provider, can decrypt without the key.

The company did not lose its data to an attacker. It lost the data to itself, through a control it had deployed correctly.

This is the part of cryptography that decides outcomes. Algorithms are settled and reliable; the interesting failures are all about **key management**, and they run in both directions. A key that too many people can use is a confidentiality failure. A key that nobody can use is an availability failure, and it is just as final.

**Definition:** `Key management` is the practice of generating, storing, distributing, using, rotating, and destroying cryptographic keys, along with controlling who may perform each of those operations. It is where nearly all real cryptographic failures occur.

![A media archive remains intact but permanently unreadable after its encryption key is deleted](images/04_intro_deleted_key_archive.png)

## The Life of a Key

A key has a lifecycle, and each stage has a way of going wrong.

**Generation.** Keys must come from a cryptographic random source, ideally generated inside the system that will protect them so that the material never exists anywhere else. A key generated on a developer laptop and uploaded has already been exposed to a laptop.

**Storage.** The key must live somewhere that resists extraction. In practice this means a key management service or a hardware security module, never a configuration file, never a repository, never an environment variable in a build system.

**Distribution.** The correct modern answer is that keys are not distributed at all. Applications do not receive keys; they ask the key service to perform an operation on their behalf, and the key stays put. If your design has a step where a key travels, look for a way to remove that step.

**Use.** Every use should be authorised by policy and recorded. This is what makes a key service a security control rather than a storage location.

**Rotation.** Replacing a key with a new one on a schedule, so that the amount of data protected by any single key, and the window in which an undetected compromise matters, are both bounded.

**Archival.** An old key usually cannot be destroyed when it is rotated, because data encrypted with it still exists. It moves into a state where it can decrypt but not encrypt.

**Destruction.** Deliberately and irreversibly removing a key, which permanently destroys everything it protected. Powerful when intended, catastrophic when not, as the media company discovered.

![The cryptographic key lifecycle includes audit, separation of duties, delayed destruction, and envelope-key rotation](images/04_concept_key_lifecycle_controls.png)

## The Hierarchy That Makes Rotation Possible

Rotation sounds simple and is not, if the key is used directly. Consider forty terabytes of archived video encrypted with one key. Rotating that key naively means downloading, decrypting, re-encrypting, and re-uploading forty terabytes, which is expensive, slow, and risky.

Envelope encryption from the previous lesson solves this, and it is the reason the pattern exists.

Because each object has its own data key, and only the small data keys are encrypted by the master key, rotating the master key means re-encrypting a few thousand tiny data keys rather than forty terabytes of video. The data itself is untouched.

This gives a hierarchy worth holding in mind.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Level</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Protects</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Rotation cost</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Root key, in an HSM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The key encryption keys</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rare and deliberate</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Key encryption key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The data encryption keys</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cheap; re-wrap small keys only</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data encryption key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The actual data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Expensive; requires re-encrypting data</td>
    </tr>
  </tbody>
</table>

Understanding this table also clarifies what provider "automatic key rotation" does and does not do. When a cloud service rotates a customer-managed key annually, it typically creates new key material for future encryption and retains the old material to decrypt existing data. Objects written last year remain encrypted under last year's material. This is a genuine and useful control, and it is not the same as re-encrypting your data, which is a distinct operation you must request deliberately.

## Why Rotate at All

Rotation is often performed because a policy says ninety days, which is the same reasoning that produced Vivek's forty-one keys in the identity unit. The genuine reasons are worth knowing so that you can set an interval by argument rather than by habit.

Rotation limits the volume of data protected by a single key, which matters both cryptographically and practically. It bounds the damage from an undetected compromise, since a key stolen quietly stops being useful for new data. It exercises the rotation procedure, so that when an emergency rotation is genuinely needed the process is familiar rather than theoretical. And it satisfies specific compliance requirements, which is an honest reason even when it is not a technical one.

That third reason is underrated. The organisation that has rotated routinely can respond to a suspected key compromise in an afternoon. The organisation that has never rotated discovers, during the incident, that three systems hard-coded the key identifier and one team left the company.

## Separation of Duties, Applied to Keys

The identity unit introduced separation of duties for privileged actions. Keys are where it is most concretely implemented, and the roles are worth distinguishing because conflating them is a common design flaw.

- **The key administrator** can create, rotate, disable, and set policy on a key. They cannot use it to decrypt.
- **The key user** can request encryption and decryption. They cannot change the key's policy or delete it.
- **The auditor** can read the key's configuration and its usage logs. They can do neither of the above.

The separation is real, and it is enforceable in every major cloud key service through policy. Its value is that no single compromised identity can both grant itself access and use it, and no single administrator can quietly read the data they are supposed to be protecting.

For the highest-value keys, `dual control` goes further: a sensitive operation such as destroying a key or exporting material requires two authorised people acting together. This is why key ceremonies at financial institutions involve several people, separate physical components, and a written record. It looks theatrical and it is a direct implementation of the principle that no one person should be able to end the organisation.

## Deletion, Recovery, and the Media Company's Weekend

The failure at the start of this lesson has a specific set of defences, and every one of them is available and off by default in some configuration somewhere.

**Mandatory waiting periods.** Cloud key services do not delete a key immediately. They schedule deletion after a waiting period, commonly seven to thirty days, during which the deletion can be cancelled. The waiting period should be set to the maximum your organisation can tolerate, because its entire purpose is to give a mistake time to be noticed.

**Deletion protection and policy guardrails.** An organisation-level guardrail that denies key deletion outright, except through a named break-glass path, is one of the highest-value uses of the mechanism described in the IAM lesson. Automated cleanup tasks should never hold this permission.

**Alerting on the schedule, not the deletion.** By the time the key is gone, nothing helps. An alert when deletion is scheduled, sent to humans who understand what the key protects, is the control that would have saved the archive.

**Knowing what a key protects.** The deepest problem in the media company was not the cleanup task. It was that nobody could look at the key and see that four years of masters depended on it. Keys need owners, descriptions, and tags naming the data they cover, for the same reason that fuse boxes need labels.

There is one more consideration, and it is genuinely difficult. Backing up key material improves availability and weakens security, because a backed-up key is a key that exists in more than one place. Managed cloud key services resolve this for you by maintaining durable, replicated storage of key material that you can neither export nor lose to a hardware failure, which is one of the strongest arguments for using them rather than operating your own.

## Crypto-Shredding: Deletion as a Feature

Turn the media company's disaster around and it becomes one of the most useful techniques in cloud data protection.

`Crypto-shredding` means deliberately destroying a key in order to render its data permanently unrecoverable. It solves a problem that is otherwise close to impossible in a distributed system: genuinely deleting data that exists across replicas, snapshots, backups, and archives in several regions.

Consider a privacy regulation requiring erasure of a customer's personal data on request. Physically locating and overwriting every copy in every backup is impractical and unverifiable. But if each customer's data is encrypted with a key specific to that customer, destroying that one key makes every copy, everywhere, permanently unreadable in a single operation, and the operation is auditable.

This technique is increasingly the standard architecture for erasure obligations, and it is worth carrying forward into the GDPR lesson in Module 4. The design decision that makes it possible, giving each tenant or each customer their own key, must be made at the beginning, because it cannot be retrofitted to data already encrypted under one shared key.

## Keys and Secrets Are Not the Same Thing

A distinction that saves confusion later. A `key` is cryptographic material used for encryption or signing, and it should never be readable by an application. A `secret` is a credential such as a database password or an API token, which the application must be able to read in order to use.

They belong in different services, with different behaviours. Key services perform operations without releasing the key. Secret managers store a value, control who may retrieve it, log every retrieval, and rotate it on a schedule, often by coordinating with the system that accepts it.

Getting this wrong in the obvious direction produces the pattern that the whole of this module argues against: an encryption key stored in a secrets manager, retrieved by the application, and held in a configuration variable, where it is one log statement or one crash dump away from exposure.

## Your Turn

Take any encrypted store you know of, or one you would build: a database of student records, a backup archive, or a bucket of uploaded documents.

Write down the answers to five questions about its key. Who can use it? Who can change its policy? Who can delete it, and how long is the delay before deletion becomes permanent? What exactly becomes unreadable if it is destroyed? And when it is rotated, does anything need re-encrypting, or only re-wrapping?

Most people can answer the first question and stall on the third and fourth. Those two are the ones that decide whether your organisation has a bad Saturday or a terminal one.

Then design the crypto-shredding version. Assume you must be able to erase one individual customer's data completely, including from backups you cannot enumerate. Write down how the keys would have to be organised for that to be a single operation, and write down what it would cost you to run: how many keys, created when, and by which part of the system.

Finally, note the tension you have just created. The design that makes erasure easy is also the design where losing one key destroys one customer's data irrecoverably. Write one sentence on how you would protect against that, and you will have written a key management strategy.
