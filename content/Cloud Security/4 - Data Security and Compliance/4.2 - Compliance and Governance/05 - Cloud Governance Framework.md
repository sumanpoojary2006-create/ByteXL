## Introduction

An enterprise runs an inventory of its cloud estate and finds four hundred and twelve accounts.

Nobody can name an owner for a hundred and sixty of them. Thirty-one have no cost allocation tag, so their spending appears in a single unattributed line that has grown to a fifth of the bill. Nine have root credentials with no multi-factor authentication. One, created for a proof of concept in 2022 by a contractor who left, hosts a public database containing a copy of the customer table.

Every account was created by someone with a legitimate reason. Each individual decision was defensible, and the aggregate is an estate nobody controls.

The instinct is to centralise: require approval for every account, review every change, put a team in front of the cloud. That fails predictably, because it makes the compliant path slower than the alternative, and engineers under delivery pressure route around it, which is how the contractor's account came to exist in the first place.

**Definition:** A `cloud governance framework` defines decision rights, guardrails, accountability, and evidence for using cloud services, so that the safe path is also the fastest path rather than an obstacle placed in front of it.

![A cloud estate dashboard hides ownerless accounts, missing tags, weak root protection, and an abandoned public database](./images/05_intro_unowned_cloud_estate.png)

## Governance Is About Decision Rights Before Controls

The first question is not what to enforce, it is who decides what.

A workable framework separates three kinds of decision. **Non-negotiable** decisions are made centrally and enforced technically, because the cost of getting them wrong is organisational: no public storage buckets, no root access keys, encryption for regulated data, logging to a central account nobody can turn off. **Standard with exception** decisions have a default that teams may depart from with a documented, expiring justification, such as approved regions or instance families. **Team** decisions belong entirely to the delivery team, such as which language, which framework, how to structure their code.

Making this explicit prevents the two failure modes at once. Teams stop asking permission for things that were always theirs, and the centre stops negotiating things that should never have been negotiable. Writing the list down is most of the work, and most organisations have never done it.

## Guardrails: Preventive, Detective, and Responsive

Guardrails are how policy becomes something other than a document, and they come in three kinds that work together.

**Preventive** controls make the wrong thing impossible. Service control policies at the organisation level, Azure Policy in deny mode, or Google Cloud organisation policy constraints refuse the action regardless of what permissions an individual holds. This is the strongest form available: a developer with administrator rights in their own account still cannot disable the audit trail if an organisation-level policy forbids it. Preventive controls should cover the small set of genuinely non-negotiable rules, because over-applying them makes legitimate work impossible and generates pressure to grant exceptions.

**Detective** controls find the wrong thing after it happens. AWS Config rules, Azure Policy in audit mode, and Security Command Center findings cover everything not worth preventing outright. They are cheaper, more flexible, and always late.

**Responsive** controls act automatically on what detection finds: quarantining a resource, revoking a credential, opening a ticket with an owner and a deadline. AWS Config remediation actions invoking Systems Manager documents, Azure Policy with a `DeployIfNotExists` or `Modify` effect, and Security Command Center findings triggering a Cloud Function are the three native mechanisms. Detection without response accumulates findings nobody closes, which is the state most organisations are actually in.

The design rule is to prevent what must never happen, detect what should not usually happen, and respond automatically where the correct action is unambiguous.

![Cloud governance connects decision rights, preventive guardrails, detective controls, responsive remediation, and safe self-service paths](./images/05_concept_governance_operating_model.png)

## The Same Rule, Written Three Ways

Because the vocabulary differs so much between providers, it is worth seeing one non-negotiable rule expressed on each platform. Take the rule that no storage in a regulated part of the organisation may ever be made public.

On AWS, a service control policy attached to an organisational unit denies the action for every principal in every account beneath it.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyPublicBucketPolicies",
    "Effect": "Deny",
    "Action": [
      "s3:PutBucketPublicAccessBlock",
      "s3:DeleteAccountPublicAccessBlock"
    ],
    "Resource": "*"
  }]
}
```

On Google Cloud, a single organisation policy constraint applied to a folder achieves the equivalent, and the constraint names are worth knowing because they read almost as documentation.

```bash
# Prevent public access to Cloud Storage across an entire folder
gcloud resource-manager org-policies enable-enforce \
  constraints/storage.publicAccessPrevention \
  --folder=451203987654
```

On Azure, the same intent is an Azure Policy assignment with a deny effect, applied at a management group, typically taken from the built-in policy set rather than written by hand.

Three properties are worth extracting from this comparison, because they hold on every platform. The control attaches to a **container** rather than to a resource, so anything created later inherits it, which answers the elasticity problem from Module 1. It applies **regardless of individual permissions**, which is what makes it a guardrail rather than a policy. And it is **expressed as code**, so it can be reviewed, versioned, and tested like anything else.

## The Landing Zone and the Paved Road

Two mechanisms turn governance from restriction into a service, and they are what separate frameworks that work from frameworks that are resented.

A **landing zone** is a pre-built account or subscription arriving with the baseline already applied: identity federation configured, logging enabled and forwarded to a central account, network layout in place, guardrails attached, tags required, budget alerts set. A team requesting an environment receives a compliant one in minutes without doing security work themselves.

Every provider now ships this as a product rather than a pattern you assemble. **AWS Control Tower** sets up a multi-account organisation with a log archive account, an audit account, mandatory and optional controls, and Account Factory for vending new accounts. **Azure landing zones**, from the Cloud Adoption Framework, provide a management group hierarchy with platform and application subscriptions and policy assignments already in place. **Google Cloud** offers an organisation with folders, the Organization Policy Service, and blueprint automation for project creation. Using the provider's implementation is almost always better than building your own, because the baseline is maintained as the platform changes.

A **paved road** is the supported path for building and deploying: approved pipeline templates, hardened base images, infrastructure modules with sensible defaults built once by a platform team. Teams may leave the paved road, and if they do they own the security work themselves and answer for it.

The economics matter more than the technology. **Governance succeeds when compliant is easier than non-compliant, and fails otherwise.** The enterprise's contractor account existed because the official route took three weeks and a spreadsheet, and a personal credit card took four minutes.

## Structure, Ownership, and Tags

Three practical mechanisms carry most of the operational weight.

**Account hierarchy** groups accounts so policy can be applied by group rather than individually. Production separated from non-production, regulated workloads separated from general ones, sandboxes with hard limits and automatic expiry. The hierarchy should reflect how policy differs, not how the organisation chart looks, because reorganisations happen more often than policy changes.

**Ownership** must be recorded and current, and it needs two names: a technical owner who can change the system and a business owner who can accept risk. Both should be teams rather than individuals, so that ownership survives a resignation. An account whose owner has left the company is the enterprise's hundred and sixty, and the countermeasure is a periodic attestation where a named person confirms they still own it, with an escalation path when nobody does.

**Tagging** is what makes everything else queryable. Cost allocation, classification-driven controls, backup policy, and incident routing all depend on it, and the classification lesson in Unit 4.1 showed how a `classification` tag drives encryption, access, and monitoring decisions automatically.

Tags applied by convention decay immediately, so mature environments enforce them. AWS provides tag policies in Organizations plus Config rules such as `required-tags`, Azure provides built-in policies to require a tag and to inherit it from the resource group, and Google Cloud uses labels with organisation policy enforcement. The rule to adopt is that a resource without an owner and a classification tag is refused at creation or flagged within minutes.

**Retrofitting tags across four hundred accounts is a project; requiring them at creation is a policy.** That sentence is the whole argument for doing governance early.

## Exceptions Need Expiry Dates

Every framework needs a way to say no to itself, because a rule with no exception process is a rule teams will simply break quietly.

A workable exception has five parts: what rule is being departed from, why, what compensating control applies in the meantime, who accepted the risk by name, and when it expires. The expiry is the part that is usually missing and the part that matters most. Exceptions without expiry dates become permanent, undocumented policy, and after three years nobody remembers whether the original reason still holds.

This connects directly to the risk register from Module 1. An exception is an accepted risk, and it belongs in the same register with the same fields: owner, reasoning, review date. A register of open exceptions, reviewed quarterly, is also one of the most honest security metrics available. A growing register means the standard does not fit reality, and the correct response is usually to change the standard rather than to keep granting exceptions to it.

## Measuring Whether It Works

Governance is easy to measure badly. Counting policies written or approvals granted measures activity, not outcome.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Signal</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it tells you</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where the number comes from</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Accounts with a current named owner</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether anyone would notice if this account misbehaved</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organisation API joined to the directory</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resources carrying required tags</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether your automated controls can find their targets</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Config, Azure Policy, or asset inventory</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Open exceptions and their median age</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether the standard fits reality</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The exception register</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Time from misconfiguration to correction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether detection leads to anything</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Posture tool finding timestamps</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deployments using the paved road</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether the supported path is actually attractive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pipeline telemetry</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unattributed spend as a share of the bill</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How much of the estate is invisible</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cost Explorer, Cost Management, Billing reports</td>
    </tr>
  </tbody>
</table>

The last row is worth watching precisely because it is not a security metric. Unattributed spend and unowned accounts track each other closely, and cost reporting is often the first place an ungoverned estate becomes visible to people with the authority to act. It has a second use, which the DDoS lesson in Module 3 introduced: a spend anomaly is a genuine security signal, and AWS Cost Anomaly Detection, Azure Cost Management alerts, and Google Cloud budget alerts are cheap to configure and occasionally the first indication of crypto mining in an account nobody was watching.

## Getting From Four Hundred Accounts to a Governed Estate

The framework above describes a destination. The enterprise in the opening scenario has to get there from an estate that already exists, and the sequence matters because doing it in the wrong order stalls.

**Establish visibility first.** You cannot govern an inventory you do not have. Enumerate every account, its spending, and its resources, and do it from the billing and organisation APIs rather than by asking people, because the accounts nobody remembers are precisely the ones that will not be volunteered.

**Attribute ownership second, using cost.** Finance data is the most effective ownership-discovery tool available, because someone eventually cares about an unexplained charge. Publish spend by account with owner unknown highlighted, and ownership resolves faster than any survey achieves.

**Apply detective controls before preventive ones.** Turning on a deny policy across an estate you do not understand breaks production and destroys the mandate. Run the same rules in audit mode first, measure how many resources would have been blocked, fix those, and only then enforce. This is precisely the staged rollout that the web application firewall lesson in Module 3 and the data loss prevention lesson in Unit 4.1 both argued for, and it is the same lesson a third time: **never deploy an enforcing control before you know what it would have stopped.**

**Close the front door.** Prevent new ungoverned accounts immediately, even while old ones remain unresolved. A vended account process that delivers a compliant environment in minutes removes the incentive that created the problem.

**Set a deadline for the tail.** Accounts that remain unowned after a published date get their access restricted, then suspended, then archived. This is uncomfortable and it is the only thing that resolves the long tail, and it works because restricting an account that genuinely matters produces an owner within a day.

The sequence generalises: see it, attribute it, measure it, prevent new instances, then remediate the backlog under a deadline. Attempting remediation before prevention means the backlog refills as fast as it is cleared.

## Your Turn

Take an organisation you know and write its three-way decision list: five things that should be non-negotiable and enforced technically, five that should be standard-with-exception, and five that belong entirely to delivery teams.

The exercise is harder than it looks, and the argument it produces is the valuable part. Most disagreement concentrates on the middle column, which is exactly where an exception process is needed.

Then take one of your non-negotiable items and write how it would be enforced preventively rather than detected afterwards. Name the actual mechanism on a provider you know: a service control policy, an Azure Policy deny assignment, or an organisation policy constraint. If the only available answer is a policy document and a review, it is not non-negotiable, it is a preference.

Next, write the exception form for that rule. Five fields, and make sure one of them is an expiry date. Then ask yourself what should happen automatically on the day it expires, because an exception that quietly lapses into permanence is the failure this section described.

Finally, apply the economics test to a real workflow. Time how long it takes to get a compliant environment in your organisation, and how long it would take to get a non-compliant one. If the second number is smaller, you have identified precisely why governance is being bypassed, and no amount of additional policy will fix it. The next lesson is about how you find out whether any of this is actually working.
