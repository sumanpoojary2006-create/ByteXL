## Introduction

A security team is told that an employee's credentials were phished on a Tuesday. They have millions of cloud events. What they cannot do is answer the only question that matters: what did the attacker touch?

The obstacles are all mundane. The sign-in event records a username; the resource-change events record a role session identifier, and nothing connects the two. Timestamps come from three sources in two formats, one of them in local time with no offset, so ordering events across services requires arithmetic and guesswork. The storage service that holds the customer exports had data-access logging switched off, because it is off by default and nobody enabled it. And the load balancer logs, which would show whether anything was exfiltrated, were retained for seven days, and the investigation began on day nine.

None of these is a sophisticated evasion. The attacker did nothing to hide. The team simply never designed the logging to answer questions, only to produce records.

**Definition:** A `logging architecture` defines which events are produced, how they are collected, transported, stored, protected, and retained, so that specific operational and security questions can be answered after the fact.

![A phishing investigation fails because identities do not correlate, timestamps disagree, data-access logs are off, and needed records expired](./images/01_intro_logs_without_answers.png)

## Design Backwards From the Questions

The mistake is to start from what the platform emits and hope it proves useful. The discipline is to start from the questions you will need to answer under pressure, then work out which events answer them.

A short list of questions carries most of the value:

- Who authenticated, from where, using what method, and did it succeed?
- What did that identity do afterwards, across every service?
- Who changed this security control, and when, and to what previous value?
- Who read this sensitive data, and how much of it?
- What talked to what over the network, and was it allowed?
- Did anything leave, and how much?

Each question implies specific events with specific fields. The third requires control-plane logs retained beyond the change window. The fourth requires data-access logging, which is separate from control-plane logging on every major provider and off by default on most storage services, because it is high volume and therefore costly. The team above failed the fourth question for exactly that reason.

Writing these questions down before configuring anything is the highest-value hour in this chapter, and it converts logging from a storage problem into a design problem.

## The Layers, and What Can Go Wrong in Each

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Purpose</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What good looks like</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Common failure</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Source</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Produce useful events</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Structured fields, UTC timestamps, a stable identity field</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data-access logging off by default</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Transport</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Move events reliably</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Encrypted, buffered, delivery monitored</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Silent agent failure nobody alerts on</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Store</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Preserve evidence</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separate account, append-only, deletion denied</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Logs writable by the accounts they describe</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Analyse</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Find meaningful activity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Queries and detections built on normalised fields</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data present but unjoinable</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Govern</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Control lifecycle and cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Retention by risk, tiered storage, access reviewed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Seven-day retention discovered on day nine</td>
    </tr>
  </tbody>
</table>

## Correlation Is the Property Everything Else Serves

The team's central failure was that their events could not be joined, and this is worth treating as the primary design requirement rather than a detail.

Two fields make correlation possible. **A common time base**, meaning every event timestamped in UTC with sub-second precision, because reconstructing a sequence is the core investigative act and local timestamps make it unreliable. And **a stable identity field** carried through every layer, so that a sign-in, an assumed role, an API call, and a data read can be tied to one actor.

In cloud environments the join key is usually the role session name or the request identifier the provider assigns. Ensuring your applications propagate that identifier into their own logs, rather than logging only their internal user ID, is a small change that transforms investigations. It is the same correlation-identifier idea that appears in observability practice generally, applied to a security purpose.

Normalisation should preserve the original event alongside the normalised copy. Parsing is lossy and parsers have bugs, and during a serious investigation you will want the raw record.

![Logging is designed backwards from investigation questions into normalized, protected, retained, and searchable event sources](./images/01_concept_logging_backwards.png)

## Protect the Logs From the People They Describe

An attacker who reaches an account with sufficient privilege will delete or disable logging, and this is routine rather than exceptional. If logs live in the same account as the workload, they share the workload's compromise.

Three controls address it. Send logs to a **dedicated security account** in a separate trust boundary, where workload administrators have no permissions at all. Make the archive **append-only** using object lock or equivalent retention settings, so that even the security account cannot delete within the retention window. And **alert on the logging pipeline itself**, because the disabling of a log source is one of the highest-fidelity security signals available and almost nobody watches for it.

That last point deserves emphasis. A rule that fires when audit logging is turned off, a log destination is changed, or a delivery stream stops, has an extremely low false-positive rate and catches an attacker at the moment they attempt to blind you.

## Retention and Cost Are a Security Decision

Logging is expensive, and the expense is what drives the seven-day retention that ended the investigation. Pretending cost is not a factor produces a design that finance later trims without consulting security.

The workable approach is tiering by question. High-value, low-volume events, identity and control-plane activity, are retained for a year or more because they answer the questions that arise late. High-volume, lower-value events, flow logs and verbose application logs, are kept hot for weeks and then moved to cheap archival storage where they are slow to query but still available.

The number that should drive the decision is your realistic **detection latency**: the median time between a compromise beginning and someone noticing. Industry figures for that interval are routinely measured in weeks. **Retention shorter than your detection latency guarantees that your most serious incidents will be uninvestigable**, which is the single most useful sentence to bring to a budget conversation.

## What Good Looks Like: Reconstructing the Tuesday

It helps to see the destination. With a working architecture, the phishing investigation that opened this lesson becomes a sequence of queries answered in minutes rather than an admission of defeat.

The analyst begins with the compromised username and finds the sign-in event: time, source IP, whether MFA was satisfied, and the session identifier issued. That session identifier is the thread everything else hangs from.

She queries control-plane logs for that session identifier and gets an ordered list of every API call the attacker made, across every service and region, with the resource each one touched. She sees a role assumed, a policy read, an attempt to create an access key that was denied, and a successful read of a parameter store entry.

She queries data-access logs for the storage buckets that session touched, and learns whether objects were listed only or actually read, and how many. She queries network flow logs for the workloads involved and sees whether data left toward an unfamiliar address, and roughly how much.

She then queries the same session identifier across a longer window to establish first and last activity, which bounds the incident, and queries the identity logs for other sessions from the same source IP to find out whether other accounts were affected.

Five queries, one join key, one time base. The difference between this and the opening scenario is not tooling budget or headcount. It is that someone decided in advance which questions had to be answerable and made sure the events carried a common identifier and a common clock.

Worth noting what this also gives you: the ability to state confidently what did **not** happen. Being able to tell a regulator or a customer that the attacker listed a bucket but read nothing from it is worth a great deal, and only complete logging supports a negative claim. Absence of evidence is only evidence of absence when you know the logging was on.

## Two Details That Break Investigations

Two small technical points cause disproportionate damage, and both are cheap to fix in advance and expensive to fix afterwards.

**Clock synchronisation.** Every host and service must synchronise to a reliable time source, and every log must record time zone explicitly. A host whose clock drifted by forty seconds puts its events in the wrong order relative to everything else, and an investigator reconstructing a sequence will draw a wrong conclusion about cause and effect. Managed cloud services handle this for you; anything you run does not necessarily.

**Truncation and sampling.** Many logging pipelines silently truncate large fields or sample high-volume events to control cost. A request body cut off at 1,024 characters loses exactly the part an investigator needs, and sampled flow logs answer questions about volume while being unable to confirm whether one specific connection occurred. Both are legitimate cost controls and both must be known, because an analyst who does not know the data is sampled will read absence as evidence.

## Your Turn

Take a system you have access to and pick one of the six questions above, ideally "who read this sensitive data".

Try to answer it for a specific resource and a specific day last month. Note exactly where you get stuck: the log that was not enabled, the field that does not exist, the retention that expired, the two systems whose identifiers do not match. Each blockage is a design finding, and finding them now costs an afternoon rather than an incident.

Then check your protection posture with two questions. Could an administrator of the workload account delete the logs describing their own actions? And is there an alert that fires if logging stops?

Finally, write down your retention period for identity events and your honest estimate of how long a quiet compromise would go unnoticed in your organisation. If the second number is larger than the first, you have found the gap that decided this lesson's opening scenario, and the next lesson looks at the specific services that produce these records.
