## Introduction

A bank's security team runs a report on its document management system and finds that ninety-four percent of all documents are marked Confidential.

The canteen menu is Confidential. The office parking policy is Confidential. A slide deck of quarterly results, which anyone can download from the bank's own public website, is Confidential. So, correctly, are the customer account statements sitting three folders away.

The result is entirely predictable, and it is the reason this lesson exists. Staff have learned that the label means nothing, so they ignore it. When a genuinely sensitive file needs careful handling, the label on it is the same one that sits on the parking policy, and nobody treats it differently. The scheme has not made the bank safer. It has produced a large quantity of metadata that everybody has been trained to disregard.

The failure is not that people classified carelessly. It is that the scheme gave them no reason to choose anything else. Confidential was the safe answer, nobody was ever criticised for choosing it, and it cost the person applying it nothing. A classification scheme that is free to over-apply will always be over-applied, and that is the central practical problem in **data classification and labeling**.

**Definition:** `Data classification` assigns information to a category based on the harm its exposure, alteration, or loss would cause. `Labeling` attaches that category to the data or the resource as machine-readable metadata, so that automated controls can act on it without a human deciding each time.

![A bank replaces ninety-four-percent Confidential label fatigue with four actionable classification levels](./images/01_intro_classification_label_fatigue.png)

## Why Classify at All

Classification is not paperwork. It is the mechanism that lets you spend unequal effort on unequal things.

Every organisation has finite security budget and finite attention, a point the risk management lesson in Module 1 made concrete. Applying the strongest available controls to everything is impossible, and applying the weakest to everything is negligent. Classification is how you decide which data gets a customer-managed key with a per-service key policy, and which data merely needs to not be lost.

It also answers questions that arrive without warning and must be answered quickly.

- Which systems are in scope for this audit?
- We are moving this workload to another region; may this data go?
- An engineer needs production data for testing; which fields must be removed first?
- Ransomware has encrypted four systems; which do we restore first?

An organisation with a working scheme answers all four in minutes. One without it convenes a meeting, and it answers the last question during an incident, badly.

## Four Levels, and Not More

Almost every workable scheme has three or four levels. Schemes with seven exist, mostly in documents, because nobody can reliably distinguish level four from level five under time pressure.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Level</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Test to apply</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example at the bank</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Handling that follows</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Public</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Already published, or would cause no harm if it were</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Quarterly results, branch addresses</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Protect integrity and availability, not confidentiality</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Internal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unhelpful or embarrassing if public, but not harmful</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Parking policy, team structure, canteen menu</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Staff access only; no special encryption or monitoring</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidential</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Real harm to a person or the business if exposed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customer statements, salary data, unreleased strategy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Need-to-know access, encryption, access logging</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Restricted</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Severe or regulated harm; reportable if exposed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Card numbers, identity documents, encryption keys</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Isolation, customer-managed keys, tokenisation, alerting on access</td>
    </tr>
  </tbody>
</table>

Two design rules keep such a scheme honest.

**Define levels by consequence, never by department.** "Finance data is Confidential" is not a definition, because the finance team also holds the canteen invoices. "Data whose exposure would harm an identifiable person" is a definition, and two people applying it will usually agree.

**Give each level a handling rule that visibly differs.** If Confidential and Restricted lead to identical controls, you have three levels with four names, and the spare name is a place for arguments to happen. The fourth column is what makes the first column mean anything.

## Why Over-Classification Is the Common Failure

The bank's ninety-four percent is worth analysing, because the same mechanism will operate in any organisation you join.

Choosing a higher label is always the psychologically safe choice for the individual. Nobody has ever been reprimanded for marking a menu Confidential. Somebody could plausibly be reprimanded for marking a customer list Internal. Faced with an asymmetric penalty and no cost for over-marking, every rational person marks up.

The costs are real, and they land on the organisation rather than the individual, which is exactly why they are invisible at the moment of the decision.

Controls become unaffordable, because applying restricted-tier protection everywhere means paying for it everywhere. Staff route around the controls, using personal email or a consumer file-sharing service, because the approved path is painful for material that plainly does not need it. And most damagingly, the label stops carrying information, so an automated control keyed to the label cannot tell the statement from the menu.

Three remedies work.

**Make the default Internal, not Confidential.** Defaults decide outcomes far more reliably than policy documents do.

**Make higher levels cost the person choosing something visible.** If Restricted means the item cannot be shared outside a small group and must be reviewed annually by a named owner, people apply it where it belongs.

**Sample and challenge.** A quarterly review that pulls twenty random Confidential items and asks the owner to justify the level does more for accuracy than any amount of training.

![Machine-readable labels drive access, encryption, sharing, retention, and recovery controls across four sensitivity levels](./images/01_concept_classification_controls.png)

## Labels Must Drive Something

A classification that lives in a spreadsheet is a description. A label attached to the resource is a control input, and in cloud environments the mechanism is usually the humble tag.

Tagging a bucket, a database, a disk, or a whole account with `classification=restricted` makes several things possible at once, and each has appeared earlier in this course.

An organisation-level guardrail can deny public access for any resource carrying that tag, using the mechanism from the IAM lesson. Attribute-based access control can permit access only to principals whose own attributes match. An encryption policy can require a customer-managed key. A monitoring rule can alert on unusual read volume for those resources alone, which keeps the alert count survivable. A backup policy can apply longer retention. A cost report can tell you what protecting your most sensitive data actually costs.

None of this works if tagging is optional, which is why mature environments enforce it: a resource created without a classification tag is either refused at creation or flagged within minutes. Enforcement at creation is far cheaper than a discovery exercise two years later.

## Finding What You Already Have

Everything above assumes you know what you hold. For a new system you classify at design time. For an organisation that has existed for a while, the data came first and the scheme came second.

Automated `data discovery` closes the gap. Services such as Macie, Purview, and Sensitive Data Protection scan storage and databases, identify patterns resembling identity numbers, card numbers, health information, or credentials, and report where they found them.

The first run is reliably uncomfortable, and it is worth knowing the shape of what it finds so that you are not surprised. Card numbers in application logs. A spreadsheet of customer contact details from a marketing campaign four years ago. A database backup in somebody's personal folder. Identity documents in the support ticketing system, uploaded by customers who were asked for proof of address. Copies of production data in three development environments.

Two lessons follow. The unglamorous first action after a discovery run is usually deletion rather than protection, because much of what turns up should not exist at all, and deleted data needs no controls. And discovery is a scheduled control rather than a project, because new copies appear continuously.

## The Copies Problem

A theme from earlier modules returns here in its sharpest form. Classification applies to information, not to a location, so the label must travel with every copy.

A customer record classified Restricted in the primary database is still Restricted when it is replicated to a reporting store, extracted to a warehouse, sampled into a training set, written into an application log, emailed as a spreadsheet, and included in last night's backup.

Labels do not travel by themselves, and organisations that handle this well do two specific things. They classify the pipeline rather than only the store, so any system receiving data from a Restricted source inherits that level unless it can show the data was tokenised or aggregated on the way. And they treat de-identification as the only legitimate way to downgrade, which gives teams a constructive path: if you want the analytics environment to be Internal rather than Restricted, remove the identifiers before the data arrives.

That second point is the most useful thing classification does for an engineer. It converts a compliance conversation into a design decision, and the design decision is usually the cheaper one.

## Your Turn

Take a system you know well and list ten distinct kinds of data it holds. Be specific: not "user data" but "the user's mobile number", "the user's uploaded profile photograph", "the timestamp of the user's last login".

Assign each to one of the four levels using the consequence test, then count how many landed in the top two. If it is more than four of the ten, challenge each one by asking what specific harm would follow, to whom, and how severe it would be. Most people find two or three of their choices do not survive the question, which is the bank's problem reproduced at small scale inside your own judgement.

Now take your highest-classified item and write down every place a copy exists, including logs, backups, analytics, and any spreadsheet a colleague has made. For each copy, note whether the protection there matches the level you assigned.

Finally, pick the copy with the widest gap and answer the design question rather than the policy one: what would have to be removed or replaced for that copy to be legitimately downgraded to Internal? If your answer is a tokenised identifier or an aggregated figure, you have just found the cheapest available fix, and it is one that no amount of labelling would have produced on its own.
