## Introduction

A legal services company switches on a web application firewall in front of its client portal on a Monday morning. The managed rule sets are enabled with default settings, in blocking mode, because blocking is the point.

By Monday afternoon the support queue has forty-one complaints. Clients cannot submit case notes. A paralegal describing a property dispute uses the phrase "select the option or drop the claim" and the request is refused. Another uploads a document whose filename contains an apostrophe. A third writes a note containing an angle bracket, and a fourth simply pastes text from a word processor that includes characters the rules dislike.

By Tuesday the firewall is switched off entirely, and the company's position is now worse than it was on Sunday, because there is a documented decision that the firewall breaks the business, and nobody will be permitted to try again for a year.

Nothing here was a product failure. The rules did exactly what they were written to do, which is to refuse requests containing patterns that resemble database injection and script injection. The failure was procedural: an inspection control was placed in the path of real users, in blocking mode, with generic rules, on a system whose users legitimately write sentences that look like attacks.

This lesson is about the controls that examine the content of traffic rather than merely its addresses and ports, and about the deployment discipline without which they get switched off. **Firewalls and intrusion detection and prevention systems** are the layer above security groups.

**Definition:** A `layer 7 firewall` inspects the content of application traffic, not merely its source, destination, and port. An `intrusion detection system` observes traffic and raises alerts. An `intrusion prevention system` sits in the path and blocks what it detects. A `web application firewall` is a layer 7 firewall specialised for HTTP.

![A legal-services company replaces a disruptive day-one WAF block with an observe, tune, test, and gradual-block rollout](images/04_intro_waf_rollout.png)

## What Security Groups Cannot See

The previous lesson's controls decide whether a packet may travel from A to B on a given port. They are fast, simple, and blind to content.

A security group permitting HTTPS to your web server permits every HTTPS request, including one carrying a database injection attempt in a form field, a path traversal in a URL, or an exploit for a vulnerability announced this morning. From the security group's perspective, all of it is port 443 traffic to a server that accepts port 443 traffic.

Layer 7 inspection exists to answer the next question: given that this connection is permitted, is what it carries acceptable? That requires understanding the protocol, parsing the request, and comparing it against knowledge of what attacks look like, which is why these controls are more expensive, more useful, and considerably more prone to being wrong in both directions.

## Detection and Prevention

Two words that name a genuine decision rather than a product tier.

An `IDS` observes a copy of the traffic and raises an alert. It cannot break anything, because it is not in the path. Its cost is that it tells you about an attack that already succeeded.

An `IPS` sits inline and drops what it judges malicious. It can stop an attack in progress. Its cost is that a false judgement is an outage, and it becomes a component whose own failure affects availability.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Consideration</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Detection only</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Prevention inline</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cost of a false positive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A wasted investigation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A blocked customer, as on that Monday</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cost of a false negative</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The attack proceeds unseen</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The attack proceeds unseen</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effect on availability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">None</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Becomes a dependency and a possible bottleneck</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sensible starting point</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Always; run here first</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">After tuning, rule by rule</td>
    </tr>
  </tbody>
</table>

The last row is the whole remedy for the legal company. Every serious deployment of an inspection control begins in detection mode, sometimes called count mode, where the system reports what it would have blocked while blocking nothing. You then read those reports for two to four weeks, identify which rules fire on legitimate traffic, tune or disable those, and promote rules to blocking individually once they are quiet.

The rules that would have refused the paralegal's sentence would have appeared in the first day's report, and the correct response, which is to disable that specific rule for that specific form field, takes ten minutes. Deployed in the right order, this is a routine tuning exercise. Deployed in the wrong order, it becomes a business incident and a lost year.

![Network firewall, WAF, IDS, and IPS controls are positioned according to what they inspect and whether they detect or block](images/04_concept_ids_ips_waf.png)

## How Detection Works, and Why It Misses Things

Two approaches, with different blind spots.

`Signature-based` detection compares traffic against patterns of known attacks. It is precise, explainable, and produces few false positives on well-written signatures. It cannot detect anything nobody has written a signature for, which includes novel attacks and, importantly, familiar attacks in unfamiliar wrappings. Attackers routinely alter encoding, casing, and structure specifically to slip past pattern matching, which is why signature evasion is its own field.

`Anomaly-based` detection learns what normal looks like and reports deviations. It can catch things nobody has seen before. It produces far more false positives, particularly in environments that change constantly, which is every cloud environment, and it requires a baseline period during which the environment must actually be clean.

Real systems combine both, and increasingly add a third input that matters more in cloud environments than either: behavioural analysis of the control plane. A workload identity that suddenly enumerates every storage bucket, an access key used from a country you have no presence in, an instance that begins communicating with an address associated with mining pools. Provider services such as GuardDuty, Defender for Cloud, and Security Command Center do exactly this, and they detect the intrusion stages from Module 1 that network inspection cannot see.

That is a genuinely important point for a cloud course. In a traditional data centre, network inspection was the primary detection surface. In a cloud, a great deal of an attacker's activity happens through the provider's API rather than across your network, and no packet inspection will ever see it. The API audit log is the more valuable telemetry, which is where Module 5 begins.

## Web Application Firewalls

A `WAF` is the layer 7 control most teams meet first, because it sits in front of anything with a web interface.

It protects against the common categories of application attack: injection, cross-site scripting, path traversal, and known exploits against popular frameworks. Providers supply managed rule groups that are updated as new attacks appear, which is real value: when a serious vulnerability in a widely used component is announced on a Friday, a WAF rule blocking the exploit pattern is often available before you can patch, and it buys you the weekend.

Three capabilities beyond pattern matching are worth knowing because they are frequently the more useful ones.

**Rate-based rules** limit how many requests a single source may make in a period, which mitigates credential stuffing against a login endpoint and scraping against a search endpoint. This is often the highest-value rule a WAF provides, and it produces almost no false positives when the threshold is set sensibly.

**Bot management** distinguishes automated traffic from human traffic, permitting the search engines you want and refusing the scrapers you do not.

**Geographic and reputation filtering** refuses traffic from countries where you have no users, or from addresses currently associated with attacks. This is crude, and it removes a great deal of untargeted background noise.

The essential caveat is one that people avoid stating: **a WAF is a mitigation, not a fix.** It reduces the exploitability of a vulnerability in your application; it does not remove the vulnerability. An organisation that responds to an injection finding by adding a WAF rule and closing the ticket has bought time and called it a solution. The rule is the right immediate action, and the code change is the actual remedy.

## Egress Inspection

Chapter by chapter this unit has argued that outbound traffic deserves attention, and layer 7 inspection is where that becomes practical.

Security groups filter egress by address, which is awkward when the legitimate destination is a service whose addresses change constantly. Cloud-native firewalls solve this by filtering on domain name: permit `*.ubuntu.com` and `api.paymentprovider.com`, deny everything else. This is far easier to express and far easier to review than a list of address ranges nobody can verify.

The security value is high because it targets the stages of an intrusion that come after the initial compromise. An attacker who has code execution must still reach their infrastructure to receive instructions and to send data out. A workload whose outbound traffic is restricted to four named domains makes both steps loud and difficult, and every denied outbound connection is a high-quality alert, because legitimate software rarely tries to reach a destination it has no business with.

`Data loss prevention` at the network layer extends this by inspecting outbound content for sensitive patterns, and it is discussed properly in Module 4.

## The TLS Inspection Question

An honest complication. Most traffic is encrypted, and an inspection device cannot examine what it cannot read. To inspect encrypted traffic, the device must terminate TLS, examine the content, and re-encrypt, which means installing a trusted certificate authority on every client so that the interception is accepted.

This works and it carries real costs that deserve to be weighed rather than assumed.

You have created a device that holds every session in plain text, which is a concentration of sensitive data and a high-value target in its own right. You have introduced a component whose failure breaks all traffic. You may violate the expectations, and in some jurisdictions the rights, of the people whose traffic is being read, particularly for anything personal or medical. And certificate pinning in some applications will simply break.

The proportionate position for most organisations is to inspect selectively: examine outbound traffic from server workloads, where there is no personal browsing and the exfiltration risk is highest, and leave user traffic to endpoint controls that see the content before it is ever encrypted. Blanket interception of everything is a decision that requires a legal conversation, not just an architectural one.

## Placement and the Cost of Being Everywhere

Layer 7 inspection is expensive in money and in latency, so where you put it matters.

A sensible arrangement places a WAF at the internet edge in front of public applications, a cloud-native firewall at the egress boundary of each environment for domain filtering, and provider threat detection across all accounts, since that last one is cheap and requires no path changes. Inspection between every pair of internal services is usually not worth the cost, and microsegmentation with identity from the previous lesson does that job more cheaply.

The final constraint is human. Every one of these systems produces alerts, and an unread alert is worth nothing. An environment generating four thousand alerts a day, where the team can investigate twenty, has effectively no detection at all, and the intrusion that matters will be in the unread pile. This is why tuning is not an optional refinement but the difference between a control and a decoration, and it is the subject Module 5 takes up in earnest.

## Your Turn

Take an application you know that accepts text from users: a support form, a college feedback page, a comment box.

Write down five things a legitimate user might type that a naive injection rule would flag: sentences containing SQL keywords, code snippets in a bug report, apostrophes in names, angle brackets in a mathematical expression. This is the legal company's Monday, reconstructed before it happens.

Now write a deployment plan for a WAF in front of that application, in five steps. Say which mode you would start in, how long you would observe, which report you would read, what your criterion would be for promoting a rule to blocking, and what you would do on the day a rule blocks a real customer despite your care. That last step is the one that keeps the firewall switched on, because there will be such a day.

Finally, answer this. If you could deploy only one of these three controls, which would you choose for a small company running a customer portal: a WAF at the edge, egress domain filtering on the application tier, or provider threat detection on the control plane? Argue for your choice in three sentences. There is a defensible case for each, and the argument you construct will tell you more about your own threat model than the answer does.
