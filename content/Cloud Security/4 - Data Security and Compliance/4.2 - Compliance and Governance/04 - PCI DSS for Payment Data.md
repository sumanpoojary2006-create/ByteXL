## Introduction

An online retailer is told its annual PCI assessment will cover two hundred and forty systems, and the quoted cost of the assessment alone exceeds the security team's yearly budget.

The scope is that large because card numbers travel widely. The checkout service handles them, which is expected. But the order confirmation email contains the last four digits and passes through a marketing platform. The customer service tool displays the full number to agents handling refunds. The fraud analysis pipeline receives a copy. Call recordings capture customers reading their card details aloud, including the three-digit security code. And a debugging log written during a payment failure last year contains complete card numbers in plain text.

Every system that touches this data is in scope, along with every system connected to those systems without adequate segmentation. The retailer did not decide to have two hundred and forty systems in scope. It decided, one integration at a time, to let card data flow, and scope followed.

**Definition:** The `Payment Card Industry Data Security Standard` (PCI DSS) is a security standard that applies to any entity that stores, processes, or transmits payment card account data. The current supported version is PCI DSS v4.0.1. It is maintained by the payment card industry and enforced through acquiring banks and contracts rather than as legislation.

![Card numbers spreading into email, marketing, support, fraud tools, recordings, and logs expand PCI scope to hundreds of systems](./images/04_intro_card_data_scope_sprawl.png)

## Two Categories of Data, One Absolute Rule

PCI DSS distinguishes cardholder data from sensitive authentication data, and the distinction carries the only truly absolute rule in the standard.

**Cardholder data** is the primary account number, the cardholder name, the expiry date, and the service code. The primary account number, usually called the PAN, is the field that determines scope. It may be stored, if you protect it: rendered unreadable through strong cryptography, truncation, or tokenisation, with the standard permitting display of at most the first six and last four digits.

**Sensitive authentication data** is the full magnetic stripe or chip data, the security code printed on the card, and the PIN. **This must never be stored after authorisation, under any circumstances, encrypted or not.** There is no compensating control, no business justification, and no exception.

That rule is what makes the retailer's call recordings a serious finding. A customer reading a security code aloud creates stored sensitive authentication data, which is why compliant contact centres pause recording during payment capture, or use dual-tone entry that keeps the digits out of the audio stream entirely.

It is also why the debugging log is worse than it looks. A log line capturing a full request body during a payment failure may contain the PAN and the security code together, in plain text, replicated into whatever log aggregation vendor the retailer uses, and retained for whatever period that vendor defaults to. This is the same failure the HIPAA lesson described with patient identifiers, and it has the same fix: scrub at the logging library, never at the reviewer's discretion.

## Scope Is a Design Decision, and It Is the Whole Game

Everything expensive about PCI DSS scales with scope, so the highest-value work happens before any control is implemented.

The `cardholder data environment` comprises the systems that store, process, or transmit account data, plus any system that could affect their security. That last clause is what surprises people: a shared jump host, a monitoring agent, a build pipeline that deploys to in-scope systems, or an identity provider serving them is itself in scope.

Three techniques reduce scope substantially, and they compose.

**Keep the data out of your systems entirely.** A hosted payment page, or hosted fields served directly by the payment provider, means the card number travels from the customer's browser to the provider without touching your servers. In India this is the standard integration offered by Razorpay, PayU, Cashfree, and Stripe, and internationally by the same providers plus Adyen and Braintree. This is the single largest reduction available, moving many merchants from the most demanding self-assessment questionnaire to the least.

**Tokenise.** Replace the PAN with a token that is useless if stolen, and let the provider hold the real value. Downstream systems, meaning refunds, fraud analysis, and analytics, work on tokens and leave scope. This is the same technique the encryption at rest lesson recommended in Unit 4.1, applied to the data type it was invented for. Note that the tokenisation service itself remains highly sensitive, so this concentrates risk rather than eliminating it.

**Segment.** Isolate the remaining in-scope systems on their own network with tightly controlled paths, which is Module 3's segmentation lesson with a regulator attached. Segmentation only reduces scope if it is effective, and assessors require it to be tested, typically through penetration testing that attempts to cross the boundary. **Segmentation that has never been tested is assumed to have failed.**

Applied to the retailer, these three would remove the marketing platform, the customer service tool, the fraud pipeline, and the call recordings from scope, leaving a small environment that is genuinely assessable.

![Tokenization and a segmented payment zone keep PAN out of ordinary business systems and reduce the cardholder-data environment](./images/04_concept_tokenized_payment_zone.png)

## The Indian Context: RBI Tokenisation and Localisation

Students working on Indian payment systems face two additional requirements that interact with PCI DSS, and knowing them separates a useful engineer from one who has only read the international standard.

**Card-on-file tokenisation is mandatory.** Since 2022, the Reserve Bank of India has prohibited merchants and payment aggregators from storing actual card numbers for saved-card functionality. The card details are replaced by a token issued by the card network, specific to the combination of card, merchant, and device. A merchant that wants a saved-card experience must implement network tokenisation through its payment aggregator.

The security consequence is unusually favourable. A regulation intended to protect consumers also removes the highest-risk data from thousands of merchant systems, which shrinks PCI scope as a side effect. This is the avoidance treatment from the Module 1 risk lesson, imposed by a regulator rather than chosen by an architect.

**Payment data must be stored in India.** The RBI's 2018 directive requires the full end-to-end transaction data of payment systems to be stored in a system only in India. This is a residency requirement of the kind the deployment models lesson described, and it is decided by where every copy sits, including disaster recovery replicas and analytics extracts. A merchant using an international payment provider must confirm where that provider stores Indian transaction data, and the answer belongs in the provider's own compliance documentation rather than in an assumption.

The two together mean an Indian merchant's realistic target architecture is: no PAN anywhere in your systems, network tokens for saved cards, transaction data in an Indian region, and a payment aggregator that holds the sensitive material under its own PCI DSS Level 1 attestation.

## What Validation Actually Looks Like

How you demonstrate compliance depends on how you process and how much.

Merchants fall into levels based on annual transaction volume, with the largest requiring an on-site assessment by a Qualified Security Assessor producing a Report on Compliance, and smaller ones completing a Self-Assessment Questionnaire. The questionnaire type depends on the integration, and this is where scope reduction pays visibly.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Integration</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Questionnaire</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Rough effort</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fully outsourced, hosted payment page, no card data touches you</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SAQ A</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tens of questions</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Your page, provider's embedded fields, data posts direct to provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SAQ A-EP</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Substantially more, including your web infrastructure</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Card data reaches your systems</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SAQ D</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hundreds of questions, evidence for each</td>
    </tr>
  </tbody>
</table>

Service providers, meaning organisations handling card data on behalf of others, face additional requirements and validate separately, usually annually as a Level 1 service provider if volumes are significant.

Where a requirement genuinely cannot be met as written, `compensating controls` are permitted, but they must meet the intent and rigour of the original, be documented, and be validated by the assessor. They are a legitimate mechanism and a poor default.

## The Twelve Requirements, Grouped

The standard's twelve requirements sit under six objectives, and reading them grouped makes the shape obvious: they are the whole of this course applied to one data type.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Objective</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Requirements</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cloud equivalent</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where this course covered it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Build and maintain a secure network</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1, 2</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security groups, no default credentials, hardened images</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit 3.1</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Protect account data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">3, 4</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tokenisation, customer-managed keys, TLS on every hop</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit 2.2, Unit 4.1</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Maintain a vulnerability management programme</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5, 6</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Image scanning, dependency scanning, patch pipeline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit 1.2, Unit 6.2</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Implement strong access control</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">7, 8, 9</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Least privilege, unique identities, MFA, provider physical controls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit 2.1</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Regularly monitor and test networks</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">10, 11</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Centralised immutable logs, quarterly scans, annual testing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Module 5</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Maintain an information security policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">12</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Documented policy, training, incident response plan</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit 5.2, Unit 4.2</td>
    </tr>
  </tbody>
</table>

Requirement 10 is worth singling out. It mandates logging of all access to cardholder data and to the audit trails themselves, time synchronisation, and protection of logs from alteration, with retention of at least twelve months and the most recent three months immediately available for analysis. That is the logging architecture of Module 5 written as a compliance obligation, and it is among the most frequently failed requirements because retention and immutability are afterthoughts. The object lock and separate-account pattern from the backup lesson satisfies it directly.

Two changes introduced in v4.0 deserve specific mention because they catch cloud teams.

**Multi-factor authentication for all access into the cardholder data environment**, not merely for administrators and not merely for remote access. This is broader than most teams assume.

**Client-side script integrity.** Requirements 6.4.3 and 11.6.1 require managing and monitoring the scripts loaded on payment pages, and detecting unauthorised changes to page headers and content. This exists because of a specific and highly successful attack: injecting a malicious script into a checkout page so it copies card details as the customer types, before any encryption applies. Serving your payment form from a provider does not by itself protect you, because a compromised script on your own page can replace the form or read the keystrokes. The practical controls are subresource integrity, a content security policy restricting script sources, and monitoring for changes.

## Outsourcing Moves Responsibility, It Does Not Remove It

A retailer using a hosted payment page has meaningfully reduced its obligations and has not eliminated them.

It remains responsible for the integrity of the page that loads the payment form, which is the script attack above. It must manage its provider relationships, obtain their attestation of compliance annually, and maintain a documented matrix of which requirements each party covers. And its remaining systems still hold order records, addresses, and tokens, which carry obligations of their own.

The general lesson applies well beyond payments and repeats the shared responsibility theme running through this entire course: outsourcing a function transfers the work, not the accountability.

## Using Cloud Tooling to Carry the Evidence

Every major provider ships a PCI-aligned control set that continuously evaluates your environment, which is the "control and evidence are the same object" principle from the frameworks lesson.

On AWS, enable the PCI DSS security standard in Security Hub, which evaluates dozens of checks against your accounts continuously, and pair it with an AWS Config conformance pack for the operational rules. On Azure, assign the PCI DSS regulatory compliance initiative in Microsoft Defender for Cloud at the management group containing the cardholder data environment. On Google Cloud, use Security Command Center posture management with the PCI DSS posture template.

```bash
# AWS: switch on continuous PCI DSS evaluation for this account and region
aws securityhub batch-enable-standards \
  --standards-subscription-requests \
  StandardsArn="arn:aws:securityhub:ap-south-1::standards/pci-dss/v/3.2.1"

# The evidence: current failing checks, exportable for the assessor
aws securityhub get-findings \
  --filters '{"ComplianceStatus":[{"Value":"FAILED","Comparison":"EQUALS"}]}' \
  --query 'Findings[].{Control:Title,Resource:Resources[0].Id}'
```

The provider's own attestation of compliance is downloaded from AWS Artifact, the Azure Service Trust Portal, or the Google Cloud Compliance Reports Manager, and it covers the infrastructure layers you inherit. As the frameworks lesson warned, it covers named services in named regions, and it says nothing about your configuration.

## The Cycle, Not the Certificate

PCI DSS compliance is a state you must hold continuously, and validation is an annual confirmation of that state rather than something you achieve once.

That distinction has consequences engineers feel. Quarterly external scans by an Approved Scanning Vendor must be **passing** scans, so a scan that finds a high-severity issue must be remediated and rescanned within the quarter. Annual penetration testing must be repeated after any significant change, not only on the anniversary. Segmentation testing must confirm the isolation still holds after a year of network changes. Access reviews, log reviews, and policy reviews all carry stated frequencies.

The practical implication is that the assessment window is a poor time to discover any of this. Organisations that pass comfortably run their own evidence collection on the cadence the standard requires, so the assessor is shown twelve months of quarterly scan results rather than one scan run last week.

There is also a specific trap around change. A merchant validated under SAQ A for a hosted payment page, who later adds telephone ordering or a mobile app that captures card details directly, has silently moved to SAQ D. The engineering change was small; the compliance consequence was enormous. **Any change touching the payment flow should trigger a scoping review before it ships**, and that review is the cheapest control in this entire lesson.

## Your Turn

Take an e-commerce flow, either one you have built or one you can reason about as a customer, and draw the path a card number takes from the moment it is typed to the moment payment is confirmed.

Mark every system it passes through or is stored in. Then mark the systems that merely connect to those. Together, those are your scope, and writing it out usually produces a larger number than expected.

Now redesign for minimum scope. For each system on your list, ask what it actually needs: the full number, the last four digits, a token, or nothing at all. Most need a token or less. Refunds need a token. Analytics needs a token. The confirmation email needs four digits. Then check your redesign against the Indian rules: would it satisfy card-on-file tokenisation, and where would the transaction data physically sit?

Next, examine your own checkout page as an attacker would. List every third-party script it loads: analytics, chat widgets, session replay, advertising tags, A/B testing. Each one runs with full access to the page, including the payment form. Write down which of them you would remove, and which you would pin with subresource integrity.

Finally, find the sensitive authentication data. Ask where a security code could be captured and retained without anyone intending it, thinking about call recordings, screenshots, session replay tools, form logging, and error reports. That question has uncovered serious findings in a great many organisations that believed they held no card data at all, and the next lesson turns from specific regimes to the governance structure that keeps all of them coherent.
