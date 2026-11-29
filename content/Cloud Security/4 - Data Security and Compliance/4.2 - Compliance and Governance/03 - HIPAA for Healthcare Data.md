## Introduction

A telemedicine startup moves its clinical records into cloud services and does the obvious things well. Records are encrypted with a customer-managed key, access requires multi-factor authentication, and the database sits in a private subnet with no public endpoint, exactly as Module 3 recommended.

Then a security review asks a different question: where else does patient information appear?

The answers accumulate uncomfortably. Support agents paste patient names into ticket descriptions to explain problems. Application logs record the full request body of a failed appointment booking, including the reason for the visit. A crash reporting service captures screenshots when the mobile app fails. An engineer keeps a spreadsheet of test cases built from real records, because synthetic data did not reproduce the bug. The analytics dashboard groups appointments by diagnosis code and clinic, and in a clinic with forty patients that combination identifies a person.

None of these is the clinical database, and every one of them contains protected health information. The startup's controls were built around one system, and the data did not stay in it.

**Definition:** The `Health Insurance Portability and Accountability Act` establishes United States requirements for protecting `protected health information`, meaning individually identifiable health information created, received, maintained, or transmitted by a covered entity or its business associate. In electronic form it is `ePHI`, which is what a cloud engineer actually handles.

![Protected health information escapes a secure clinical database through tickets, logs, screenshots, test spreadsheets, and analytics events](./images/03_intro_phi_workflow_spread.png)

## Who Is Covered, and Why That Includes You

HIPAA applies to **covered entities**, which are health plans, healthcare clearinghouses, and healthcare providers who transmit health information electronically. It extends to **business associates**, meaning anyone performing a function on behalf of a covered entity that involves PHI.

The chain matters more than the definition, because it is how the obligation reaches an engineer sitting in Pune or Hyderabad. A hospital in Ohio is a covered entity. The Indian software company building its telehealth platform is a business associate. That company's cloud provider is a subcontractor business associate. So is its crash reporting vendor, its ticketing platform, and its log aggregation service, whether or not anyone intended them to receive patient data.

Geography exempts nobody. Since the 2013 Omnibus Rule, business associates are directly liable to the Office for Civil Rights, and enforcement has reached vendors and subcontractors rather than stopping at the hospital.

The instrument that makes the chain concrete is the **business associate agreement**, a contract required by law before PHI is shared. It defines permitted uses, requires safeguards, obliges the associate to report breaches, extends equivalent terms to subcontractors, and requires return or destruction of PHI when the relationship ends.

Two failures recur, and both are present in the startup above.

The first is PHI flowing through a service with no BAA covering it. The ticketing platform and the crash reporting service almost certainly have no agreement in place, because nobody expected them to receive patient data. That is not a paperwork problem; it is an impermissible disclosure that has been happening daily.

The second is assuming a provider-wide BAA covers everything the provider sells. It does not.

## The Cloud BAA, and the Eligible Services List

This is where the abstract obligation becomes a checkable engineering task, and it is worth knowing exactly where to look on each platform.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">AWS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Azure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Google Cloud</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where is the BAA accepted?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">AWS Artifact, as the Business Associate Addendum</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Service Trust Portal, within the Data Protection Addendum</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Requested and accepted in the Cloud or Workspace admin console</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which services may hold PHI?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The published HIPAA Eligible Services Reference</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The in-scope services list in the compliance offering</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The list of HIPAA-covered products</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is eligibility conditional?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes; all PHI must be encrypted at rest and in transit</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes; configuration guidance applies per service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes; covered products must be configured as documented</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does it cover every region?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Check the list; scope is region-qualified</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Check the list; scope is region-qualified</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Check the list; scope is region-qualified</td>
    </tr>
  </tbody>
</table>

The third row is the one that surprises people. On AWS, a service being on the eligible list is a conditional permission rather than a blanket approval: the addendum requires that PHI be encrypted at rest and in transit, so using an eligible service with encryption switched off puts you outside the agreement even though the service name appears on the list.

The practical habit to build into a team is one sentence long: **before any new service touches patient data, check it against the current eligible list and record the check.** That record is itself audit evidence, and it takes two minutes.

## Making the List Enforceable

A document nobody rereads is not a control, which is the recurring lesson of this course. The mechanism that turns the eligible services list into something real is the organisation-level guardrail from the IAM lesson in Module 2.

Put PHI workloads in dedicated accounts, and attach a service control policy that permits only the services you have verified.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "AllowOnlyVerifiedHipaaEligibleServices",
    "Effect": "Deny",
    "NotAction": [
      "s3:*", "rds:*", "kms:*", "logs:*", "cloudtrail:*",
      "ec2:*", "elasticloadbalancing:*", "sts:*", "iam:*"
    ],
    "Resource": "*"
  }]
}
```

An engineer in that account cannot adopt a new service for PHI without a deliberate change to the policy, which is exactly the review step that was missing. The equivalents are Azure Policy with an allowed-resource-types initiative assigned at a management group, and Google Cloud's organisation policy service with a resource types constraint on the folder holding clinical projects.

This is also the answer to the drift problem. Teams check the list at project start and adopt three new services in the following year, by which time the person who read the list has moved on. A guardrail persists after the knowledge leaves.

## Three Safeguards, and the Rule That Cuts Across Them

The Security Rule organises requirements into categories, and reading them as an engineer means translating each into something you can implement and evidence.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Safeguard</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it covers</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cloud implementation</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Evidence an auditor accepts</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Administrative</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Risk analysis, workforce training, sanctions, access management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Documented risk assessment, joiner and leaver process, annual training</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assessment document, training records, access review exports</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Physical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Facility access, workstation and device controls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Inherited from the provider for infrastructure; device management for staff</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider attestation from Artifact or the Trust Portal, endpoint console</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Technical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Access control, audit controls, integrity, transmission security</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unique identities, KMS keys, TLS on every hop, immutable audit logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IAM and key policies, CloudTrail configuration, log retention settings</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Contingency</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Backup, disaster recovery, emergency mode operation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tested restores, documented RPO and RTO, break-glass procedure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Restore test results, recovery exercise report</td>
    </tr>
  </tbody>
</table>

Three rows of that table are things this course has already built. The technical safeguards are Modules 2 and 3 in their entirety. The contingency safeguard is the backup lesson from Unit 4.1, including the emergency access procedure, which is the break-glass account designed in Module 2. The physical safeguard is inherited, which is the shared responsibility model doing exactly what Module 1 described.

Cutting across all of them is the **minimum necessary** standard: use or disclose only the least PHI required for the purpose. This is least privilege stated in health-data terms, and it applies to fields as well as to records. A billing system needs the procedure code and the amount, not the clinical notes. A support agent needs enough to identify an account, rarely the diagnosis.

Minimum necessary is what the startup's support workflow violates, and the fix is architectural rather than behavioural. If the ticket form has no free-text field where agents paste patient details, agents cannot paste patient details there. Column-level permissions and database views from the database security lesson implement the same idea one layer down.

## Audit Controls, and the Question Only the Application Can Answer

Audit controls are a required implementation specification, not an addressable one, and the requirement is more demanding than teams expect. A compliance officer will eventually ask: for this patient, who has viewed the record in the last ninety days?

Infrastructure logging alone cannot answer it. CloudTrail management events record that someone called the database API. They do not record which patient was on the screen, because from the platform's perspective the application queried a table.

Three layers are needed together.

**Control plane.** CloudTrail, Azure Activity Log, or Cloud Audit Logs record configuration changes: who altered a key policy, who changed a security group, who disabled logging.

**Data plane.** These are the logs that are off by default because of cost and volume, and they are the ones that matter after an incident. On AWS this means enabling CloudTrail data events for the S3 buckets holding clinical documents and enabling database audit logging.

```bash
# Record every object-level read of the clinical document bucket
aws cloudtrail put-event-selectors --trail-name phi-trail \
  --advanced-event-selectors '[{
    "Name": "ClinicalDocumentReads",
    "FieldSelectors": [
      {"Field": "eventCategory", "Equals": ["Data"]},
      {"Field": "resources.type", "Equals": ["AWS::S3::Object"]},
      {"Field": "resources.ARN", "StartsWith":
        ["arn:aws:s3:::clinical-documents/"]}
    ]
  }]'
```

**Application.** The clinician identity, the patient identifier, the timestamp, and ideally the care relationship that justified the access. Only the application knows these, so only the application can write them.

That third layer is the one that catches the threat the requirement exists for, which is not an external attacker but an authorised employee looking up a neighbour, a colleague, or a celebrity. Encryption does not stop it. Access control barely narrows it, because the person is permitted to see patients. What detects it is a log of record access reviewed against whether that clinician was involved in that patient's care, and organisations that log without reviewing satisfy the letter of the rule while missing its purpose entirely.

Logs must also be written where the application's own credentials cannot alter them, in a separate account, ideally with object lock, exactly as the backup lesson argued.

## Three Rules, Not One

People say HIPAA as though it were a single requirement. It is three, and they impose different obligations.

The **Privacy Rule** governs uses and disclosures: who may see PHI and for what purpose. It permits use for treatment, payment, and healthcare operations without individual authorisation, requires authorisation for most other purposes including marketing, and grants individuals rights to access and amend their records.

The **Security Rule** governs electronic PHI specifically, and it is the one engineers implement.

The **Breach Notification Rule** governs what happens after an impermissible disclosure.

The distinction has a practical edge. A system can satisfy the Security Rule completely, with strong encryption and tight access control, and still violate the Privacy Rule when a permitted user accesses records for an impermissible purpose. The neighbour lookup is a Privacy Rule violation committed through a perfectly functioning Security Rule implementation.

A second practical point: several safeguards are described as `addressable` rather than `required`. Addressable does not mean optional. It means you implement it, or you document why it is not reasonable and appropriate for your environment and implement an equivalent alternative. Encryption at rest is formally addressable in the rule and required in practice by every cloud BAA, and treating addressable as optional without the written analysis is among the most common findings in assessments.

## De-identification Is the Most Useful Tool Available

The highest-leverage move in HIPAA work is to stop data being PHI at all, because de-identified information falls outside the rule entirely. There are two recognised routes.

**Safe Harbor** removes eighteen specified identifiers, including names, geographic subdivisions smaller than a state, all date elements more precise than a year for dates related to an individual, ages over 89, telephone numbers, email addresses, medical record and account numbers, device identifiers, biometric identifiers, and full-face photographs. Remove all eighteen, with no actual knowledge that the remainder could identify someone, and the data is de-identified. It is mechanical, checkable, and blunt: removing precise dates destroys most longitudinal analysis.

**Expert Determination** has a qualified statistician certify that the risk of re-identification is very small, using documented methods. It preserves far more analytical value, and it requires an expert and a written determination that you keep.

The startup's analytics dashboard is the instructive case. It holds no names, so the team assumed it was safe. But diagnosis plus clinic plus appointment date in a small clinic identifies an individual, which is exactly why Safe Harbor restricts both dates and small geographies. **De-identification is a property of the whole dataset, not of each field examined alone.**

The engineering support for this exists on every platform. AWS Comprehend Medical can detect and redact PHI entities in free text, Azure Health Data Services offers de-identification for FHIR data, and Google Cloud Sensitive Data Protection can inspect and transform records using configurable de-identification rules, including date shifting that preserves intervals while destroying actual dates. Date shifting is worth knowing specifically, because it is often the compromise that keeps an analytics use case alive.

![A health-data engineer compares HIPAA Safe Harbor with Expert Determination and evaluates re-identification risk across the whole dataset](./images/03_concept_hipaa_deidentification_routes.png)

## Breach Notification Has Its Own Rules

An impermissible use or disclosure of PHI is **presumed** to be a breach unless a documented four-factor risk assessment shows a low probability of compromise, considering the nature of the data, who received it, whether it was actually viewed, and the extent of mitigation. The burden of proof sits with you, which again depends on the quality of your access logging.

Notification obligations scale with size. Affected individuals must be notified without unreasonable delay and no later than sixty days. Breaches affecting 500 or more individuals in a state or jurisdiction require notification to the Secretary of Health and Human Services and to prominent media outlets, and they appear on a public list. Smaller breaches are logged and reported annually.

Two consequences shape engineering decisions.

Encryption to the standards in guidance renders PHI `secured`, and exposure of secured PHI without the keys generally removes the notification obligation entirely. This is a rare case where a technical control directly eliminates a legal one, and it is the strongest available argument for customer-managed keys with tight policies on every store, including the ones the startup forgot.

And as a business associate you notify the covered entity, generally within sixty days, after which they notify individuals. Your BAA will usually shorten that contractually to a handful of days, which is another instance of the contractual obligations from the frameworks lesson being stricter than the law.

## Cloud-Specific Pitfalls

Four issues arise repeatedly, and none is obvious from reading the rule.

**Service eligibility drift**, addressed above by the guardrail rather than by a document.

**Shared responsibility misreading.** A managed database encrypts at rest by default, which satisfies part of a technical safeguard and none of the access control requirement. The provider secures the service; you configure who may query it. Auditors are unimpressed by the argument that the platform is certified, for the reason the frameworks lesson gave.

**Development and test copies.** Using production records to reproduce a bug is the single most common HIPAA finding in engineering organisations, and the environment holding the copy invariably has weaker access control, no audit logging, and more people with access. This is the staging database from the Unit 4.1 database lesson, wearing a regulatory penalty.

**PHI in logs.** The startup's application logs and crash reports turned two vendors into unintended business associates. The fix is to log an opaque internal reference instead of a patient identifier, and to scrub at the logging library rather than trusting every developer to remember. This single change removes whole vendors from HIPAA scope, which is the cheapest compliance work available.

![HIPAA cloud safeguards run from PHI discovery and eligible services through minimum necessary access, audit, and incident response](./images/03_concept_hipaa_cloud_safeguards.png)

## Your Turn

Take any application that handles sensitive personal information, whether or not it is healthcare, and list every place a record could end up outside the primary database.

Work through the startup's list as prompts: support tickets, application logs, error and crash reporting, analytics, test data, exports, email notifications, and screenshots. For each, write whether sensitive fields actually reach it today. Most teams find at least three they had not considered, and logs are almost always one of them.

Next, answer the compliance officer's question for your own system. Write down exactly which log would show that a specific user viewed a specific record on a specific day, and whether it exists today. Confirm to yourself that the answer has to come from the application rather than from the infrastructure, and note which team would have to build it.

Then take your analytics or reporting dataset and try to re-identify one individual using only the fields it contains, combined with anything a reasonable outsider would know. If two or three attributes narrow it to one person, the dataset is not de-identified regardless of whether names were removed.

Finally, list every third-party service that receives any of this data and check whether a contract covering it exists. The gap between the services you use and the services you have agreements for is the same gap the telemedicine startup found, and closing it is usually a procurement task rather than an engineering one, which is precisely why nobody notices it is open.
