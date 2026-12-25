## Introduction

A twenty-person software company sells to enterprises, and compliance has quietly become a full-time job for people who were hired to build things.

One customer sends a 180-question security questionnaire. Another will not sign without a SOC 2 report. A third, based in Germany, demands data processing terms and an answer about where backups are stored. The company's own board has asked about ISO 27001 because a competitor has it. Meanwhile an insurer wants evidence of access reviews before renewing a cyber policy.

The engineering lead does the obvious thing and treats each as a separate project. Four spreadsheets, four owners, four sets of screenshots. Then someone notices that all four are asking, in different vocabulary, whether people who leave the company lose their access promptly. One control. One piece of evidence. Four projects doing it independently, and producing four slightly different answers.

**Definition:** A `compliance framework` organises requirements and controls used to manage risk and to demonstrate to an outside party that obligations are being met. It is a way of structuring and evidencing work, not a description of what makes a system secure.

![A small company replaces four duplicate evidence exercises with one owned control and one reusable evidence stream](./images/01_intro_one_control_many_obligations.png)

## Four Kinds of Obligation, Which Behave Differently

The word compliance covers four distinct things, and knowing which one you are facing tells you who can grant an exception and what happens if you fail.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Type</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where it comes from</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Examples</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Consequence of failing</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical evidence</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Regulation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Law, enforced by an authority</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">GDPR, HIPAA, India's DPDP Act</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fines, enforcement action, criminal liability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Processing records, assessments</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Standard</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An industry body, often certifiable</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">ISO 27001, PCI DSS</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Loss of certification or ability to process cards</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Audit report, control test results</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Framework</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A voluntary structure for managing risk</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">NIST CSF, CIS Controls, CSA CCM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">None directly; it is a tool</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Policies, risk register, maturity rating</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Contract</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A commitment you signed to a customer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security addendum, SLA, DPA</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Breach of contract, lost renewal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Service reports, attestations</td>
    </tr>
  </tbody>
</table>

The distinction matters practically. You cannot negotiate with GDPR, but you can negotiate a contractual clause. You can choose not to adopt NIST CSF; you cannot choose to ignore PCI DSS and keep accepting cards. When a requirement lands on your desk, identifying its type is the first move, because it determines whether the correct response is engineering, legal, or a conversation with a customer.

The fourth row is the one engineers underestimate most. Contractual commitments are frequently stricter than any law: an enterprise customer may require ninety-day log retention, encryption with customer-managed keys, notification of a breach within twenty-four hours, and annual penetration testing, none of which any regulator demands of a small software company. These clauses are signed by a sales team and inherited by an engineering team that was not in the room. Reading your own customer contracts is one of the more surprising afternoons in a security engineer's year.

## What an Indian Company Is Actually Subject To

Students working in India face a specific combination that is worth listing explicitly, because most course material assumes an American or European reader.

The **Digital Personal Data Protection Act 2023** governs personal data, with the controller called a Data Fiduciary and the individual a Data Principal. **CERT-In's 2022 directions** require reporting specified cyber incidents within six hours of noticing them, synchronising clocks to Indian time sources, and retaining logs within Indian jurisdiction for 180 days. That six-hour clock is considerably tighter than GDPR's seventy-two hours and applies whether or not personal data was involved.

Sector rules sit on top. The **RBI** requires payment system data to be stored in India and mandates card-on-file tokenisation. **SEBI** and **IRDAI** impose their own cloud and cybersecurity frameworks on regulated entities. For government work, **MeitY empanelment** determines which cloud service providers may be used at all.

An Indian company selling to Europe and America therefore carries its own regulator's requirements plus its customers' expectations, which is precisely the four-projects problem in the introduction, made worse by jurisdiction.

## Compliance Is Not Security, and the Gap Runs Both Ways

This is the most important idea in the lesson and the one most often stated as a slogan without being examined.

**Compliant and insecure** is common. A framework specifies a minimum, assessed at a point in time, against a defined scope. A company can pass an audit in March with a control that stopped working in April, or pass entirely because the vulnerable system was declared out of scope. Several of the largest breaches of the last decade happened at organisations holding current certifications, and the certifications were not fraudulent. They were narrow, and they were old.

**Secure and non-compliant** is equally real, and it is where engineers usually find themselves. A team may have excellent access control enforced by policy-as-code, and still fail an audit because nobody wrote down the policy, assigned it an owner, or kept records showing it operated all year. The control works; the evidence does not exist. Auditors cannot assess what you have not recorded, which feels like bureaucracy and is actually the only method available to an outsider.

The productive attitude sits between cynicism and box-ticking. Treat a framework as a **governed minimum baseline**: a floor that stops things being forgotten, imposed by someone outside your team, that you should exceed wherever the risk justifies it.

## Do the Work Once and Map It Many Times

The company's four-projects problem has a standard solution, and adopting it early saves years.

Build **one internal control set** describing what your organisation actually does, in your own vocabulary. Then map each framework's requirements onto those controls. This mapping is called a crosswalk, and it is the difference between compliance costing a fixed amount and compliance costing a multiple of the number of frameworks you hold.

Take a single control you already understand from Module 2, enforcing multi-factor authentication on administrative accounts, and see where it lands.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Framework</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where the same control appears</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">ISO/IEC 27001:2022</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A.5.17 Authentication information, A.8.5 Secure authentication</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SOC 2</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CC6.1, logical access security measures</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">NIST SP 800-53</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IA-2, identification and authentication</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">PCI DSS v4.0</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Requirements 8.4 and 8.5</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CSA Cloud Controls Matrix</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IAM-14</td>
    </tr>
  </tbody>
</table>

The same applies to the access review control that appeared four times in the introduction. ISO 27001 addresses it under review of user access rights, SOC 2 under the logical access criteria, PCI DSS under restricting access by business need to know, and the customer's contract in a clause requiring timely removal of departed personnel.

One control satisfies all four. One evidence artefact, a quarterly export showing every account, its owner, the reviewer, and the date, serves all four auditors. **The second framework should cost far less than the first**, and if it does not, you are running parallel projects rather than a control set.

Published crosswalks exist and are worth using rather than building from scratch. The Cloud Security Alliance's Cloud Controls Matrix and the Secure Controls Framework both map common frameworks against each other, and the CSA's STAR registry records what the major providers have already certified.

![Obligations map into a common control library, continuous evidence factory, and reusable compliance matrix](./images/01_concept_common_control_library.png)

## What You Inherit, and What Remains Yours

Cloud changes compliance in one specific way that generates constant confusion. You inherit a large number of controls from your provider, and you inherit none of the responsibility for how you use the service.

The providers hold certifications covering physical security, hardware, hypervisors, and the operation of their infrastructure. You cannot audit their data centres, and you do not need to; you reference their attestation reports and cite them as inherited controls in your own audit. Every provider has a specific place where those reports live, and knowing the three names saves an afternoon.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Need</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">AWS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Azure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Google Cloud</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Download the provider's audit reports</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">AWS Artifact</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Service Trust Portal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Compliance Reports Manager</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Continuously test config against a standard</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Hub standards, Config conformance packs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Defender for Cloud regulatory compliance, Azure Policy initiatives</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Command Center posture management</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Collect and organise your own evidence</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">AWS Audit Manager</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Microsoft Purview Compliance Manager</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Audit Manager</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Constrain regions and support access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Service control policies, Control Tower controls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Azure Policy, EU Data Boundary</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assured Workloads, Organization Policy Service</td>
    </tr>
  </tbody>
</table>

What does not transfer is everything above that line. A misconfigured storage bucket in a certified data centre is your finding. The provider's ISO certificate does not make your account ISO certified, and an auditor will not accept it as though it did.

Two practical points follow. Check that the specific service you use is in scope for the certification you are relying on, because providers certify services individually and newer ones frequently lag. And check the region, since scope is often regional. Both facts are published, both are routinely assumed rather than verified, and both surface awkwardly during an audit.

![A compliance lead separates inherited provider controls and attestations from the identity, configuration, data, scope, and evidence responsibilities that remain with the customer](./images/01_concept_inherited_customer_controls.png)

## Scope Decides the Size of the Problem

The single most effective compliance activity is not implementing controls. It is reducing what the controls have to cover.

Scope is the set of systems, data, people, and processes a requirement applies to. It is determined by where the regulated data flows, which makes it a design decision rather than an administrative one. A payment environment isolated in its own account, reachable only through a tokenisation service, may bring a handful of systems into PCI scope. The same business with card data flowing freely through shared services may bring in two hundred, which is exactly the retailer you will meet two lessons from now.

This is why data-flow discovery precedes control implementation. You cannot scope what you have not mapped, and the classification and discovery work from Unit 4.1 is the input. Teams that skip it end up applying strict controls broadly, which is expensive, or narrowly and incorrectly, which fails.

## Evidence Is the Deliverable

An auditor assesses two separate things, and the difference explains most audit findings.

**Design effectiveness** asks whether the control, as described, would achieve its objective. **Operating effectiveness** asks whether it actually did, throughout the period. A control can pass the first and fail the second, and this is exactly what a SOC 2 Type II report examines and a Type I does not: Type I is a snapshot of design at a date, Type II tests operation across a period, usually six to twelve months. Customers who know the difference ask for Type II.

Good evidence in a cloud environment is generated rather than assembled. A screenshot is a claim about one moment, taken by an interested party. A scheduled export from the provider's API, written to an append-only store with a timestamp, is a record.

The practical form of this is that the control and the evidence become the same object. Rather than promising that public storage buckets are prohibited, deploy the rule and let the platform keep its own compliance history.

```bash
# The control: a managed rule that continuously flags public buckets
aws configservice put-config-rule --config-rule '{
  "ConfigRuleName": "s3-bucket-public-read-prohibited",
  "Source": {
    "Owner": "AWS",
    "SourceIdentifier": "S3_BUCKET_PUBLIC_READ_PROHIBITED"
  }
}'

# The evidence: what an auditor asks for, produced by query rather than screenshot
aws configservice get-compliance-details-by-config-rule \
  --config-rule-name s3-bucket-public-read-prohibited \
  --compliance-types NON_COMPLIANT
```

The Azure equivalent is assigning a built-in regulatory compliance initiative, such as the ISO 27001 or PCI DSS initiative, to a management group and reading the compliance history in Defender for Cloud. On Google Cloud it is a posture in Security Command Center with organisation policy constraints beneath it.

Building evidence collection into automation is the single highest-return investment in this area, because it converts audit preparation from a six-week scramble into a query.

## The Frameworks You Will Actually Meet

Five names cover most of what a cloud engineer encounters, and knowing what each is for prevents the category error of treating them as interchangeable.

**SOC 2** is an attestation report produced by an accounting firm against the Trust Services Criteria, of which Security is mandatory and Availability, Confidentiality, Processing Integrity, and Privacy are optional. It is the report enterprise customers in North America ask for. Its distinguishing feature is that you define your own controls and the auditor tests whether they operate as described, which makes the scope statement at the front of the report the most important page in it. It is shared under a non-disclosure agreement rather than displayed.

**ISO/IEC 27001** certifies an information security management system rather than a set of controls. The emphasis is on the management process: risk assessment, a Statement of Applicability explaining which of the 93 Annex A controls apply and why, internal audit, and management review. Certification runs three years with annual surveillance audits. It is the certification most requested outside North America, and it is a certificate rather than a report, so customers see a one-page confirmation instead of the detail.

**NIST Cybersecurity Framework** is a voluntary structure organised around six functions: Govern, Identify, Protect, Detect, Respond, and Recover. Nobody certifies you against it. Its value is as a common language for describing maturity and for organising a programme, and it maps cleanly onto the modules of this course.

**CIS Controls and CIS Benchmarks** are prescriptive. The Benchmarks give specific configuration settings per platform, and every cloud posture management tool ships with them built in, which makes them the fastest route from nothing to a defensible baseline.

**Cloud Security Alliance CCM and CAIQ** are cloud-specific. The Cloud Controls Matrix maps controls across other frameworks, and the Consensus Assessments Initiative Questionnaire is a standard question set many customers send instead of writing their own, which means filling it once answers a great many 180-question spreadsheets.

A sensible sequence for a company that has none of these: adopt CIS Benchmarks for a technical baseline, structure the programme with NIST CSF, then pursue SOC 2 or ISO 27001 when a customer requires it, mapping both onto the control set you already built.

## Your Turn

Take a system you know and pick one specific security control it has, such as multi-factor authentication for administrators, or encryption of stored data.

Write down which of the four obligation types would ask for that control and in what words each would ask. You will usually find three or four asking for the same thing differently, which is the crosswalk insight arriving from your own example rather than from a table.

Then answer the auditor's two questions about it. For design: what is the control, who owns it, and where is it written down? For operation: what evidence proves it worked continuously for the last six months, and could you produce that evidence today without asking anyone for a screenshot?

Most people find the design answer easy and the operating answer uncomfortable, and the gap between them is precisely what an audit measures. Name one change that would make the evidence generate itself, then estimate how long it would take. It is usually a day, and it is usually the reason compliance later costs weeks.

Finally, find the obligation nobody has told the engineers about. Ask which security commitments your organisation has made in customer contracts, and whether the team responsible for meeting them has read the clause. If the answer is no, you have located the most common source of compliance surprises, and it is sitting in a signed document rather than in any framework.
