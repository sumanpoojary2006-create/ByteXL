## Introduction

An attacker has an active session in a cloud account and has already created a new role that can be assumed later. A critical customer service runs in the same account.

Shutting the account down would stop the attacker. It would also stop customer payments, and it would destroy the evidence explaining how the attacker got in. Doing nothing while the investigation completes leaves an adversary with live access to production.

The team therefore has two related but distinct jobs. Stop the immediate harm, and remove every path that would let the attacker return. Confusing these two is among the most common and most costly incident-response mistakes, because a team that believes it has finished after the first one declares victory while the second foothold is still in place.

**Definition:** `Containment` limits the damage an attacker can do right now, while `eradication` removes their access, artefacts, vulnerabilities, and persistence so that the same path cannot be used again.

![Responders stop an active attacker while preserving evidence and removing every role, key, permission, and vulnerability that enables return](./images/03_intro_stop_harm_remove_return.png)

## Containment Buys Time, Eradication Restores Trust

Containment is like closing a valve on a burst pipe. It limits further damage and gives the team room to work, and it repairs nothing.

Eradication is replacing the pipe and correcting whatever caused it to fail. Revoking an active session contains the incident. If the newly created role, the stolen key, or the vulnerable application remains, the attacker returns within hours.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Action</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Containment value</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Eradication follow-up</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Revoke active session</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stops the attacker using current access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rotate every credential that session could reach</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Network isolation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Limits lateral movement</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Correct the segmentation that permitted it</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Quarantine workload</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stops harm while preserving evidence</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rebuild from a trusted image</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Block an indicator</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reduces immediate traffic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fix the weakness the indicator exploited</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Disable a role</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Removes one persistence path</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Review every trust policy that could recreate it</td>
    </tr>
  </tbody>
</table>

Reading the two columns together makes the relationship clear: every containment action has an eradication counterpart, and an incident closed after the left column is an incident that will recur.

## Find Every Trust Path, Not Just the First Account

A **trust path** is any route by which one identity or system can obtain access to another. In cloud environments these include role-assumption policies, automation and deployment credentials, secrets stored inside workloads, instance profiles attached to compute, federated identity mappings, and third-party integrations granted access to your account.

Checking only the compromised account is almost never sufficient, because creating alternative paths early is standard attacker behaviour and costs them nothing. A realistic eradication asks a specific set of questions:

- Which identities did this session create, modify, or grant permissions to?
- Were any access keys, tokens, or certificates created or exported?
- Did any trust policy change to permit a new principal or external account?
- Were any resources shared outside the account, such as a snapshot or an image?
- Did any automation, pipeline, or function acquire new permissions?
- Are there secrets in the affected workload that grant access elsewhere?

The last question is the one most often skipped, and it is why rebuilding a compromised host without rotating the credentials stored on it leaves the incident open.

## Order the Actions, and Put One Person in Charge

Containment order matters, and it should be decided by one incident lead rather than by whoever acts first. Three considerations compete.

**Speed against evidence.** Terminating an instance stops the harm and destroys the memory that would explain it. Snapshot first where the delay is tolerable, and accept the loss where it is not, but make it a decision rather than an accident.

**Completeness against alerting the attacker.** Revoking one credential tells the attacker they have been noticed, and their usual response is to activate their remaining footholds immediately. This argues for identifying persistence paths first and closing them together, rather than one at a time as they are discovered. Where the harm is active and severe, speed wins; where it is not, a coordinated simultaneous action is far stronger.

**Containment against business continuity.** Isolating the account stops the attacker and the customer service. This is exactly the decision that needed a named owner in the framework lesson, and it is not the incident responder's decision to make alone.

![Immediate containment limits damage while durable eradication removes persistence and root cause before trusted recovery](./images/03_concept_containment_eradication.png)

## Rebuild Rather Than Clean

Once a workload's integrity is in question, the reliable answer is to rebuild from a known-good artefact rather than to remove what you found.

The reasoning is simple: cleaning assumes you found everything, and you cannot prove that. Rebuilding from a trusted image, deployed by a pipeline whose integrity you have verified, replaces that assumption with evidence. Cloud environments make this dramatically cheaper than it was on physical infrastructure, and infrastructure-as-code makes it repeatable.

One caution that follows from it. Restoring from a backup taken after the compromise began simply returns the attacker to production, which is why establishing the earliest point of compromise during analysis is not academic. It determines which backup is safe to use.

## Actions That Hide the Attacker Rather Than Remove Them

Rebooting or deleting early destroys the evidence that would have identified the second foothold. Rotating one credential while leaving adjacent trust paths open moves the attacker rather than removing them. Blocking a single indicator, an address or a file hash, addresses a symptom while the persistence remains. Restoring a compromised image returns the attacker to production with a clean audit trail.

The unifying error in all four is treating the thing you found as the thing that exists.

## The Containment Options Cloud Actually Gives You

Cloud containment is a set of API actions, and knowing the specific options lets you match the action to the situation rather than reaching for the largest available lever.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Option</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it does</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">When to use it</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Revoke sessions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Invalidates issued credentials for a principal</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confirmed stolen session</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Alerts the attacker; may break legitimate automation</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attach a deny-all policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Blocks the identity without deleting it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You need the identity preserved for investigation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate; the identity remains for analysis</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organisation-level guardrail</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Denies an action across every account at once</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attacker active across multiple accounts</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very broad; can affect unrelated production</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security group isolation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Removes network reachability, host keeps running</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You want memory and processes preserved</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Breaks the service; preserves evidence</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Snapshot then terminate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Captures disk state before destroying</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Host integrity in doubt and harm is active</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Loses memory; keeps disk</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Disable a key or key version</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Renders encrypted data unreadable</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Suspected mass exfiltration of encrypted data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Severe; affects every legitimate consumer</td>
    </tr>
  </tbody>
</table>

Two of these deserve emphasis because they are underused.

**Attaching a deny-all policy rather than deleting an identity** is almost always the better first move. Deleting removes the trust policy, the attached permissions, and the tags, which is precisely the evidence explaining how the identity was created and what it could reach. A deny policy stops the attacker while leaving the artefact intact.

**Network isolation rather than termination** preserves memory, running processes, and open connections, which are the evidence most likely to identify the malware or the operator. It costs the service, so it is a decision for the person who owns customer impact.

## Verifying That Containment Worked

A containment action that silently fails is worse than none, because the team proceeds on a false assumption. Each action needs a verification step: attempt the action as the contained identity and confirm it is denied, check that no new API calls appear from that principal, confirm the session revocation propagated to every region, and watch for the attacker reappearing through a different path, which is itself the strongest evidence that eradication is incomplete.

## Contain Now, or Watch a Little Longer

One genuinely difficult judgement recurs in almost every serious incident: whether to contain immediately or to observe the attacker briefly in order to map their full presence.

The case for watching is real. An attacker who does not know they have been detected behaves normally, revealing the accounts they created, the persistence they established, and the data they are interested in. Containing on the first indicator frequently removes one foothold and pushes the attacker to activate others, which are then harder to find because they are used deliberately rather than casually.

The case against watching is also real, and usually stronger. Every minute of observation is a minute of ongoing harm, data leaving, or damage accumulating. The organisation is knowingly permitting an attacker to operate, which has legal and ethical weight, particularly where regulated data is involved.

The workable rule is that **observation is only defensible when the harm is bounded and the decision is made by someone with the authority to accept it.** If data is actively leaving, contain. If the attacker is enumerating but has not yet reached anything sensitive, a short, time-boxed observation window with explicit criteria for ending it may find the second and third footholds and save a repeat incident.

What is never defensible is drifting into observation because no one made a decision. That is the difference between a strategy and a delay, and it is why this choice belongs to a named person rather than to whoever happens to be at the keyboard.

## Confirm the Attack Path Is Actually Closed

Eradication ends with a claim: the way in no longer works. That claim should be tested rather than assumed, and testing it is usually straightforward.

If the entry point was a stolen key, attempt to use the rotated key and confirm rejection. If it was an exposed management interface, attempt to reach it from outside and confirm the refusal. If it was a permissive trust policy, simulate the assumption and confirm the denial. If it was an unpatched component, confirm the version and, where safe, run the exploit against a rebuilt instance.

Where possible, have someone other than the person who applied the fix perform the test, for the same reason the auditing lesson separated the operator of a control from its assessor. Familiarity makes gaps invisible, and the engineer who spent the night fixing something is the least well placed to notice what they missed.

## Your Turn

Take the opening scenario: a stolen administrator session modifying storage permissions while a critical customer service runs in the same account.

Choose your first three containment actions and put them in order. For each, write the harm it stops, the evidence it destroys, and how you would verify it actually worked, since a revocation that silently fails is worse than none because it produces false confidence.

Then work the eradication side properly. Using the six trust-path questions above, list every path that must be checked before recovery begins. Most people list three and the honest answer is usually seven or eight.

Finally, answer the question the framework lesson set up: who in your organisation is permitted to authorise the action that interrupts the customer service, and how would you reach them at 3 a.m.? If you cannot answer that in one sentence, the containment decision will stall exactly as it did in the opening scenario, and the next lesson takes up the equally difficult question of when it is safe to turn everything back on.
