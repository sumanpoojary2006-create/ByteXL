## Introduction

A company of eighty people asks its new security lead, Farhan, a simple question during his first week: how many people can delete the production database?

He expects the answer to be three. He counts, and it is twenty-three.

None of the twenty-three obtained the permission dishonestly. Six are platform engineers who genuinely need it sometimes. Four were on-call during a bad outage in March and were granted administrator access at two in the morning to fix it, which they did. Five are in a group called `engineering-all` that somebody attached an administrator policy to in 2022, when the company had nine people and the group meant something different. Three are data scientists who needed to run one migration. Two left the platform team eighteen months ago and moved to the mobile team. One is a monitoring integration from a vendor. Two are service accounts belonging to applications that, on inspection, only read from one table.

Farhan's finding is not a story about bad people. It is a story about a property of permissions that beginners underestimate: permissions accumulate, and nothing removes them, because removal has a visible cost when it goes wrong and an invisible benefit when it goes right.

The discipline that addresses this has its own name, because ordinary access control is not enough for the accounts that can destroy everything. It is **privileged access management**.

**Definition:** `Privileged access` is any access that can alter the security of a system rather than merely use it: creating identities, changing permissions, deleting infrastructure, reading all data, or disabling logs. `Privileged access management` is the set of practices that limits who holds such access, for how long, under what approval, and with what record.

![Farhan replaces accumulated permanent administrator access with approved sixty-minute elevation](images/05_intro_farhan_standing_privilege.png)

## Standing Privilege Is the Actual Problem

The phrase to take away from this lesson is `standing privilege`: permission that a principal holds continuously, whether or not it is being used.

Farhan's twenty-three administrators hold standing privilege. It is available at all times, including the times nobody is working, including the times an engineer's laptop is compromised by something entirely unrelated to work, including the eighteen months after somebody moved to a different team.

The right way to measure this risk is not "do we trust these twenty-three people". It is a different question and a much more useful one: **at any given moment, how many identities in this environment could destroy the company, and how many of them are actually doing work right now?** In most organisations the first number is dozens and the second is zero for the majority of every day.

Every hour of unused standing privilege is an hour in which a phishing email, a stolen session token, a compromised dependency, or a mistaken command has the maximum possible blast radius, for no operational benefit at all.

## Just-in-Time Access

The response is to make privilege something a person requests, holds briefly, and loses automatically.

Under `just-in-time access`, an engineer's normal identity carries read access and the ability to do their ordinary work, and nothing more. When a production change is needed, they request elevation, stating a reason and usually referencing a ticket or incident. The request is approved, either by a person or by an automated rule for lower-risk cases, and the elevation is granted for a bounded window such as sixty minutes. When the window ends, the privilege disappears without anyone remembering to remove it.

The differences from standing privilege are worth listing, because each closes a specific failure mode from earlier lessons.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Standing privilege</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Just-in-time privilege</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exposure window</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Always</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minutes, a few times a month</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What a stolen session yields</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Full administrative control</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Ordinary read access, unless stolen mid-elevation</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Record of why</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">None; the permission simply exists</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A reason and an approver per use</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Removal at role change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Depends on somebody remembering</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Automatic; eligibility is what is removed</td>
    </tr>
  </tbody>
</table>

The third row transforms detection, and it is the benefit teams notice first. Under standing privilege, an administrative action in the audit log is unremarkable, because these people always have this access. Under just-in-time, every privileged action is preceded by a request with a stated reason, so an administrative action with no matching request is an unambiguous signal that something is wrong. You have converted a background hum into an alarm.

The fourth row is what actually removes Farhan's five stale administrators. Under just-in-time, what a person holds is `eligibility` to request elevation rather than the privilege itself, and eligibility is attached to their current team membership in the directory. When the two engineers moved to the mobile team eighteen months ago, their eligibility would have ended with the group change, without anyone conducting an audit to discover it.

![The just-in-time privileged-access lifecycle covers request, approval, temporary session, logging, expiry, and review](images/05_concept_jit_privilege_lifecycle.png)

## Session Recording and Brokered Access

For the highest-risk access, knowing that someone elevated is not enough. You want to know what they did.

`Session recording` captures the commands issued and the output returned during a privileged session, so an investigation can replay exactly what happened. It is standard for third-party vendors working in your environment, for emergency access, and for direct access to production databases.

It is achieved through a `broker`, a system the privileged user connects through rather than around. Historically this was a bastion host or jump box: a hardened machine that is the only path into a private network, where all activity is logged. Cloud environments increasingly replace the machine with a managed session service that provides the same brokering with no server to patch, and with the added advantage that access is granted through IAM rather than by holding an SSH key.

The security value beyond the recording itself is that the broker holds the actual credential. The engineer authenticates to the broker as themselves, and the broker connects onward using a credential the engineer never sees and cannot copy. A database password that no human has ever read cannot be phished, reused, or committed to a repository, and it can be rotated without telling anybody.

There is an honest caveat about recording. It is a strong deterrent and a genuine investigative tool, and it is not a preventive control. A recording tells you what happened after it has happened. It also raises a real privacy question that deserves an explicit policy rather than a quiet decision, particularly where sessions may capture personal data or where employees are not aware they are being recorded.

## Shadow Administrators

The subtlest part of this lesson, and the part that separates a competent audit from a superficial one, is that privilege is not only what a permission document says. It is what a principal can reach through a chain of permitted steps.

Consider an identity that holds no administrative permission at all, but is allowed to attach policies to identities. It can attach an administrator policy to itself. It is an administrator, and no report listing administrators will name it.

The same applies to an identity that may modify a role's trust policy, and can therefore permit itself to assume a powerful role. Or one that may update the code of a serverless function that runs with a powerful identity. Or one that may change a build pipeline that deploys with production permissions. Or one that may read a secrets store containing a database password.

These are `shadow administrators`, and finding them requires reasoning about paths, not lists. Providers and third-party tools now offer analysis that computes the effective reachable permissions of an identity, and running such an analysis for the first time is a memorable experience for most teams, because the count of effective administrators is invariably higher than the count of nominal ones.

Two permissions deserve particular suspicion because they are quietly total: the ability to modify identity and access policy, and the ability to modify anything that executes with a privileged identity.

## Machine Privilege

Farhan's twenty-three included two service accounts that only read one table, and this is the norm rather than an oddity.

Machine identities usually outnumber human ones by a large factor in a cloud environment, and they are over-privileged more often, for a reason worth naming: nobody complains. A human given too little access raises a ticket within an hour. An application given administrator access because working out the exact permissions was tedious runs perfectly, forever, and never mentions it.

Three practices address this.

**Start from nothing and add.** Grant no permissions, run the workload, read the denials, and add exactly what was denied. This is slower on the first day and it produces a policy that reflects reality rather than a guess.

**Use the access analysis the platform gives you.** All major providers can report which permissions an identity actually used over a period, and generate a tighter policy from the observed behaviour. An identity that has used four permissions in ninety days does not need forty.

**Give machines short-lived platform identities**, as the earlier lesson established, so that the over-privilege at least cannot be stolen and used from elsewhere.

## Break-Glass, Done Properly

Every environment needs a way in when the normal path fails: the identity provider is down, a policy change has locked everyone out, or an incident requires action that ordinary permissions forbid.

A `break-glass account` is that path, and its design is a small, complete example of privileged access management done well.

- It is one account, or two for redundancy, not a group.
- Its credentials are split so that no single person can use it alone, and stored physically, in a safe, not in the password manager that depends on the identity provider that may be the thing that is broken.
- It is excluded from conditional access policies, deliberately, so a bad policy cannot make it unusable.
- Its use triggers an immediate, unconditional alert to several people, through a channel that does not depend on the systems it administers.
- It is tested on a schedule, because an emergency procedure that has never been rehearsed is a hope rather than a plan.
- Every use is followed by a written account of why, and by rotation of the credential.

The details matter because the failure modes are specific. An organisation that stores its break-glass credentials in a cloud password manager, protected by single sign-on, has built a locked box whose key is inside the box.

## What Farhan Should Do, in Order

The sequence matters, because starting with removal produces resistance and outages.

He first measures, listing not just nominal administrators but effective ones, including the shadow paths. He then builds the elevation path, so that requesting privilege takes ninety seconds and is genuinely available at three in the morning. Only then does he remove standing privilege, and he removes it in the order of least disruption: departed team members and stale groups first, then service accounts whose real usage he has measured, then humans, whose access is converted to eligibility rather than deleted.

Building the replacement before removing the original is the whole trick. Privileged access management projects fail almost exclusively because the security team removed access before providing an easy way to obtain it when genuinely needed, at which point engineers create a shared account, or a long-lived key, or a quiet exception, and the environment ends up less secure and less visible than it was before.

## Your Turn

Take an environment you know: a college lab, a project repository, a family computer, or an internship's systems.

List every account that could destroy something irreversibly: delete all the data, change everyone's permissions, or lock others out. Include shared accounts, and include any account whose password more than one person knows.

For each entry, write down two numbers: how many hours per month that account is genuinely needed for privileged work, and how many hours per month the privilege is available. The ratio between those two numbers is the exposure you are carrying for free, and seeing it written down is more persuasive than any argument in this lesson.

Then pick the entry with the worst ratio and design its replacement. Say who would approve elevation, how long a window would be, what would be recorded, and, crucially, what would happen at two in the morning during an incident when the approver is asleep. If you cannot answer that last question convincingly, your design will be bypassed within a month, and knowing that in advance is exactly the judgement this lesson is trying to build.
