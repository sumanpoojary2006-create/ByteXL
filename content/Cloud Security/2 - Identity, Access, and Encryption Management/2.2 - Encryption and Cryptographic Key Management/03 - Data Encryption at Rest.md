## Introduction

A breach notification goes out from a travel booking company. Four hundred thousand customer records were taken: names, passport numbers, dates of birth, itineraries.

The notification contains a sentence that appears in almost every breach notification ever written. "All customer data was encrypted at rest using industry-standard AES-256 encryption."

The sentence is entirely true. It is also completely irrelevant to what happened, and the gap between those two facts is the most important idea in this lesson.

The attacker did not steal a disk. They compromised a server that was already authorised to read the database. When that server issued a query, the storage layer decrypted the data automatically, exactly as designed, because a legitimate request from an authorised system is precisely the situation the encryption was built to serve. The attacker received plain text, four hundred thousand times, and the encryption never had an opinion about it.

Encryption at rest is a real and necessary control. It defends against a specific and narrow set of threats, and understanding exactly which ones is the difference between a security engineer and someone reciting a compliance checklist. **Encryption at rest** protects data from those who obtain the storage. It does nothing about those who obtain the access.

**Definition:** `Encryption at rest` protects stored data by keeping it as ciphertext on the storage medium, decrypted only when read through an authorised path. Its protection is bounded by who can invoke that path, which makes the permissions on the key at least as important as the encryption itself.

![Encryption at rest blocks a stolen disk but not a compromised application already authorized to read records](images/03_intro_at_rest_access_boundary.png)

## What It Actually Defends Against

Being precise here is the whole lesson, so the threats are worth listing individually.

**Encryption at rest does defend against:**

- **Physical theft of a disk**, from a data centre or an office.
- **Improper disposal of hardware.** A decommissioned drive that is resold or discarded reveals nothing. In a cloud, this is genuinely one of the more valuable guarantees, because you cannot supervise the provider's hardware retirement.
- **A snapshot or backup copied to the wrong place**, provided the key does not travel with it.
- **Another tenant's access to reused physical storage**, which the provider prevents in several ways, of which encryption is one.
- **Some regulatory obligations**, where a loss of encrypted data with the key intact may not constitute a reportable breach at all. This is a real and often decisive benefit.

**Encryption at rest does not defend against:**

- **A compromised application** with legitimate access, which is the travel company's case.
- **Stolen credentials** belonging to a user or workload permitted to read the data.
- **A misconfigured permission** that makes storage readable by the public, since the service decrypts obligingly for whoever it has been told is authorised.
- **An insider** with legitimate access.
- **Any attack against data in use**, since it is decrypted in memory while being processed.

Read the two lists together and a pattern appears. Encryption at rest defends the medium. Access control defends the data. An organisation that treats the first as a substitute for the second has protected itself against the least likely attack in its threat model, which was exactly the point made in the threat landscape lesson.

## How It Is Implemented: Envelope Encryption

Nearly every cloud storage service uses the same structure, and recognising it once explains all of them.

Data is not encrypted directly with a key you manage. Instead:

1. A `data encryption key`, or DEK, is generated for the specific object, volume, or database, and used to encrypt the data with AES.
2. That data key is itself encrypted with a `key encryption key`, or KEK, which lives in a key management service and never leaves it.
3. The encrypted data key is stored alongside the encrypted data.
4. To read, the service sends the encrypted data key to the key management service, which decrypts it if the caller is permitted, and returns the plain data key for use in memory.

This is called `envelope encryption`, and it is the hybrid pattern from the fundamentals lesson applied to storage. It exists for three practical reasons: the master key never has to leave its protected home, huge volumes of data can be encrypted without every operation contacting the key service, and a per-object key limits how much data any single key protects.

The fourth step is where the actual security decision lives, and it is worth reading again. Decryption happens when the key management service agrees that the caller is permitted. Which means **the permissions on the key are a second, independent access control on the data**, and this is the part most teams never use.

![Envelope encryption stores an encrypted data key with ciphertext while the key-encryption key stays inside KMS](images/03_concept_envelope_encryption.png)

## Two Locks Are Better Than One

Because the key has its own policy, you can require that reading data satisfies two separate authorisations: permission on the storage, and permission on the key.

This is genuinely useful, and it is one of the few ways encryption at rest helps against the threats in the second list.

Consider a storage bucket holding passport scans, encrypted with a customer-managed key whose policy permits decryption only by the document processing service's identity, and only from within a specific network. Now suppose someone misconfigures the bucket and makes it public. Anonymous readers receive ciphertext, because the key policy refuses them. The misconfiguration is still a serious incident, and it is not a data breach.

That is a meaningful improvement over the travel company's design, and it costs nothing but a deliberate key policy. The general rule: use provider-managed keys where encryption is a baseline hygiene measure, and use customer-managed keys with restrictive policies wherever you want the key to act as a second lock. The next two lessons take this apart in detail.

## The Layers Where Encryption Can Happen

Encryption at rest is not one thing; it can be applied at several depths, and they protect against different attackers.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Who can still read it in plain text</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Disk or volume encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Anyone with access to the running system</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effectively none; enable it always</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Storage service encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Anyone permitted by storage policy and key policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effectively none; usually the default</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transparent database encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Anyone who can query the database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Small; no application change</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Field-level encryption in the application</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only code paths holding the key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Real: searching, sorting, and joining break</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tokenisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only the token service and those permitted by it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A service to run, and a strong reduction in scope</td>
    </tr>
  </tbody>
</table>

The first three rows are what most organisations mean by encryption at rest, and all three share a property: a compromised application reads everything. They are worth having, they are cheap, and they do not address the travel company's breach.

## Field-Level Encryption and Its Real Cost

Encrypting specific fields inside the application, before the data reaches the database, changes the picture because the database never holds the plain value. A database administrator, a compromised query path, an exported backup, and an analytics extract all see ciphertext.

The cost is not computational, it is functional, and it is worth being blunt about because it decides feasibility.

You cannot search an encrypted field with a normal query, because equal plaintexts produce different ciphertexts if the encryption is done correctly. You cannot sort by it, you cannot join on it, and you cannot compute a range over it. Every one of those operations must move into the application, after decryption, which changes how much data must be pulled and how the feature is designed.

There are partial answers. `Deterministic encryption` produces the same ciphertext for the same input, restoring equality search at the cost of leaking which records share a value, which for a field like a city name reveals a great deal. Blind indexes store a keyed hash alongside the ciphertext for lookup. Each is a considered trade rather than a free improvement.

The practical conclusion is that field-level encryption belongs on a small number of genuinely sensitive fields that you rarely query: passport numbers, identity numbers, bank account details, health notes. Applying it to everything produces an application that cannot function and a team that quietly removes it.

## Tokenisation, the Option People Forget

`Tokenisation` replaces a sensitive value with a meaningless substitute, with the mapping held in a separate, tightly controlled service. The application stores the token and, for most of its work, never needs the real value at all.

This is the strongest option in the table for a specific reason: it removes the data rather than protecting it. The travel company's booking system needs to know that a passport was verified and needs the number only at the moment of an airline submission. Everything else, the search, the itinerary, the customer service screen, works perfectly on a token.

The regulatory effect is substantial. Systems holding only tokens fall largely outside the scope of standards that govern the real data, which is why tokenisation is the standard approach for card payments, as the PCI DSS lesson in Module 4 will discuss. This is the avoidance treatment from the risk management lesson, expressed in an architecture.

## Backups, Snapshots, and the Copies You Forgot

Two operational failures recur often enough to be worth naming.

**A snapshot inherits its encryption, and its key.** Copying a snapshot to another region or another account requires the key to be usable there. Teams frequently solve this by re-encrypting with a provider-managed key or by widening a key policy, and in doing so quietly remove the second lock they built. The copy in the disaster recovery region is often the least protected copy of your most sensitive data.

**Enabling encryption does not encrypt what is already there.** Most services encrypt on write. Turning the setting on protects new data and leaves existing objects as they were, so the fix requires rewriting the data, and a compliance report that reads "encryption enabled" may describe a store that is half plaintext.

The general habit is the one from the deployment lesson: enumerate every copy. Primary store, replicas, snapshots, backups, exports, logs, and the analytics warehouse. Encryption applied to the first and not the rest is a common and comfortable illusion.

## What the Travel Company Should Have Built

Their sentence would have been different with three changes, none of them exotic.

Passport numbers would be tokenised, so the booking database holds tokens and the real numbers live in one small service with its own access control and its own audit trail. The remaining sensitive fields would be encrypted with a customer-managed key whose policy permits decryption only from the specific service identity, so a compromised web server reaches ciphertext. And the key management service would log every decryption request, so four hundred thousand decryptions in one night would be a detectable event rather than a discovery made weeks later.

Notice that all three changes are about access to the key, not about the strength of the encryption. AES-256 was never the weak point, and the phrase in the notification was never the answer to the question anybody was actually asking.

## Your Turn

Take an application you know and list the five most sensitive fields it stores.

For each field, write down two things: which of the five layers in the table currently protects it, and which operations the application performs on it. The second column is what makes the decision, because a field that is only ever displayed on one screen can be encrypted or tokenised cheaply, while a field the application searches on cannot.

Now assume an attacker obtains the application's own database credentials, exactly as in the travel company breach. Go through your five fields and mark which ones the attacker reads in plain text. If the answer is all five, your encryption at rest is protecting you against disk theft alone, which is worth knowing precisely.

Finally, pick the one field where you would introduce tokenisation, and write down which parts of the application would have to change and which would not. Most students discover that the number of places genuinely needing the real value is one or two, and that discovery is the single most useful thing this lesson can leave you with.
