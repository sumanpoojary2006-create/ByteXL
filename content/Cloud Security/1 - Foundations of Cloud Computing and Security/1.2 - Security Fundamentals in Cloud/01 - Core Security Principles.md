## Introduction

The results portal for a university's semester examinations goes live at ten in the morning. Thirty thousand students are waiting.

Three things can go wrong that day, and it is worth noticing that they are genuinely different kinds of wrong.

A student discovers that changing a number in the web address shows somebody else's marksheet. Nothing has been damaged, nothing is unavailable, and the portal is working exactly as programmed. Marks that were supposed to be private have been read by someone who had no business reading them.

A different student, who is better with computers, finds a way to change his internal assessment score from 14 to 24 before the final tally is computed. The number in the database is now wrong, and worse, everybody downstream believes it. His degree classification will be computed from a false fact, and nobody will know unless they compare against the paper records.

Neither happens, but the portal falls over at 10:02 am under the load and stays down for eleven hours. The marks are perfectly private and perfectly correct, and thirty thousand students cannot see them, some of whom needed the marksheet that day for a job offer deadline.

These three failures have names that every security professional shares, and together they form the oldest and most useful model in the field. The portal needed **confidentiality**, **integrity**, and **availability**, and losing any one of them is a security failure even when the other two are perfect.

**Definition:** The `CIA triad` states the three properties security exists to preserve. `Confidentiality` means only authorised parties can read the data. `Integrity` means the data is accurate and has not been altered without authorisation. `Availability` means the data and service are usable by authorised parties when they are needed.

![Students compare confidentiality, integrity, and availability failures in a university results portal](images/01_intro_results_portal_cia.png)

## Why Three, and Why These Three

Beginners often treat security as being entirely about keeping secrets, which quietly means they only ever defend confidentiality. The triad exists to prevent that narrowing, and each leg fails in ways the others do not detect.

**Confidentiality** is the one everyone thinks of. Its failure is a leak. Its typical controls are encryption, access control, and network isolation. Its distinguishing feature is that a confidentiality breach may leave no trace at all, because reading data changes nothing. This is why detailed access logging matters so much, and why so many organisations cannot say what was taken.

**Integrity** is the one that causes the most expensive damage and gets the least attention in beginner courses. Its failure is corrupted or falsified data that the organisation continues to trust. A ransomware attack that silently alters records for three months before encrypting them is far worse than one that encrypts immediately, because every backup taken in those three months is contaminated. Integrity controls include checksums and hashing, digital signatures, immutable storage that cannot be overwritten, database constraints, and audit trails that record who changed what.

**Availability** is the one business leaders feel first, because it is visible and it is directly measurable in money. Its failure is downtime, whether caused by a denial of service attack, a ransomware encryption event, an expired certificate, or an engineer's mistaken deletion. Its controls are redundancy across zones, backups that have actually been tested, autoscaling, rate limiting, and denial of service protection.

A useful habit is to test any proposed control against all three legs, because controls frequently trade one for another. Requiring a hardware token for every login strengthens confidentiality and weakens availability for the person whose token is in a bag on a bus. Keeping seven years of immutable backups strengthens integrity and enlarges the confidentiality problem, because there are now more copies to protect.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Failure looks like</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical cloud controls</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Another student reads your marksheet</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Encryption, IAM policy, private networking, data classification</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A score silently changes from 14 to 24</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hashing, signing, immutable storage, audit logs, change control</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Availability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Portal down for eleven hours on results day</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Multi-zone deployment, tested backups, autoscaling, DDoS protection</td>
    </tr>
  </tbody>
</table>

![The CIA triad connects confidentiality, integrity, and availability to their cloud security controls](images/01_concept_cia_controls.png)

## Two More Properties the Triad Does Not Cover

Two additional properties are usually taught alongside the triad, because modern systems need them and the three original legs do not supply them.

`Authenticity` is the assurance that data or a message genuinely came from the party it claims to have come from. An email that appears to be from the finance head, instructing a transfer, may be perfectly confidential, perfectly intact, and perfectly available, and still be a fraud. Digital signatures and certificates provide authenticity.

`Non-repudiation` is the assurance that a party cannot later deny having performed an action. It is what turns an audit log into evidence. If three administrators share one login, the logs record that "admin" deleted the production database, and no one can be held to account. Non-repudiation is the reason shared accounts are forbidden in any serious environment, and it is a genuinely different reason from the one beginners usually give.

## Authentication, Authorisation, Accounting

Three words that sound alike and are constantly confused. Keep them separate by attaching each to a question.

- **Authentication asks: who are you?** It is the process of proving identity, through a password, a token, a certificate, or a biometric. The result is a verified identity, and nothing more.
- **Authorisation asks: what are you allowed to do?** It is the decision about permissions, evaluated after identity is established. The result is an allow or a deny for a specific action on a specific resource.
- **Accounting asks: what did you actually do?** It is the recording of activity for audit, billing, and investigation.

The order is not negotiable and the separation is not academic. A student authenticating successfully to the results portal proves he is that student. It says nothing about whether he may view another student's marks, and the first failure in this lesson was exactly that gap: authentication succeeded, authorisation was never checked, and the application simply returned whatever record the address asked for.

This class of bug is so common it has a name, `broken access control`, and it has sat at or near the top of the industry's most-common-vulnerabilities lists for years. It is almost always an authorisation failure in an application where authentication worked perfectly.

## Least Privilege

The `principle of least privilege` states that every identity, whether a person, an application, or a machine, should hold exactly the permissions its job requires, and no more, for no longer than needed.

The clerk in the examination office needs to enter marks for the courses she handles. She does not need to read every student's home address, she does not need to delete records, and she does not need access after she moves to a different department. In practice she often has all three, because permissions in most organisations are granted in a hurry and removed never.

Least privilege is not about distrust. It is about limiting `blast radius`, which is the amount of damage possible when something goes wrong, and things go wrong for reasons that have nothing to do with the person's honesty. If the clerk's laptop is infected, the attacker inherits precisely her permissions. Every permission she does not have is damage that cannot happen.

Two related ideas are worth naming here.

`Privilege creep` is the slow accumulation of permissions as a person changes roles within an organisation, because each new role adds access and no process removes the old. After eight years, a well-liked employee may hold more access than the security team does, and no single grant was unreasonable.

`Separation of duties` splits a sensitive operation so that no single person can complete it alone. The person who requests a payment cannot also approve it. In cloud terms, the engineer who writes an infrastructure change should not be the only one who can apply it to production, which is why pipelines require review approval before deployment.

## Defence in Depth

`Defence in depth` means arranging multiple independent controls so that the failure of any one of them does not result in a breach.

It is best explained by its opposite. A system with one very strong control is like a bank with an excellent front door and nothing else: once the door is open, everything is reachable. Every real control fails sometimes, so the design question is never "is this control strong" but "what happens when this control fails".

For the results portal, defence in depth looks like this. The database sits in a private subnet with no route from the internet. The application authenticates to it with a credential fetched from a secrets manager rather than a configuration file. The application checks, on every request, that the logged-in student owns the requested marksheet. The data is encrypted at rest with a key the database service cannot export. Every access is logged to a separate account that the application's own credentials cannot write to. Alerts fire when one account reads an unusual number of records.

Now walk the attack again. The student who discovered he could change a number in the address defeats the authorisation check, which is one layer. He is stopped by the fact that he can only reach the application, not the database, and even reaching the database yields encrypted storage, and his unusual pattern of reading four hundred marksheets in ninety seconds triggers an alert that nobody can delete because the logs are in an account he cannot touch.

Notice that no single layer in that list is remarkable. Their arrangement is what matters. The layers are independent, so the same mistake does not disable two of them, and the last layer, logging, is deliberately outside the reach of the thing being protected.

## Two Principles About Failure and Openness

`Fail secure` means that when a system fails, it should fail into a safe state rather than a permissive one. If the authorisation service is unreachable, the correct behaviour is to deny the request, not to allow it because the check could not be performed. This has an unpleasant availability cost, which is exactly the trade-off the triad predicted, and it is the right default for anything sensitive. The counterexample is instructive: an electronic door lock in a building on fire should fail open, because the risk of people trapped inside outweighs the risk of an intruder.

`Open design`, sometimes taught as the rejection of security through obscurity, means the security of a system must rest on the secrecy of its keys, not the secrecy of its design. An algorithm that is only safe while nobody knows how it works is not safe, because designs leak through departing employees, decompiled applications, and documentation. Hiding an administrative interface on an unusual port is fine as an extra nuisance for attackers, and it is not a control. The standard test is honest and blunt: if an attacker read your entire architecture document, would your system still be secure? If not, your security depends on a secret you cannot keep.

## Your Turn

Take the campus WiFi login system at your own college, the one where you enter a roll number and a password to get online.

On paper, write one realistic failure for each leg of the CIA triad. Be specific about the harm, not just the mechanism, and for the integrity one resist the temptation to describe another leak.

Then do the harder part in two steps.

For each of your three failures, identify whether the underlying gap is authentication, authorisation, or accounting. Students almost always find that at least two of their three examples are authorisation failures, which is a fair reflection of the real world.

Finally, propose one control for the confidentiality failure, and then ask the defence in depth question about your own proposal: if this control fails at three in the morning, what is the next thing that stops the attacker, and what is the thing after that? If your honest answer is "nothing", you have just described the architecture of most systems that end up in breach reports.
