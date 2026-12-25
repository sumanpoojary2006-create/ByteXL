## Introduction

Sana has been asked to give a data analyst read access to one storage bucket holding anonymised usage statistics. It is meant to be a ten-minute task.

She attaches a policy to the analyst's identity that allows reading objects from that bucket. The analyst tries. Access denied.

Sana widens the policy to allow every read action on every bucket, which she knows is wrong and intends to narrow again once it works. Access denied.

She now suspects the analyst is signing in as somebody else, checks, and finds he is not. She adds his account to a group that already has broad read permissions, on the theory that something must be different about groups. Access denied.

At this point Sana has done what almost every engineer does in their first year, which is to treat access control as a quantity that can be increased until the error stops. It is not a quantity. It is a decision, computed by evaluating several separate rules in a defined order, and the reason her three attempts failed is that all three added permission on a layer that was never the one saying no. The bucket itself carried a rule permitting only identities from the finance account, and a rule that says no on one layer cannot be overridden by adding permission on another.

Understanding that evaluation order, and the objects it evaluates, is the whole of **identity and access management**.

**Definition:** `Identity and Access Management`, usually shortened to `IAM`, is the system that establishes who or what is making a request and decides whether that request is permitted. It works on four objects: a `principal` making the request, an `action` being attempted, a `resource` being acted on, and one or more `policies` that together determine the answer.

![Sana traces an analyst's denied bucket request to an explicit deny in the resource policy](images/01_intro_sana_policy_denial.png)

## The Four Objects in Every Access Decision

Every IAM system in every cloud, whatever it calls things, is answering one sentence: **may this principal perform this action on this resource under these conditions?**

**The principal** is who or what is asking. Beginners think of people, and people are the minority. In a real environment the principals are mostly workloads: an application server reading a database, a build pipeline deploying code, a scheduled job writing a report. Human principals are the small, visible part.

**The action** is the specific operation, such as reading an object, deleting a database, or creating a new identity. Actions are far more granular than beginners expect, and the granularity is the point: "read the object" and "read the list of object names" are separate permissions, and a policy that grants only the first still hides the inventory.

**The resource** is the specific thing being acted on, named precisely. The difference between granting an action on one bucket and granting it on all buckets is one character in a policy document, and it is the single most common cause of over-privilege.

**The conditions** are the circumstances under which the permission applies: only from this network, only with multi-factor authentication present, only during working hours, only if the resource carries a particular tag. Conditions are the most underused part of IAM, and they are where a competent policy becomes a good one.

![An IAM decision evaluates principal, action, resource, context, explicit deny, applicable allow, and default deny](images/01_concept_iam_evaluation.png)

## Users, Groups, Roles, and Workload Identities

The principals themselves come in a few distinct shapes, and confusing them causes real mistakes.

A `user` is a long-lived identity representing one person, with credentials attached to it. One person, one user, always. Shared accounts destroy non-repudiation, as the previous module discussed, and they make every subsequent investigation useless.

A `group` is a collection of users that exists purely so permissions can be granted once instead of many times. A group is not a principal in its own right, and nothing authenticates as a group. Its entire value is administrative: when the analytics team gains a permission, one change serves eleven people, and when somebody leaves the team, one removal is enough.

A `role` is the important one and the one that beginners find strangest. A role is a set of permissions with no permanent credentials attached, which a principal temporarily assumes. When a principal assumes a role, the IAM system issues short-lived credentials, typically valid for an hour, carrying the role's permissions.

This indirection is worth the confusion it causes, because it changes what a stolen credential is worth. A leaked long-lived user key, of the kind that ended up in a public repository in the last module, works until somebody notices and revokes it, which may be months. A leaked set of role credentials expires by itself, usually before the attacker has finished scanning.

A `workload identity`, called a service account or managed identity depending on the provider, is how an application proves who it is without holding a password. The provider issues the running instance or container a short-lived credential automatically, refreshed continuously, never written to disk by you. This is the single most valuable IAM practice in cloud security and it deserves stating as a rule: **an application running in the cloud should never hold a static credential for that same cloud.** The platform will give it an identity if you let it.

## Policies, and the One Rule of Evaluation

A `policy` is a document that states what is allowed or denied. Its shape varies by provider, and the ideas do not. A simplified example, in the JSON style used by AWS, is easy to read once you know the four objects to look for.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::usage-stats-anonymised/*",
      "Condition": {
        "Bool": {"aws:MultiFactorAuthPresent": "true"}
      }
    }
  ]
}
```

Read it as a sentence. Allow the action of reading an object, on any object inside the bucket named `usage-stats-anonymised`, provided the requester authenticated with multi-factor authentication. Everything not stated is not granted.

That last clause is the first of two evaluation rules and it is called `implicit deny`: if nothing allows an action, it is denied. There is no need to write rules forbidding the thousands of things you never mentioned.

The second rule is `explicit deny wins`. If any applicable policy denies the action, the request fails, no matter how many other policies allow it. This is what defeated Sana. A rule attached to the bucket denied principals outside the finance account, and no amount of permission attached to the analyst could outvote it.

The full order is worth memorising because it makes debugging systematic instead of superstitious.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Step</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Result</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does any policy explicitly deny this?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">If yes, stop. Denied.</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">2</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does an organisation-level guardrail permit it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">If not, denied regardless of anything below.</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">3</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does a policy on the resource permit this principal?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Relevant when the principal is from another account.</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does a policy on the identity permit it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The layer everyone edits first.</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nothing said allow</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Denied by implicit deny.</td>
    </tr>
  </tbody>
</table>

The practical consequence is that **effective permissions are an intersection, not a sum**. A principal can do something only when every layer permits it. Sana was adding to layer four while layer three said no, which is why her permissions grew and her access did not.

## Identity-Based and Resource-Based Policies

The distinction in steps three and four is worth its own paragraph, because it is the part students most often have not met before.

An `identity-based policy` is attached to a principal and says what that principal may do. Read it as "Sana may read these buckets".

A `resource-based policy` is attached to the thing being protected and says who may act on it. Read it as "this bucket may be read by these principals". Storage buckets, queues, encryption keys, and secrets all commonly carry them.

Two capabilities follow that identity-based policies alone cannot provide. Cross-account access is possible without creating users in the other account, because the resource can name a principal that lives elsewhere. And a resource can be made readable by anyone at all, which is the mechanism behind every public bucket incident: a resource-based policy naming the whole world as the principal.

## RBAC and ABAC

There are two broad ways to decide which permissions a principal should hold.

`Role-based access control` grants permissions according to job function. There is a "billing analyst" role and a "platform engineer" role, and people are placed into them. It is simple, auditable, and easy to explain to a regulator, and it strains as an organisation grows, because roles multiply until there are four hundred of them and nobody can say how "engineer-prod-readonly-apac-v2" differs from its neighbours.

`Attribute-based access control` decides using attributes of the principal, the resource, and the context. Instead of enumerating roles, a single rule states that a principal may access a resource when the principal's department attribute matches the resource's department tag. One rule then covers every department that exists now or later, which is a genuine answer to the elasticity problem from Module 1: the resource created next Tuesday is governed automatically, provided it is tagged.

The dependency in that last clause is the catch. Attribute-based control is only as good as the tagging discipline behind it, and an untagged resource either falls outside every rule or falls into an overly permissive default. Most mature organisations use both: broad role-based structure for coarse job functions, attribute conditions for the fine distinctions.

## Guardrails: Making a Rule That Cannot Be Undone

Step two of the evaluation table is the most powerful and least understood mechanism in cloud IAM.

Organisation-level guardrails, called service control policies on AWS, Azure Policy at a management group, or organisation policy constraints on Google Cloud, set a ceiling on what is possible inside a part of the hierarchy. They do not grant anything. They limit what any policy beneath them can grant.

This is how you express a rule that must hold even against an administrator's mistake. "No account in the regulated part of our organisation may create a resource outside Indian regions." "Nobody, including administrators, may disable audit logging." "Nothing in this organisational unit may make storage public." An account administrator can write whatever policy they like; the guardrail still refuses.

Two closely related mechanisms complete the picture. A `permission boundary` caps the permissions a specific identity can ever hold, which lets you safely delegate identity creation to a team lead: they may create identities, and none of the identities they create can exceed the boundary. And the `trust policy` on a role states which principals are allowed to assume it, which is a separate question from what the role can do. Both halves matter, and the trust policy is the half people forget: a modestly privileged role that anyone in the world is trusted to assume is worse than a powerful role that only two named principals may assume.

## How Sana Should Have Debugged It

The systematic method takes less time than guessing and produces understanding as a by-product.

1. **Read the error properly.** Cloud denial messages usually name the principal, the action, and the resource. That is three of the four objects, free.
2. **Confirm the principal.** Ask the platform who it thinks is calling. The answer is frequently not the identity you assumed, especially when a role is involved.
3. **Walk the evaluation order downward, not upward.** Check for explicit denies, then organisation guardrails, then the resource policy, then the identity policy. Sana's failure was on layer three and she never looked above layer four.
4. **Use the provider's policy simulator.** All three major providers can evaluate a hypothetical request and tell you which statement decided it. This turns a guessing game into a lookup.
5. **Grant the narrow permission, not the broad one.** The temporary wildcard added at step two of a debugging session is the permission that is still there two years later.

That last point deserves the final word of this lesson. Almost every over-privileged identity in every organisation began as a deliberate, temporary, well-intentioned widening by someone trying to unblock a colleague at the end of a long day. The fix is not more discipline. It is granting the narrow permission in the first place, because the narrow one that works is never widened, and the broad one that works is never narrowed.

## Your Turn

Take a system you have access to, such as a college portal, a shared drive, or a code repository at an internship.

Write out one specific access you hold as the four-object sentence: which principal, which action, which resource, under which conditions. Then write the same sentence for the narrowest version of that access that would still let you do your actual job. The gap between the two sentences is your own over-privilege, and most people are surprised by its size.

Now the part that teaches the evaluation order. Imagine you are told to remove that access, and you find that it is granted in three separate places: your personal permissions, a group you belong to, and a policy attached to the resource itself. You remove it from your personal permissions only.

Write down what happens next, and then write down what would have happened if, instead of removing anything, you had added an explicit deny at the top level. Notice that the second approach works immediately and the first does not, and notice also why the second is a blunt instrument you would not want to use routinely. Being able to argue both sides of that choice is what the evaluation order is for.
