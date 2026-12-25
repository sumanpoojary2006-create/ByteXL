## Introduction

A European hospital group is evaluating Kavya's company as a supplier, and their security questionnaire contains a question her team has never had to answer in writing before.

*"Can your cloud provider decrypt our patient data without your involvement?"*

Her first instinct is to answer no, because the data is encrypted and she has never given the provider a key. Her second instinct, which is the correct one, is to go and find out what is actually true.

What she finds is that the storage buckets holding patient documents use the provider's default encryption, with keys the provider creates, owns, rotates, and manages entirely. The data is genuinely encrypted, the arrangement is genuinely secure against the threats it was designed for, and the honest answer to the hospital's question is yes: the provider holds the key, and could in principle be compelled to use it.

That answer would not be a problem for most workloads. For a hospital in a jurisdiction with strict expectations about who can access health records, it decides the contract.

The distinction Kavya just discovered is the one this lesson is about. Cloud key management services offer several arrangements that all describe themselves as encryption, and they differ in exactly one dimension that matters: **who holds the key, and who can be excluded**.

**Definition:** A `cloud key management service` generates, stores, and uses cryptographic keys inside a protected boundary, performing encryption and decryption on behalf of authorised callers without releasing key material. The main services are AWS KMS and CloudHSM, Azure Key Vault and Managed HSM, and Google Cloud KMS.

![Kavya compares provider-managed, customer-managed, external, and client-side keys by ownership and exclusion](images/05_intro_kavya_key_ownership.png)

## What the Service Actually Does

The core idea is worth restating because it is what makes these services different from a secure filing cabinet.

You do not fetch a key from a key management service. You send it a request: encrypt this data key, or decrypt this encrypted data key. The service checks whether your identity is permitted, performs the operation inside its own boundary, returns the result, and writes an audit record. The key material itself never crosses the boundary and cannot be exported.

Three consequences follow, and each one answers a problem from earlier lessons.

**The key cannot be stolen from your application**, because your application never has it. An attacker who compromises the application inherits the ability to make requests, which is a serious problem, and a different one from possessing key material that works forever from anywhere.

**Every use is logged.** A record of who asked to decrypt what, and when, exists independently of the storage service. This is the log that would have made four hundred thousand decryptions in one night visible in the travel company's breach.

**Access to the key is a policy decision**, evaluated by the same IAM machinery from Unit 2.1, which is what makes the key a second, independent lock.

![A managed key service checks policy, performs operations with a non-exportable hardware-protected key, and logs every use](images/05_concept_kms_trust_boundary.png)

## The Four Arrangements

The questionnaire Kavya received is really asking which of these she is using.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Arrangement</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Who controls the key</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">You gain</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">You take on</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider-managed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The provider entirely</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Encryption with zero effort or cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No key policy, no usage audit, no separate lock</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customer-managed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You, inside the provider's service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Key policy, rotation control, usage logs, disable and destroy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A small cost and the duty not to lose it</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Bring your own key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You generate, provider stores</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provable origin of the key material</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Secure generation, transport, and your own backup</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">External or hold your own key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You, outside the provider entirely</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The provider genuinely cannot decrypt alone</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Your key store becomes a hard availability dependency</td>
    </tr>
  </tbody>
</table>

The first row is Kavya's current position and is the default almost everywhere. It is not a bad choice; it is an unexamined one. For internal logs, build artefacts, and non-sensitive content it is exactly right, and spending effort to change it would be effort taken from something that matters.

The second row is where most sensitive workloads should sit, and the reason is the third column rather than any cryptographic difference. A customer-managed key gives you a policy you write, an audit trail of every use, and the ability to disable the key immediately during an incident, which is the fastest data containment action available in a cloud environment. Nothing about the encryption is stronger. Everything about your control over it is.

The fourth row is what the hospital is really asking for, and it deserves a careful reading. When the key lives outside the provider, in your own key store or a third party's, the provider must call out to you for every decryption. You can refuse. You can log independently. You genuinely can answer no to the questionnaire.

You also now own the most consequential availability dependency in your architecture. If your external key store is unreachable, your data is unreadable, not slowly but instantly and completely, and this is not theoretical: organisations that adopt external key management discover that their key store's uptime requirement is higher than that of the application it protects. It is the right choice for a narrow class of regulatory situations and the wrong choice as a general posture.

## HSMs and Assurance Levels

A `hardware security module` is a dedicated, tamper-resistant device that generates and stores keys and performs cryptographic operations, built so that extracting key material is physically as well as logically prevented. Tampering typically causes the device to erase itself.

Cloud services expose this in tiers, and the vocabulary differs by provider while the ladder is the same.

The standard key management service is `multi-tenant`: your keys are protected by hardware shared with other customers, isolated logically. This is appropriate for the great majority of workloads.

A `dedicated` or `managed HSM` tier gives you hardware that no other customer shares, at substantially higher cost, and is chosen for regulatory reasons more often than technical ones. Certain financial and government requirements specify single-tenant hardware, and payment card processing requirements around key handling are a common driver.

The certification you will see quoted is `FIPS 140-2` or its successor `FIPS 140-3`, with levels from 1 to 4 describing physical and logical protection. Level 2 requires evidence of tampering; level 3 requires active resistance and identity-based authentication for operators. When a questionnaire asks for FIPS 140-2 Level 3, it is asking which tier of the service you are using, and the answer is a product choice rather than an engineering effort.

## Key Policies, Grants, and the Second Lock

The mechanism that makes a customer-managed key useful is its policy, and this is the part teams most often leave at the default.

A key's policy is a resource-based policy, exactly as described in the IAM architecture lesson. It states which principals may use the key for encryption, which may use it for decryption, which may administer it, and under what conditions.

Two conditions are worth learning specifically because they turn a key policy into a meaningful control.

**Restrict by calling service.** A condition can require that the request comes via a particular service, so that the key may be used to decrypt objects through the storage service but not by a principal calling the key service directly.

**Restrict by context.** Encryption context, or additional authenticated data, binds a decryption request to metadata such as a specific bucket or a specific customer identifier. A request to decrypt a data key that does not present the matching context fails, which prevents a stolen encrypted data key from being decrypted in a different setting.

Combined with the separation of duties from the previous lesson, this produces the design the travel company lacked: a key that only the document service, calling through the storage service, with the correct context, can use, while administrators who can rotate and delete the key cannot read a single record with it.

## Regions, Replication, and a Trap

Keys are regional resources, and this catches people during disaster recovery planning.

A key created in the Mumbai region cannot, by default, decrypt data in the Singapore region. This is a deliberate boundary that supports the data residency requirements from Module 1, and it becomes a problem the first time someone copies a snapshot across regions.

Providers offer multi-region or replicated keys for exactly this situation, where related key material exists in several regions under one logical identity. The trap is the one flagged in the previous lesson: teams that hit the cross-region wall often solve it by re-encrypting the copy with a provider-managed key, quietly downgrading the disaster recovery copy of their most sensitive data to the arrangement in the first row of the table. Whatever the primary store uses, the replica and the backup should use the equivalent, and that should be verified rather than assumed.

## Cost, and Why It Shapes Design

Key services charge a small monthly fee per key and a small fee per request, and both numbers are low enough to be ignored until they are not.

Two designs get expensive. A key per customer, for the crypto-shredding architecture from the previous lesson, multiplies the monthly fee by the number of customers, which is fine at a thousand customers and worth calculating at a million. And an application that calls the key service on every single record operation, rather than caching a data key for the duration of a batch, multiplies the per-request fee by the transaction volume.

Envelope encryption is what makes both affordable. The data key is fetched once and used for many operations in memory, so key service calls scale with sessions or files rather than with rows. Understanding this is what lets you propose per-customer keys without the finance team refusing, because you can show that the cost is driven by key count and call pattern, both of which you control.

## What Kavya Should Answer

Her honest reply has three parts, and writing it is a good model for how to answer a security questionnaire.

She states the current position plainly: patient documents are encrypted at rest with provider-managed keys, so the provider retains the technical ability to decrypt.

She states the change she is making: those workloads move to customer-managed keys, with a policy restricting decryption to the named document service under a per-hospital encryption context, with all key usage logged to an account the application cannot write to, and with the ability to disable the key immediately on request.

She states, without being asked, the option she is not taking and why: external key management would place the key entirely outside the provider, and she is not proposing it because the resulting availability dependency is, in her judgement, a greater risk to patient care than the threat it removes, though she will implement it if the hospital's regulator requires it.

That third paragraph is what distinguishes a security engineer from a salesperson. It offers a considered position, names the trade honestly, and leaves the decision with the party who owns the risk.

## Your Turn

Take any system you know that stores something sensitive, and answer Kavya's question about it: could the cloud provider, or the hosting company, read this data without your involvement?

For most systems the answer is yes, and the useful part is working out the specific reason. Is it because the keys are provider-managed, because the application decrypts anyway, or because nobody has ever looked?

Now choose the single most sensitive data store in that system and design its key arrangement. Write down the key's policy in plain English: which identity may decrypt, through which service, under what conditions, and who may administer it without being able to read the data. Then write down the two operational answers that people forget, which are what happens when the key must be rotated, and what happens if the key becomes unavailable during an incident at three in the morning.

Finally, decide whether you would recommend external key management for this system, and write one sentence for the recommendation and one sentence against it. If you cannot write the sentence against, you do not yet understand what you would be signing up for, and the availability dependency described in this lesson is the thing you would be discovering the hard way.
