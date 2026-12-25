## Introduction

A monitoring alert fires at 02:20: a large download from an object store, 4,812 objects in fourteen minutes.

It may be a scheduled backup, a misconfigured script, an employee taking files before resigning, or an attacker stealing customer data. The alert tells the team that something deserves attention. It does not tell them which of those four is true, and the difference between them is the difference between closing a ticket and notifying a regulator.

This distinction matters and is often blurred. An **alert** is a signal produced by a rule. An **incident** is a confirmed event that threatens confidentiality, integrity, or availability. Analysis is the work that connects the two, turning scattered log entries into a defensible account of what happened.

**Definition:** `Incident detection and analysis` determine whether suspicious activity constitutes a security incident, and establish its scope, cause, impact, and urgency to a standard that will survive later scrutiny.

![One large-download alert has four plausible explanations until identity, asset, geography, permissions, and timeline add context](./images/02_intro_alert_not_verdict.png)

## Context Decides What an Event Means

A 50 GB download is not automatically serious. From a known backup identity, at its usual time, to its usual destination, it is expected. From an identity created two hours earlier, from an unfamiliar country, immediately after a permissions change, it is something else entirely.

The event is identical in both cases. Only the context differs, which is why the detection lesson insisted on enriching events with identity, asset value, and history before evaluating them.

Five questions structure almost every cloud investigation, and each maps to a specific evidence source.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Evidence source</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it decides</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What happened?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Control-plane and data-plane events</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether this is an incident at all</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who acted?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identity logs, session and role context</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether to contain an account</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What was affected?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resource inventory and classification tags</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scope, impact, and notification obligations</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is it still happening?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Recent telemetry for that identity and resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Urgency and whether to contain now</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How did it begin?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Timeline reconstruction and first anomalous event</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The eradication plan</td>
    </tr>
  </tbody>
</table>

The third row is where the classification work of Module 4 pays off directly. Knowing that the affected bucket is tagged Restricted, and holds identity documents rather than marketing assets, converts an interesting alert into a legally significant one within seconds instead of days.

## Separate Facts From Interpretation

Record facts in plain language, with times and numbers: *the role `svc-export` downloaded 4,812 objects between 02:10 and 02:24 UTC from a source address in a country with no prior activity for this identity.*

Record interpretation separately: *this behaviour may indicate data theft.*

The separation is not pedantry. Early in an incident, an interpretation written alongside facts quietly becomes accepted as a fact, and three hours later the team is defending a theory rather than testing it. Keeping two columns, observed and inferred, is one of the cheapest quality controls available.

A **chain of custody** is the record of who collected each piece of evidence, when, and what was done to it. It matters whenever the organisation may need to demonstrate that its evidence remained trustworthy, which includes any incident that might end in a regulatory notification, an insurance claim, or a dismissal.

## Preserve Before You Change

The most common analytical mistake is also the most tempting: acting on the affected resource before capturing what it currently shows.

Terminating a compromised instance destroys memory, running processes, and open connections. Revoking a session ends the ability to observe what the attacker does next. Deleting a suspicious role removes the trust policy that would have explained how it was created. Each of these is sometimes the right action, and each should be taken deliberately, after capturing what will be lost.

In cloud environments preservation is unusually straightforward, which makes skipping it harder to justify. Snapshot the disk before terminating. Export the query results rather than relying on being able to re-run the query, since log retention may expire. Capture the current identity and resource policies as documents. Record the exact queries used, so another analyst can reproduce the finding rather than take it on trust.

![An incident responder captures and proves cloud evidence before isolating the workload or revoking the session, avoiding the volatile evidence loss caused by terminating first](./images/02_concept_preserve_before_contain.png)

## Build a Timeline, Then Attack It

A timeline is the core artefact of analysis, and it must draw on control-plane, identity, network, workload, and data events together, normalised to UTC.

Once built, the discipline that separates good analysis from confident error is to look deliberately for evidence that would disprove the leading theory. If the hypothesis is data theft by an external attacker, ask what would be true if it were instead a misconfigured backup job: there would be a scheduled trigger, a matching change in a deployment pipeline, and a destination inside the organisation. Go and check.

Two further habits protect the conclusion. **Scope beyond the first indicator**, because an identity is rarely the only one affected, and attackers routinely create a second path early. And **escalate before you are certain** when regulated data may be involved, since notification clocks start at awareness and legal colleagues need lead time rather than a finished report.

![The incident analysis funnel validates, enriches, timelines, scopes, assesses impact, assigns severity, and preserves evidence](./images/02_concept_incident_analysis_funnel.png)

## Analysis Errors That Distort an Incident

Treating an alert as proof produces an over-reaction that is expensive and, when it turns out to be a backup job, corrosive to trust in the alerting system.

Mixing time zones produces a timeline in the wrong order, which produces a wrong conclusion about cause and effect.

Following only the first plausible hypothesis produces a confident story that omits the second foothold, which returns two weeks later.

Examining only workload logs while ignoring control-plane activity is the specifically cloud-shaped version of this error, and it is common in teams whose experience is with traditional servers. In cloud, the interesting actions are frequently API calls that never touch a host at all.

## Where Cloud Evidence Actually Lives

An investigation moves at the speed of the analyst's knowledge of where to look. Mapping the five questions to concrete sources in advance turns a search into a lookup.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">To establish</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Look in</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Watch out for</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who authenticated and how</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identity provider sign-in logs, federation records</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Federated sign-ins may only appear in the identity provider, not the cloud account</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What the identity did</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Control-plane audit logs across every region</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Regional scoping; an attacker will use a region you do not monitor</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What data was touched</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data-plane and database audit logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Usually off by default, and the single most common gap</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What ran on a host</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Instance memory snapshot, host agent telemetry</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Ephemeral compute may already be gone</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What left the environment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Flow logs, load balancer and gateway logs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sampling may prevent confirming a specific connection</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What the attacker set up</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resource configuration history</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deleted resources may only exist in configuration history</td>
    </tr>
  </tbody>
</table>

Two cloud-specific investigative moves are worth knowing because they answer questions logs cannot.

**Configuration history** records what a resource looked like at a point in time, which lets you establish when a bucket became public or when a trust policy changed, even if the resource has since been deleted. It is frequently the fastest route to the moment of compromise.

**Policy simulation** answers what a given identity *could* have done, as opposed to what it did. After confirming a credential was stolen, simulating its effective permissions across the organisation tells you the maximum blast radius, which is the basis for scoping the investigation and for deciding what must be assumed compromised.

That distinction, between what an attacker did and what they could have done, deserves care in reporting. Both belong in the record, clearly labelled, because notification obligations often depend on what data was accessible rather than only on what access was proven.

## Knowing When the Analysis Is Sufficient

Investigations do not end when everything is known, because everything is never known. They end when enough is established to make the decisions that remain, and recognising that point prevents both premature closure and open-ended investigation.

Analysis is sufficient when four questions have defensible answers. What was the earliest point of compromise, which determines which backups are safe and how far back to look? What is the full set of identities and resources the attacker could reach, which determines the scope of eradication? What data was accessible, which determines notification obligations? And is the activity ongoing, which determines urgency?

Notice that three of those four bound a decision rather than satisfying curiosity. How the attacker obtained the credential is important for prevention and can often be established after recovery; what they could reach cannot wait, because containment depends on it.

Two failure modes sit either side of this. **Premature closure** declares the incident understood after finding the first indicator, which is how second footholds survive. **Analysis paralysis** continues investigating while an attacker retains live access, which is a decision to accept ongoing harm in exchange for information.

The practical resolution is to run containment planning in parallel with analysis rather than after it, so that the moment the scope question is answered, the action is ready. That is the reason the incident commander and technical lead are separate roles.

## Write the Report as You Go

The investigation record is not paperwork produced afterwards; it is the working artefact of the analysis, and writing it during the incident rather than after changes its quality substantially.

A running record holds four things: the timeline of observed events with sources, the facts established with the evidence for each, the interpretations currently believed with their confidence, and the open questions with who is chasing them. Written this way it doubles as the handover document when a shift changes, which serious incidents always outlast.

It also protects against a specific and common distortion. Memory reconstructs an investigation as more orderly than it was, so a report written a week later tends to present the conclusion as though it were obvious from the start, which conceals the false trail that cost four hours and the gap in telemetry that caused it. Those are exactly the details the post-incident review needs, and they are the first things to disappear.

## Your Turn

Take the 02:20 object-store alert and write down the five facts you would collect before calling it an incident: the identity, the source location, the exact time window, the objects accessed and their classification, and any permission change in the preceding hours.

Then write two competing explanations, one benign and one hostile, and for each name a single piece of evidence that would weaken it. This is the step that prevents the first theory becoming the only theory.

Now do the preservation exercise. List, in order, the first three actions you would take on the affected identity and resources, and beside each write what evidence that action destroys and how you would capture it first.

Finally, assign a severity and justify it in terms of business impact rather than volume. Four thousand objects of public marketing material and four thousand identity documents produce the same alert and very different incidents, and being able to tell them apart quickly is what the classification work was for.
