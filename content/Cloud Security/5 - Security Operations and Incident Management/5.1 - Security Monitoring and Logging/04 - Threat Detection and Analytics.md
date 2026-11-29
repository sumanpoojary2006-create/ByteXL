## Introduction

At 02:14 a valid set of cloud credentials is used from an IP address in a country where the company has no staff. Over the next eleven minutes the session lists the secrets manager, reads four secrets, creates a new access key for a different user, and attaches an administrative policy to it.

Not one of those actions is unauthorised in the technical sense. The credential was valid. The permissions permitted every call. No malware ran, no vulnerability was exploited, and no signature matched anything.

This is what a cloud attack usually looks like, and it is why detection built around known-bad artefacts finds so little of it. The credential was legitimate; the *behaviour* was not. Everything in this lesson follows from that distinction.

**Definition:** `Threat detection and analytics` identify suspicious activity by applying rules, baselines, context, and sequence logic to telemetry, rather than by recognising known malicious files or addresses alone.

![A valid credential performs a suspicious eleven-minute sequence that creates persistent administrative access](./images/04_intro_valid_credential_behavior.png)

## Five Detection Methods and What Each Can See

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Method</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How it works</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Catches</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Misses</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Indicator match</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Compares against known bad hashes, domains, IPs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Commodity malware, known infrastructure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Anything novel; valid credentials</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Threshold</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Counts events in a window</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Brute force, mass download, enumeration</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Slow and low activity below the limit</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Sequence</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Looks for ordered steps</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attack progression such as access then persist then escalate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Steps split across long periods or accounts</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Anomaly</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Compares against a learned baseline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unusual location, volume, or timing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Activity inside normal range; needs tuning</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Risk scoring</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Combines weak signals with context</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attacks where no single signal is decisive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can obscure reasoning if weights are opaque</td>
    </tr>
  </tbody>
</table>

The 02:14 incident is invisible to the first method and obvious to the third and fifth. The sequence of *authenticate from a new location*, then *enumerate secrets*, then *create a persistent credential*, then *escalate privilege* is the classic progression, and each step alone is unremarkable while the ordered set is not.

## Context Is What Turns a Signal Into a Verdict

The most useful practical lever in detection engineering is not better algorithms; it is attaching context to events before evaluating them.

Five kinds of context repeatedly change the answer. **Who** the identity is, and whether it is privileged. **What** the resource is worth, using the classification labels from the data chapter. **Where** the request came from, and whether that is new for this identity. **When** it happened relative to normal working patterns. And **what happened before**, which is the sequence.

A read of one object by a service account that reads it hourly is nothing. The same read by a human account that has never touched it, from a new country, at 02:14, after a permission change, is an incident. The event is identical. Only the context differs, and detection that ignores context must choose between missing the second and alerting on the first.

This is also the argument for feeding classification tags and asset ownership into the detection pipeline. Tags applied for governance turn out to be the inputs that make security alerts prioritisable, which is a good example of one investment paying twice.

![Indicator matching, deterministic rules, behavioral baselines, sequence correlation, and risk scoring combine contextual signals](./images/04_concept_detection_methods.png)

## Writing a Detection That Survives Contact With Production

A detection is a small piece of engineering and deserves the same rigour as code. A workable specification has seven parts.

1. **Threat hypothesis.** One sentence: an attacker with stolen credentials creates a long-lived access key to maintain access after the session expires.
2. **Data required.** The exact sources and fields, confirmed to exist and to arrive within a known delay.
3. **Logic.** The rule or query, written against normalised fields.
4. **Expected volume.** How often this should fire in a normal week, estimated from historical data before deployment.
5. **Severity and enrichment.** What context raises or lowers priority.
6. **Response.** The first three actions, so the person woken at 02:14 is not improvising.
7. **Test.** A safe way to trigger it deliberately, so you can prove it still works next quarter.

The seventh is the one teams skip and the one that decays silently. Detections break when log formats change, when a source is renamed, when a field moves. A detection nobody has tested in a year is a belief, not a control, and the same argument from the auditing lesson applies here exactly.

## Baselines, and Why Anomaly Detection Disappoints

Anomaly detection is sold as the answer to novel attacks and delivers unevenly, for reasons worth understanding rather than discovering.

A baseline needs a period of observation, and if the environment was already compromised during that period, the compromise is baselined as normal. Cloud environments are also genuinely volatile: autoscaling, deployments, and new services produce large legitimate changes that look anomalous. And a rare event is not a malicious one, which is the fundamental limitation. Most anomalies are benign, so alerting on anomaly alone produces volume without precision.

Anomaly works best as an *input to risk scoring* rather than as an alert by itself. Unusual location alone is weak. Unusual location plus a privileged identity plus a sensitive resource plus an unusual action is strong. Combining weak signals with context is how the 02:14 sequence gets caught without drowning the team in alerts about employees working late.

## Detection Engineering as a Discipline

Two practices separate teams that improve from teams that accumulate rules.

**Map coverage to a framework.** MITRE ATT&CK, including its cloud matrices, provides a catalogue of adversary techniques. Mapping your detections onto it shows what you cover and, more usefully, what you do not. Most organisations doing this for the first time find heavy coverage of initial access and almost none of persistence and defence evasion, which is precisely the half of the 02:14 sequence that mattered.

**Purple teaming.** Have someone deliberately perform the technique in a controlled way and observe whether the detection fires, how long it took, and whether the alert contained enough for a responder to act. This tests the whole chain, from log source through pipeline to alert to human, which no amount of rule review does.

## Coverage Across the Attack, Not Just at the Front Door

Most organisations concentrate detection at initial access, which is the phase they can least reliably observe and the one an attacker passes through quickly. The 02:14 incident illustrates why depth matters more than the perimeter.

Detection opportunities exist at every stage, and later stages are frequently easier to detect with higher confidence:

- **Initial access.** Unusual sign-in location or device, impossible travel, MFA fatigue patterns. Noisy, because legitimate users travel.
- **Discovery.** Enumeration of secrets, roles, buckets, or instances. Distinctive, because ordinary applications rarely enumerate; they know what they need.
- **Persistence.** Creation of access keys, new users, or trust relationships. Low volume and high fidelity in most environments.
- **Privilege escalation.** A principal modifying its own permissions or attaching an administrative policy. Rare and almost always worth an alert.
- **Defence evasion.** Disabling logging, deleting trails, modifying detections. Among the highest-confidence signals available.
- **Exfiltration.** Large reads, unusual egress, snapshots shared to external accounts. Detectable when data-plane logging exists.

The pattern is that **discovery, persistence, and defence evasion produce the cleanest signals and receive the least attention.** An attacker who gets past initial access undetected will generate several high-fidelity events afterwards, and detecting the fourth step is far better than detecting nothing.

## Reducing False Positives Without Losing Recall

The instinct when a detection is noisy is to raise the threshold, which reduces alerts and reduces detection equally. Better techniques exist.

**Add context rather than raising thresholds.** Alert on secret enumeration by human identities only, excluding the service accounts whose job it is. The threshold is unchanged and the noise disappears.

**Allow-list precisely and temporarily.** Exclude a specific principal performing a specific action on a specific resource, with an expiry date, rather than excluding the action globally and permanently.

**Suppress duplicates, do not drop them.** Group repeated occurrences into one alert with a count, so the signal survives while the volume does not.

**Route by confidence rather than binary alerting.** High-confidence detections page someone; medium-confidence ones accumulate in a queue reviewed each morning; low-confidence signals feed risk scores and are never alerted alone.

That last mechanism is what makes weak signals usable. Unusual location alone never wakes anyone, and unusual location contributing to a risk score that crosses a threshold when combined with three other weak signals does.

## Detection Is Not Only Machines

Two human practices consistently outperform additional tooling, and both are cheap.

**Threat hunting** is a deliberate search for activity that no detection would have flagged, driven by a hypothesis rather than an alert. A hunter asks a question such as "which identities created long-lived credentials in the last ninety days, and can each be justified?" and works through the answers. Hunts find gaps in detection coverage as often as they find intrusions, and each gap found becomes a new detection.

**Feedback from responders to detection engineers** closes the loop that most programmes leave open. Every alert closed as a false positive carries information about why the logic was wrong, and every incident found by other means carries information about what the detections missed. Without a routine channel for that information, detection content ages in place while the environment changes around it.

## Your Turn

Take the 02:14 sequence and write the detection for one step of it, using the seven-part specification. Choose the creation of a long-lived access key, since it is high value and low volume in most environments.

Estimate its firing rate by asking how often that action legitimately occurs in your organisation per week. If the answer is often, that is itself a finding, because long-lived keys are a standing risk, and the detection has just told you something about your practices rather than about attackers.

Then take one existing detection you rely on and try to trigger it deliberately in a safe environment. Time how long the alert takes to arrive and read it as a responder would. Ask whether it tells you the identity, the resource, the action, and what to do next.

Finally, list your detections against the phases of an attack: initial access, execution, persistence, privilege escalation, defence evasion, and exfiltration. The phase with the fewest entries is where an attacker who is already inside will operate unobserved, and the next lesson is about reporting findings like that in a way that produces a decision.
