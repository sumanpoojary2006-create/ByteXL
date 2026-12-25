## Introduction

A user connected to the corporate network can reach dozens of internal services, because the network location itself is treated as proof of trust.

That was defensible when the network had a clear edge and everyone inside it was an employee at a desk. It is not defensible now. If the laptop is stolen, or infected, or belongs to a contractor, or is connecting through a home router, the attacker inherits the same reach. The network connection says nothing about who is operating the device or whether the device is healthy.

Zero Trust starts from a different assumption: being inside does not make a request safe. Each significant access decision is evaluated using the identity, the device or workload, the resource requested, the current context, and whatever risk signals are available.

**Definition:** `Zero Trust` is a security model that evaluates identity, device, resource, context, and policy on each access request, rather than granting implicit trust based on network location.

![A stolen laptop inherits broad access when network location is trusted, while per-request verification limits its reach](./images/02_intro_inside_not_identity.png)

## "Never Trust" Is a Misleading Shortcut

Any working system trusts something. It trusts an identity provider, a device certificate, a signed workload token, a hardware root of trust.

What Zero Trust changes is that trust becomes **explicit, narrow, and re-evaluated**, rather than inherited from a broad network zone and held indefinitely. The question moves from "is this request coming from inside?" to "which specific thing am I trusting here, on what evidence, and for how long?"

That reframing has a practical consequence. Every place your design currently says "internal" is a place where trust is implicit and unbounded, and each one is a candidate for replacement with a decision that can be stated.

## Policy Built From Five Inputs

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pillar</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Decision input</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example control</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who or what is requesting?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Phishing-resistant authentication, short-lived workload identity</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Device</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is the endpoint healthy and managed?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Posture check for patch level, disk encryption, management enrolment</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is being accessed, and how sensitive is it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application-level policy tied to data classification</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Context</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is this consistent with normal behaviour?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Risk-based challenge on new country, impossible travel, unusual hour</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Telemetry</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What happened during and after?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Session monitoring, continuous re-evaluation</td>
    </tr>
  </tbody>
</table>

An employee opening payroll may need a managed device, phishing-resistant authentication, and a role permitting payroll access. The same employee from an unrecognised device in a new country may be challenged again or refused. A background service uses a short-lived workload identity issued by the platform, not a password sitting in a configuration file.

That last case matters more than it appears. Machine identities outnumber human ones in most cloud estates by a wide margin, and they are usually the weakest link, because they authenticate with long-lived secrets that never expire and nobody rotates.

![A Zero Trust policy engine evaluates identity, device health, resource sensitivity, context, and risk on every request](./images/02_concept_zero_trust_policy.png)

## Migrate One Access Path at a Time

Zero Trust fails as a programme and succeeds as a sequence of migrations. The reliable approach takes one sensitive resource and does it properly.

1. Choose one critical resource and inventory every human, workload, device, and service that currently reaches it. The inventory is usually larger than expected, and that discovery alone justifies the exercise.
2. **Observe real access before changing policy.** Run in monitoring mode and record what actually happens, because the dependencies nobody documented will otherwise be discovered by breaking them.
3. Strengthen identity and device or workload posture, then replace broad network reachability with a resource-level decision.
4. Issue least-privilege, short-lived access, and re-evaluate during the session where the risk justifies it.
5. Monitor both allowed and denied activity, remove obsolete exceptions, and only then take the pattern to the next resource.

Step two is the one teams skip and the one that determines whether the migration is completed or abandoned after the first outage.

## Failures That Preserve Implicit Trust

Zero Trust is unusually prone to being adopted in name only, because several of its components can be bought and installed without changing the underlying assumption.

Renaming the VPN does not remove implicit trust. Requiring multi-factor authentication once at login does not either, since the session that follows may last a week and carry the same broad reach as before. Installing a policy engine while leaving a broad allow rule in place moves the perimeter rather than removing it.

Four specific patterns recreate the perimeter inside the new architecture: broad exceptions granted during migration and never revisited; shared service identities used by many workloads, so the identity no longer identifies anything; long sessions that are never re-evaluated; and missing telemetry on denied requests, which means nobody notices the policy is wrong until users complain.

The honest test is to pick one sensitive resource and ask what would happen if an attacker had a valid employee credential and a compromised laptop. If the answer is that they reach the resource, the network is still doing the trusting.

## The Network Still Matters, Just Differently

A common misreading is that Zero Trust makes network controls irrelevant. It does not. It demotes the network from being the basis of trust to being one control among several, and in that role it remains valuable.

**Microsegmentation** is the network's contribution: instead of a large internal zone where everything can reach everything, workloads are permitted to talk only to the specific peers they need. The payment service can reach the payment database and nothing else. A compromised web server cannot reach the finance systems, not because it lacks credentials, but because no route exists.

This is defence in depth applied to the network layer, and it is what limits the blast radius when an identity-layer control fails, which it eventually will. The two layers cover each other: identity policy stops an attacker who has network access, and segmentation stops an attacker who has credentials.

In cloud environments this is unusually achievable, because security groups, network policies, and service meshes express these rules as configuration rather than as physical topology. The practical starting point is to identify what your most sensitive workload actually communicates with, which is usually a handful of destinations, and deny the rest.

## What Zero Trust Costs

Being honest about the costs is what makes an adoption plan credible, and there are four.

**Latency and dependency.** Every access decision requires a policy evaluation, which means the policy service is now in the critical path of everything. It must be highly available, and you must decide what happens when it is not, which is the fail-open or fail-closed question from the previous lesson arriving in its sharpest form.

**Operational complexity.** Policies expressed across identity, device, resource, and context are harder to reason about than a network diagram. Debugging why a legitimate request was denied is a genuine and recurring task, which is why telemetry on denied requests is not optional.

**User friction, if designed carelessly.** Re-authentication at every step trains users to approve prompts without reading them, which creates the fatigue attacks the authentication lesson described. Good implementations are mostly invisible and challenge only when risk signals justify it.

**Migration risk.** The observation phase exists because the alternative is discovering undocumented dependencies by breaking them in production.

None of these is a reason not to adopt it. They are reasons to adopt it one path at a time, with the observation step, rather than as a platform-wide switch.

## Machine Identity Is Where the Work Actually Is

Most Zero Trust programmes begin with employees because that is where the visible risk sits, and most of the remaining exposure afterwards is machine-to-machine.

The numbers explain why. A mid-sized cloud estate typically has tens of human identities and thousands of non-human ones: service accounts, workload roles, CI identities, integration credentials, API keys issued to partners. They authenticate constantly, they rarely rotate, and they are frequently over-permissioned because narrowing them requires knowing what they call, which nobody has recorded.

Three moves address this and are worth sequencing deliberately. Replace static keys with **platform-issued workload identity**, so credentials are short-lived and never stored. Give each workload **its own identity rather than a shared one**, because a shared service account tells you nothing about which of eleven systems performed an action. And **derive permissions from observed usage**, using access analysis to compare granted permissions against actual calls over ninety days, then removing the difference.

The third of these is often the single largest reduction in blast radius available in a cloud environment, and it requires no new technology, only the discipline to act on data the platform already produces.

## Measuring Whether Trust Is Actually Explicit

Zero Trust programmes are unusually hard to assess, because the vocabulary can be adopted without the substance. Four measures cut through it.

**Proportion of access paths evaluated per request**, rather than granted by network position. This is the definitional measure and it should rise over time toward the sensitive resources that matter most.

**Median session lifetime for privileged access.** Long sessions are inherited trust with extra steps, and a falling median indicates real re-evaluation.

**Number and age of broad exceptions.** Migrations create temporary allowances, and the ones that survive a year have become the new perimeter.

**Denied-request telemetry coverage.** If you cannot see what is being refused, you cannot tell whether policy is correct or whether users are quietly working around it.

Taken together these answer the question a sceptical executive should ask: what can an attacker with a valid employee credential and a compromised laptop reach today, and is that number smaller than it was six months ago?

## Your Turn

Choose one sensitive resource you know, such as payroll, an administrative dashboard, or a production database.

List everyone and everything that currently reaches it, including automation, and note for each what grants that access today. Where the answer is a network position or a shared credential, you have found implicit trust.

Then rewrite the rule. Replace "connected to the company network" with explicit checks on identity, device or workload posture, the resource itself, and context. Write the policy as a sentence a colleague could implement.

Finally, add the part most designs omit: name one condition that should revoke or challenge access **during** an active session, not merely at the start. A device falling out of compliance, a role being removed, a session running past a maximum age, or an impossible-travel signal are all reasonable answers, and choosing one is what separates continuous evaluation from a stricter login.
