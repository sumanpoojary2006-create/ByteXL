## Introduction

A cloud incident begins overnight, and within ten minutes the response has stalled on a disagreement rather than on a technical problem.

One engineer wants to shut down the affected account immediately. Another warns that doing so will interrupt customer payments and destroy the evidence explaining how the attacker got in. A third has already revoked a set of credentials without telling anyone, which means the timeline everyone is reading is now partly wrong. Nobody knows who is allowed to make the final call, so the team waits for a director who is asleep.

This is not mainly a technical failure. It is a coordination failure, and it is the ordinary shape of a badly handled incident. Under pressure people have less time, worse information, and more at stake than usual, which is precisely when inventing a decision-making process goes badly.

**Definition:** An `incident response framework` defines the coordinated preparation, detection, analysis, containment, eradication, recovery, and learning activities for handling a security incident, together with the roles and decision authority that make those activities possible under pressure.

## Decisions Need Owners Before the Incident

Think of the framework as the emergency plan for a building. It does not predict where a future fire will start. It establishes alarms, exits, responsibilities, and communication rules so that nobody has to invent them while smoke is filling the room.

The framework assigns roles, severity levels, escalation paths, communication channels, legal and privacy coordination, evidence practices, and decision authority. Cloud response adds two things a traditional plan omits: provider contacts, and the account-level actions each role is permitted to take.

Four roles carry most of the weight, and each needs a named alternate because incidents do not respect holidays.

- The **incident commander** owns the response and makes the final call. Critically, this person coordinates rather than investigates; a commander who is also debugging stops commanding within twenty minutes.
- The **technical lead** directs the investigation and the hands-on work.
- The **communications owner** handles internal updates, customers, and, where relevant, regulators, so that responders are not writing status emails.
- The **legal and privacy contact** determines notification obligations, which start their clocks early, as the GDPR and HIPAA lessons showed.

The single most valuable sentence to write down in advance is who may authorise an action that will interrupt customers. In the opening scenario that sentence did not exist, which is why the response waited.

![An overnight cloud response stalls because priorities, actions, communication, and decision authority are misaligned](./images/01_intro_response_coordination_failure.png)

## Severity Decides Who Wakes Up

A severity scale exists to convert a judgement into a predictable response, and it should be defined by business impact rather than by technical interest.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Severity</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical trigger</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Response</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Critical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confirmed loss of regulated data, or a business-stopping outage</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Commander appointed immediately, executives informed, legal engaged, clock started on notification</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>High</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confirmed compromise of a production identity or workload</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Full response team, out-of-hours engagement, containment within an agreed window</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Medium</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Suspicious activity with no confirmed access to data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Investigated in working hours, escalated if scope grows</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Low</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Policy violation or isolated failure with no attacker involvement</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Handled as routine work, tracked but not escalated</td>
    </tr>
  </tbody>
</table>

Two disciplines make a scale useful. **Severity must be reassessed as facts arrive**, upward and downward, because the initial classification is made with the least information. And **the scale must state what each level obliges**, since a level that changes nobody's behaviour is a label rather than a decision.

## Build the Response System Before It Is Needed

A **runbook** is a short set of instructions for a known situation, such as revoking a leaked cloud key or isolating a virtual machine. It should say what evidence to preserve first, which approvals are required, and how to verify the action worked.

Keeping an offline or independently protected copy matters more in cloud incidents than people expect. If the identity provider is compromised, the wiki holding your runbooks may be unreachable, and the chat platform where the team coordinates may be the thing the attacker is reading. Mature teams maintain an out-of-band channel and a set of break-glass credentials that are stored separately, monitored heavily, and tested quarterly.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Phase</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Primary goal</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example output</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prepare</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Build capability before it is needed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Roles, runbooks, break-glass access</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Detect and analyse</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confirm what is actually happening</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Incident timeline</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Contain</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Limit harm now</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Isolated workload, revoked session</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Eradicate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remove the cause and every way back</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Revoked persistence, patched weakness</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Recover</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Restore trusted operation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Validated service under heightened monitoring</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Learn</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Improve the system that allowed it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tracked corrective actions</td>
    </tr>
  </tbody>
</table>

The phases are a checklist of concerns rather than a strict sequence. Real incidents loop: analysis continues during containment, and containment often resumes when eradication uncovers a second foothold. A team that follows the list mechanically will contain before it understands scope, which reliably alerts the attacker while leaving them a way back.

![The incident response lifecycle is coordinated by named roles, severity, decision authority, provider contacts, evidence, and communication](./images/01_concept_incident_response_framework.png)

## Stand Up an Incident-Ready Operating Model

1. Assign an incident commander, technical lead, communications owner, and legal or privacy contact, each with a named alternate.
2. Define severity levels, escalation thresholds, and the account-level actions each role may authorise without further approval.
3. Store runbooks, emergency credentials, and a communication channel that survive the loss or compromise of your normal identity and collaboration systems.
4. Establish provider contacts and support entitlements in advance. Discovering during an incident that your support plan does not include an urgent response path is a common and avoidable delay.
5. Exercise a realistic scenario that forces an evidence-preservation choice and a containment decision with customer impact, then measure how long each step took.

## Failure Modes That Break Coordination

Response stalls in a small number of predictable ways, and each has a preventive answer.

Authority is unclear, so every decision escalates to one busy executive. Runbooks live only in a system the attacker may control. Provider contacts are missing or stale. The commander is also the best engineer, so the response loses either its coordination or its investigation. Everyone joins one call and nobody is writing anything down, which means the timeline has to be reconstructed afterwards from memory.

The last is worth a specific countermeasure: appoint a scribe. A running log of what was observed, what was decided, by whom, and at what time is the cheapest thing in incident response and the most valuable afterwards, both for the review and for any regulator who asks what you knew and when.

## Cloud Response Is Not Traditional Response

A plan written for on-premises infrastructure will fail in specific ways when applied to cloud, and the differences are worth naming because they change who acts and what is possible.

**The control plane is a new attack surface, and a new response surface.** An attacker with API access can create resources in regions you do not use, in accounts you forgot, without touching a single host. Correspondingly, your most powerful containment actions are API calls: revoking a session, detaching a policy, applying an organisation-level guardrail that denies an action across every account at once. Nothing equivalent existed in a data centre.

**Resources are ephemeral, so evidence disappears by design.** An autoscaling group replaces the instance you wanted to examine. A container exits and its filesystem is gone. This makes preservation a race in a way it was not when a compromised server sat in a rack until someone unplugged it, and it is why snapshot-first is a stronger habit here.

**You share the response with your provider.** For anything below your responsibility line, hypervisor, physical infrastructure, managed service internals, the provider investigates and you receive a report. You cannot examine their infrastructure and you should not plan to. What you can do is know your support entitlement, your escalation path, and the process for requesting logs or assistance, before you need them.

**Legal process may involve the provider.** If an incident becomes a law-enforcement matter, evidence held by the provider is obtained through their legal process, not by your team. Knowing this in advance prevents a day of confusion.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Traditional assumption</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cloud reality</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Consequence for the plan</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pull the network cable</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Detach a security group or apply a deny policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Containment is an API call, and needs pre-authorised permissions</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The server stays for forensics</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Instances are replaced automatically</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Snapshot before terminating; disable autoscaling first</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">We own every layer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The provider owns the layers below yours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Know your entitlement and escalation path in advance</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The blast radius is one machine</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Credentials reach every region and account</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scope must include the whole organisation, not one account</td>
    </tr>
  </tbody>
</table>

The fourth row is the one that most often surprises teams during their first cloud incident. A stolen credential is not bounded by a network segment, and the correct initial scoping question is which accounts and regions that identity could reach, not which subnet it was in.

## Exercising the Plan

A framework that has never been rehearsed is a document, and the gap between the two is discovered at the worst possible moment. Exercises come in three useful forms, in increasing cost and value.

A **tabletop** walks a scenario verbally with the people who would respond. It costs two hours and reliably exposes the coordination failures: nobody knows who declares an incident, two people believe they are the commander, the legal contact was never told they are the legal contact. Most organisations should run one before doing anything more elaborate.

A **technical drill** performs real actions in a non-production environment: revoking a session, isolating a workload, restoring from a snapshot. It tests whether the runbooks are accurate, and runbooks are almost always slightly wrong because the environment changed after they were written.

A **live exercise**, sometimes run as a purple team engagement, has someone perform an attack technique in a controlled way while the response operates for real. It is the only form that tests the whole chain, from log source to detection to alert to human decision, and it is where teams discover that the alert took forty minutes to arrive or contained too little to act on.

Measure four intervals every time: time to acknowledge, time to escalate, time to contain, and time to first communication. Those numbers, tracked across exercises, are the honest measure of whether the framework is improving, and they are considerably more informative than whether the exercise felt successful.

## Your Turn

Take the opening scenario, an administrator's cloud account creating unfamiliar resources across several regions, and write a one-page response plan for an organisation you know.

Name the incident commander, technical lead, communications owner, and legal or privacy contact, with an alternate for each. Then write the sentence the opening team was missing: who is permitted to take an action that interrupts customers, and does that permission change at 3 a.m.?

Add the escalation trigger, the first safe action, the evidence that must be preserved before that action, and the condition under which you would declare the incident contained.

Finally, test the plan's weakest assumption. Ask where your runbooks live and whether you could reach them if your identity provider were compromised. If the answer is that they are in the same system you would be locking down, you have found the gap that turns a manageable incident into a long one, and the next lesson deals with what happens before any of this begins.
