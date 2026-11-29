## Introduction

A European customer emails a growing analytics company and asks it to delete all of their personal data. The company has thirty days, and its engineers spend the first three discovering how many places that data lives.

The primary database is straightforward. Then someone remembers the read replica, the nightly warehouse export, the search index, the customer support tool, the email marketing platform, three years of application logs containing the user's identifier, the machine learning training set built last quarter, and the backups, which are immutable by design and retained for a year specifically so they cannot be altered.

A second question arrives from the same customer: why does the signup form require a date of birth? Nobody in the company can answer. It has been collected since the first version and no feature has ever used it.

Both questions come from the same regulation, and neither is really a legal problem. They are consequences of architectural decisions made years earlier by people who had never been asked to reverse them.

**Definition:** The `General Data Protection Regulation` is European Union law governing the processing of `personal data`, meaning any information relating to an identified or identifiable natural person. It applies based on whose data is processed rather than where the company is located, which is why an Indian company with European customers is fully within its scope.

![One privacy deletion request must be traced across databases, search, support, marketing, logs, machine learning, and retained backups](./images/02_intro_deletion_across_systems.png)

## Two Words That Decide Everything: Controller and Processor

Before the principles, get the roles right, because they determine who carries which obligation.

A **controller** decides why and how personal data is processed. A **processor** processes it on the controller's instructions and nothing more. The analytics company is a controller for its own customer accounts. It is a processor when it handles data on behalf of its business clients. Your cloud provider is almost always a processor for the data you store on it.

This matters practically. Controllers must have a lawful basis, answer data subject requests, and notify regulators of breaches. Processors must act only on instructions, keep the data secure, permit audits, and be bound by a written contract, the data processing agreement. A processor that begins deciding purposes for itself, for example mining client data to improve its own product, has become a controller for that activity and has acquired every controller obligation, usually without noticing.

The contract is not something you negotiate with a hyperscaler; it is something you accept and file. The **AWS Data Processing Addendum**, the **Microsoft Products and Services Data Protection Addendum**, and the **Google Cloud Data Processing Addendum** are all incorporated into standard terms, and each provider publishes a subprocessor list with a notification mechanism for changes. An auditor will ask to see both, and the subprocessor list is the part teams have never looked at.

## The Principles, and What Each Costs an Engineer

GDPR states seven principles. Each one converts into an architectural requirement, which is the only form in which they are actionable.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Principle</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it demands</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Architectural consequence</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Lawfulness, fairness, transparency</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A valid basis for each purpose, explained plainly</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A record of purposes; consent captured with timestamp and version</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Purpose limitation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data collected for one purpose is not silently reused</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separate datasets per purpose; analytics not fed from live records by default</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Data minimisation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Collect only what the purpose needs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remove the unused date-of-birth field rather than keeping it in case</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Accuracy</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Keep it correct and allow correction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An update path that reaches every copy, not only the primary</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Storage limitation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Keep it no longer than necessary</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Automated retention and deletion, per dataset, running unattended</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Integrity and confidentiality</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Protect it appropriately for the risk</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Encryption, access control, logging, the whole of this course</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Accountability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Be able to demonstrate all of the above</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Records of processing, assessments, evidence that controls ran</td>
    </tr>
  </tbody>
</table>

Note that six of the seven are design decisions and only one is what engineers usually think of as security. The date-of-birth field fails minimisation, and it fails it at the point the form was designed, not at the point the question was asked.

## Personal Data Is Broader Than Engineers Assume

Before going further, the scope of the term needs correcting, because underestimating it is where most compliance failures begin.

Personal data includes the obvious items: name, email address, phone number, postal address. It also includes an IP address, a device identifier, a cookie identifier, a customer number, a location trace, and a photograph. It includes pseudonymised data, where identifiers have been replaced by tokens, because the person remains identifiable to whoever holds the mapping. And it includes inferences: a model's prediction that this customer is likely to churn is personal data about them.

A `special category` receives stricter treatment and generally needs an explicit basis: data revealing racial or ethnic origin, political opinions, religious beliefs, trade union membership, genetic and biometric data used for identification, health data, and data concerning sex life or sexual orientation.

Only genuinely `anonymous` data falls outside the regulation, and the bar is high: re-identification must be impossible by any means reasonably likely to be used, including combination with other datasets. Removing the name column does not achieve this. Treat pseudonymisation as a strong security control, which it is, and not as an exit from the regulation.

## Lawful Basis Is Not Always Consent

A widespread misunderstanding is worth correcting directly, because it produces both bad user experience and legal weakness.

Consent is one of six lawful bases and frequently the worst choice. It must be freely given, specific, informed, unambiguous, and as easy to withdraw as to give. If your service cannot function when a user withdraws consent, then consent was never freely given and the basis is invalid.

The others are usually more appropriate. **Contract** covers processing needed to deliver what the user signed up for, which includes the delivery address for an order. **Legal obligation** covers records you must keep, such as tax invoices. **Legitimate interests** covers processing a reasonable user would expect and which does not override their rights, such as fraud prevention, and it requires a documented balancing assessment. The practical error is a cookie banner demanding consent for something the service cannot operate without, which is both annoying and, on inspection, not real consent.

## Rights Turn Into Engineering Requirements

Data subjects have rights that must be satisfied, generally within one month. Each becomes a system capability.

- **Access.** Produce everything you hold about this person. Requires knowing every store containing their data.
- **Rectification.** Correct it, everywhere.
- **Erasure**, the right to be forgotten. Delete it, subject to exceptions where you must retain it.
- **Portability.** Export it in a structured, machine-readable format.
- **Restriction and objection.** Stop certain processing while keeping the record.
- **Rights around automated decisions.** Explain and allow human review where a decision has legal or similarly significant effect.

The engineering insight is that all six depend on a single capability: **knowing every location where a given person's data exists.** Build that and the rights become tractable. Skip it and every request becomes the three-day archaeology the analytics company performed.

Two architectural decisions make that capability real, and both must be taken early.

**Generate the data map rather than writing it.** A document describing where personal data lives is stale within a quarter. Automated discovery keeps it true: **Amazon Macie** scanning S3, **Microsoft Purview** across Microsoft 365 and Azure data estates, and **Google Cloud Sensitive Data Protection** across Cloud Storage and BigQuery all identify personal data and report where it sits. Run them on a schedule and treat the output as the map.

**Use one durable internal identifier everywhere.** If every system references the same subject identifier, a request becomes a set of queries. If each system has its own notion of the user, it becomes an investigation.

![A GDPR-aligned cloud data lifecycle connects purpose, minimization, protection, sharing, retention, and data-subject response](./images/02_concept_gdpr_data_lifecycle.png)

## The Backup Problem, and the Technique That Solves It

The honest hard case is backups. Deleting one record from an immutable backup is usually impossible and often undesirable, since backups exist precisely to be unalterable, as Unit 4.1 argued at length.

The accepted position is to document that backups are excluded from immediate erasure, ensure they are not used for live processing, apply a defined retention period after which the backup expires naturally, and record a procedure guaranteeing that if a backup is ever restored, outstanding deletions are reapplied. That is defensible. Silently ignoring backups is not, and quietly reinstating an erased person after a restore is worse than either.

There is also a technique that removes the problem rather than documenting it, and it is the crypto-shredding approach from Module 2 applied to privacy. If each subject's sensitive data is encrypted under a key specific to that subject, destroying the key renders every copy unreadable at once, including copies in backups you cannot practically enumerate.

```bash
# Erasure by key destruction rather than by hunting every copy
aws kms schedule-key-deletion \
  --key-id alias/subject-9f2c41 \
  --pending-window-in-days 7
```

Two honest caveats. The seven-day window is the shortest AWS permits, and it exists for the safety reason the key management lesson gave. And this only works if the per-subject key existed from the beginning, which makes it an architectural decision taken at registration rather than an operational one taken when the request arrives.

## Breach Notification Runs on a 72-Hour Clock

If a personal data breach is likely to result in a risk to individuals, the supervisory authority must be notified without undue delay and within 72 hours of becoming aware. Where risk is high, affected individuals must be told as well.

Seventy-two hours is short. It is not enough time to complete an investigation, which is why the regulation permits phased notification. What it does require is that you can determine, quickly, what data was involved and whose. Organisations that cannot answer that question spend the window doing forensics rather than deciding, and the clock does not pause. This is the operational reason data inventory work is not administrative overhead, and it is why the data-plane logging that Module 5 covers is a privacy control as much as a security one.

One exemption is worth knowing because it changes an engineering decision into a legal outcome. Where the data was encrypted and the keys were not compromised, so the data is unintelligible to whoever obtained it, notification to individuals may not be required. That is the strongest practical argument for customer-managed keys with restrictive policies.

Indian organisations carry a second, faster clock. CERT-In's directions require reporting specified incidents within six hours of noticing them, regardless of whether personal data was involved.

## Transfers and Residency

Personal data moving outside the European Economic Area needs a transfer mechanism: an adequacy decision covering the destination country, standard contractual clauses plus a transfer impact assessment, or another approved route. India does not currently hold an adequacy decision, so an Indian company serving European customers typically relies on the clauses plus an assessment.

In cloud terms this makes region selection a compliance decision rather than a latency one, and the engineering response is to enforce the choice instead of documenting it.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyOutsideEuRegions",
    "Effect": "Deny",
    "Action": "*",
    "Resource": "*",
    "Condition": {
      "StringNotEquals": {
        "aws:RequestedRegion": ["eu-west-1", "eu-central-1"]
      }
    }
  }]
}
```

The equivalents are an Azure Policy allowed-locations initiative assigned at a management group, and a Google Cloud organisation policy constraint on resource locations. Beyond region choice, providers offer stronger boundaries: **Microsoft's EU Data Boundary** keeps customer data and much operational data within Europe, **Google's Assured Workloads** can constrain both data location and the location of support personnel permitted to access it, and AWS offers the European Sovereign Cloud alongside region-level controls.

Two details catch teams out. Support and administrative access from outside the region can constitute a transfer even when storage is regional, which is exactly what the Assured Workloads personnel controls address. And several managed services replicate metadata globally by default, so the data is in Frankfurt while the index of it is not. Both are answerable, and both must be checked rather than assumed. Transfer mechanisms also shift with case law, so this is one area where qualified legal advice is genuinely required rather than nominally recommended.

## Privacy by Design, and the Assessment That Forces It

Two obligations turn the principles into process rather than aspiration, and both sit early in the development cycle where engineers can act on them.

**Data protection by design and by default** requires privacy to be built into processing from the outset and the most privacy-protective settings to be the defaults. The second half is stricter than teams expect: a profile that is public unless the user changes a setting fails, because the default was not the protective option. Sharing switched off, retention set to the shortest workable period, optional fields genuinely optional, analytics opt-in rather than opt-out.

A **data protection impact assessment** is required before processing likely to result in high risk to individuals, and the triggers are worth memorising because they are common in ordinary products: systematic and extensive automated evaluation including profiling, large-scale processing of special category data such as health or biometrics, and systematic monitoring of a publicly accessible area.

The assessment documents the processing and its purposes, assesses necessity and proportionality, identifies risks to individuals, and records the measures taken to address them. Its real value to an engineer is that it happens before the build, which is when data minimisation is free. Removing a field from a design costs nothing; removing it from a live system with four years of history costs a migration, a backfill, and a conversation about the analytics that quietly came to depend on it.

The recurring lesson is that almost every expensive privacy problem is a design decision that was cheap at the time it was made. The analytics company's date of birth was one keystroke in a form specification, and it became a legal question five years later.

## India's DPDP Act, in Contrast

Indian students will more often be governed by the Digital Personal Data Protection Act 2023, and knowing where it differs is directly useful.

The vocabulary changes: the controller is a `Data Fiduciary`, the processor a `Data Processor`, and the individual a `Data Principal`. Consent is the primary basis, supported by a defined set of legitimate uses, and the consent notice must be available in the languages of the Eighth Schedule. Significant Data Fiduciaries carry extra duties including a Data Protection Officer based in India, independent audits, and impact assessments. Breaches are notified to the Data Protection Board and to affected principals.

The most important structural difference for an architect concerns transfers. Rather than an adequacy model, the Act permits transfers except to countries the government restricts, which is a lighter default than GDPR's. Sector rules still bite independently, and the RBI's requirement that payment system data be stored in India applies regardless of what the DPDP Act permits.

An organisation building for both regimes should design to the stricter of the two, because a system that can locate, export, and erase one person's data satisfies both, while a system that cannot satisfies neither.

## Your Turn

Take a signup or onboarding form in any product you know and list every field it collects.

Beside each, write the purpose it serves and the lawful basis you would claim. Fields where you cannot name a current feature that uses the data are minimisation failures, and they are extremely common. The analytics company's date of birth is in almost every form you will examine.

Then take one identifier, an email address or a user ID, and map every system that holds it: databases, replicas, caches, search indexes, logs, analytics, third-party tools, and backups. Count them. That count is the true cost of an erasure request, and it is usually three times what people guess.

Next, decide which erasure strategy you would adopt for that identifier: per-system deletion with a documented backup position, or per-subject key destruction. Write down what each would require, and note that the second one demands a decision at registration rather than at request time.

Finally, write the six-sentence breach notification you would send if this product were compromised tonight, covering what data was involved, how many people, the likely consequences, and what you are doing about it. Then look at the sentence naming which records were accessed and ask whether your current logging would let you write it truthfully. That single sentence is where most organisations discover their monitoring gap, and the next lesson turns to a regime where the equivalent failure carries even sharper consequences.
