## Introduction

On a Tuesday morning, a four-person logistics startup in Hyderabad receives an automated billing alert from its cloud provider. The month-to-date spend is 9.4 lakh rupees. Their normal monthly bill is about eighteen thousand.

Sandeep, the founder, assumes it is a billing error and opens the console to argue. What he finds is that ninety-six large compute instances are running in four regions he has never used, in a part of the world where the company has no customers. They were created at 3:40 am on Sunday, eleven minutes apart, by an automated process.

The forensic answer takes two days and is depressingly ordinary. An intern, three weeks earlier, had pushed a project to a public code repository to show a friend. In one configuration file was an access key belonging to a service account with broad permissions. Automated scanners run continuously across public repositories looking for exactly such keys, and the interval between publishing a cloud key in public and its first malicious use is now measured in minutes.

Nobody broke encryption. Nobody defeated a firewall. No vulnerability in the provider's platform was involved. Somebody found a valid credential lying in the open and used it exactly as it was designed to be used, and that single sentence describes the majority of the cloud **threat landscape**.

**Definition:** The `threat landscape` is the complete picture of who might attack a system, what they want, and the paths available to them. A `threat` is a potential cause of harm, a `threat actor` is the party who might cause it, and an `attack vector` is the route they take. Cloud threat landscapes are dominated not by exotic technical attacks but by credentials and configuration.

![Sandeep traces a costly cloud incident from a publicly exposed access key to ninety-six unauthorized compute instances](images/02_intro_sandeep_exposed_key.png)

## Who Actually Attacks, and Why

Threat actors are not interchangeable. They differ in motivation, skill, patience, and what they do once they are in, and defending against the wrong one is a common and expensive mistake.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Actor</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Wants</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Behaviour that gives them away</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Opportunistic automation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Free computing power, usually for crypto mining</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate, noisy, expensive, in unusual regions</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organised criminal groups</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Money, through ransomware or resale of data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weeks of quiet reconnaissance, backups deleted before encryption</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">State-sponsored groups</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Intelligence, long-term access, disruption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very patient, avoids damage, hides in normal administrative activity</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Insiders</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Money, grievance, or nothing at all when it is an accident</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Legitimate credentials, unusual volume or timing</td>
    </tr>
  </tbody>
</table>

Two observations about this table are worth more than the table itself.

The first row is what actually hit Sandeep, and it is the most common cloud threat by a wide margin. It is not targeted. Nobody chose his company. Automation scanned, found, and used, and it would have done the same to any of a hundred thousand other repositories. Defending against untargeted automation is mostly about not leaving anything lying around, and it is achievable by a four-person startup.

The last row is the one organisations under-count, because the word insider suggests malice. The majority of insider incidents are honest mistakes: an engineer who widens a permission to debug a problem at eleven at night, an analyst who exports a customer list to a personal spreadsheet to work at home, an administrator who deletes the wrong resource group. The controls that limit deliberate insider harm, which are least privilege, separation of duties, and logging, are the same ones that limit accidental harm, which is a rare piece of good news.

## What Is Different About Cloud

Attackers did not invent new goals when computing moved to the cloud. They found that four properties of the cloud changed the economics in their favour.

**The control plane is on the internet.** In a traditional data centre, an attacker who wanted to create fifty servers had to be physically present or already deep inside the network. In the cloud, the management interface, which is the API that creates, deletes, and reconfigures everything you own, is a public endpoint. Anyone in the world with a valid credential can reach it. This is the single largest structural difference, and it is why credentials are the primary target.

**Speed of exploitation.** Everything is an API call, so the entire sequence from stolen key to ninety-six running instances takes minutes, and it is scripted. There is no human pace to give you time to react.

**Misconfiguration is one click wide.** Making data public used to require deliberate work. Now it can be a single checkbox, applied to a store holding forty million records, by someone who was solving a different problem.

**Elasticity works for the attacker too.** The provider will happily give an attacker holding your credential the same unlimited capacity it gives you, and bill you for it. Crypto mining is profitable precisely because someone else pays the electricity.

![Sandeep traces an exposed access key through the public cloud control plane to machine-speed actions and the defensive checkpoints that can interrupt them](images/02_concept_control_plane_credential_power.png)

## The Paths Attackers Actually Take

Industry breach reports vary in detail and agree on the shape. The following routes account for the overwhelming majority of real cloud incidents.

**Compromised credentials.** Keys committed to code repositories, passwords reused from a service that was breached elsewhere, tokens embedded in a mobile app that anyone can decompile, and credentials phished from an employee. This is the leading cause and it is not close.

**Misconfiguration.** Storage made public, a management port such as SSH or RDP open to the entire internet, a database with a default password reachable from anywhere, logging never enabled, a permission granted as a wildcard because the specific one was hard to work out.

**Over-privileged identities.** Not a way in, but the reason a small intrusion becomes a large one. An attacker who compromises an application's service account should be limited to what that application does. In practice the account often carries administrator permissions, and the intrusion becomes total.

**Vulnerable software.** Unpatched operating systems and, increasingly, vulnerable third-party libraries pulled in by the application's own dependencies, which is the supply chain problem discussed in the next lesson.

**Public-facing application flaws.** Injection, broken access control, and similar defects in code you wrote, reachable by anyone.

**Abuse of trusted relationships.** A vendor with access to your environment is compromised, and their access is used against you. A monitoring tool, a build system, or a browser extension can each be the entry.

## Following the Attacker Through the Intrusion

Security teams describe intrusions in stages, because it clarifies where a defence can interrupt. Sandeep's incident is short because his attacker was automated and greedy. A patient attacker's version is worth walking through, since it is the one that ends in a breach report rather than a bill.

1. **Reconnaissance.** The attacker learns about the target from public sources: employee names on professional networks, code repositories, subdomains, job advertisements listing exactly which technologies are in use.
2. **Initial access.** A credential works, a public application is exploited, or an employee opens a well-crafted phishing page that captures a session.
3. **Persistence.** The attacker creates a way back in that survives the original hole being closed, such as a new identity, an additional access key on an existing account, or a modified trust policy. This is the stage most beginners forget, and it is why "we changed the password" is not incident response.
4. **Privilege escalation.** The initial identity is rarely powerful enough, so the attacker looks for a path from what they hold to something stronger, very often by finding an over-privileged role they are permitted to assume.
5. **Lateral movement.** From one compromised workload to others, following the trust relationships you built for convenience.
6. **Collection and exfiltration.** Data is located, gathered, and copied out, usually to ordinary cloud storage over ordinary encrypted connections, because that traffic looks entirely normal.
7. **Impact.** Encryption for ransom, deletion, public leak, or in Sandeep's case, simply running up a bill.

Every stage is an opportunity, and the stages differ in how easy they are to detect. Stage two produces a single successful login that looks like every other successful login. Stage six produces a volume anomaly that stands out clearly if anyone is watching. This is why the monitoring unit later in the course spends more time on behaviour than on signatures.

![A common cloud intrusion path is paired with defensive checkpoints and four major attack surfaces](images/02_concept_cloud_intrusion_path.png)

## The Threats Beginners Overweight and Underweight

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Threat</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How often it causes real cloud breaches</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How much attention beginners give it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hypervisor escape between tenants</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Extremely rare</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A great deal</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Breaking modern encryption</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effectively never</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A great deal</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Leaked or phished credentials</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Constantly, the leading cause</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very little, because it feels unglamorous</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Misconfigured storage and permissions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Constantly</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very little</td>
    </tr>
  </tbody>
</table>

The bottom two rows are where the work is, and they share a property that explains the neglect: preventing them is administrative rather than clever. Rotating keys, scanning repositories for secrets, enforcing multi-factor authentication, removing dormant accounts, and reviewing permissions are dull, continuous, and unglamorous, and they prevent more breaches than any product you can buy.

Sandeep's company could have avoided its entire incident with three ordinary measures: a repository scanner that rejects commits containing credential patterns, short-lived credentials issued to workloads instead of long-lived access keys, and a billing alert set at twice the normal spend rather than at a number nobody had configured. None of the three is interesting. All three are cheap.

## Denial of Service, Briefly

One threat is worth separating because it targets availability rather than data. A `distributed denial of service` attack overwhelms a service with traffic from many sources until legitimate users cannot get through.

The cloud changes this in two directions at once. Major providers absorb enormous attacks as a matter of routine, and their scrubbing capacity is far beyond what any individual organisation could build, which is a genuine security advantage of being on a large platform. At the same time, autoscaling turns an availability attack into a financial one. Your service stays up, scaling obediently to meet the flood, and the bill for the traffic arrives at the end of the month. This has an unofficial name, economic denial of service, and it is the reason rate limiting and spending alarms belong in the same conversation as capacity planning.

## Your Turn

Take the results portal from the previous lesson, or any application you know well.

Write down the four threat actors from the first table, and for each one write a single sentence answering two questions: would this actor bother with this system, and if so, what specifically would they want from it? You should find that at least one actor has no plausible interest, and being able to say so is useful, because defending equally against everyone is how security budgets get wasted.

Then take the actor with the strongest motive and walk them through the seven intrusion stages. For each stage, write one line describing what they would do, and one line describing what the organisation would have to be doing in order to notice.

Count how many stages you marked as "nobody would notice". If your count is five or more, you have described a typical organisation, and you have also just written the business case for the monitoring and logging unit later in this course. Keep the sheet, because you will be able to fill in the missing detections after Module 5.
