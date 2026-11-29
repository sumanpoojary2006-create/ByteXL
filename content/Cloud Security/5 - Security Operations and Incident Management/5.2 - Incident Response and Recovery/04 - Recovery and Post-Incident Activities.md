## Introduction

A compromised service has been rebuilt, the vulnerability is patched, and the application starts cleanly. The pressure to restore customer traffic is considerable.

Neither of those facts proves what matters. They do not establish that every stolen credential has been rotated, that no persistence mechanism survived the rebuild, that the data is intact, or that the team would notice if the attacker returned tomorrow.

Recovery is therefore not the act of turning the service back on. It is a decision that the service can be trusted again, and it should rest on evidence rather than on the strength of the pressure to resume.

**Definition:** `Recovery` restores trusted operation under heightened observation, while `post-incident activity` captures what the organisation learns and verifies that the resulting improvements are actually made.

![A rebuilt service must still prove credential rotation, persistence removal, data integrity, and return detection before traffic resumes](./images/04_intro_running_not_trusted.png)

## Recovery Gates Make the Decision Explicit

The useful device is a set of gates, each with a test and a piece of evidence. A gate that cannot be tested is an opinion.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Recovery gate</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Test</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Evidence</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identity is trusted</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every credential reachable by the attacker rotated, sessions revoked</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Credential inventory with rotation timestamps</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Workload is trusted</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deployed from a verified artefact by a verified pipeline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Build record and image scan result</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data is trusted</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity checks pass; restore point precedes the compromise</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Validation report naming the restore point</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The path is closed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The original attack path is retested and fails</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security test result, ideally by someone else</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Monitoring is ready</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A detection for this activity fires correctly</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exercise result showing the alert and its timing</td>
    </tr>
  </tbody>
</table>

The fourth gate is the one teams most often assume rather than test. Patching a vulnerability and confirming the exploit no longer works are different activities, and only the second is evidence.

The fifth matters because an incident tells you exactly what your detection missed. Restoring service without adding a detection for the technique that was just used against you wastes the most specific threat intelligence you will ever receive.

## Restore in Stages, With a Rollback Defined First

Gradual restoration reduces the cost of being wrong. A workable sequence is internal users first, then a small share of customer traffic, then full load, pausing at each step for long enough to observe.

Two rules make staging real rather than nominal. **Define the rollback criteria before traffic moves**, in the form of specific signals and thresholds, because deciding what counts as trouble while trouble is occurring produces hesitation. And **watch recurrence indicators at higher sensitivity than normal**, including privileged actions, new credential creation, and outbound volume from the affected systems, accepting more false positives than you usually would for a defined period.

Communication belongs in this phase too. Technical, business, legal, and customer-facing owners each need to know the current state and the residual risk, and the communications owner from the framework lesson exists so that responders are not writing these updates themselves.

![Evidence-based recovery gates lead into owned post-incident actions, due dates, retesting, and continuous learning](./images/04_concept_recovery_gates.png)

## The Review Looks at Conditions, Not People

**Blameless** does not mean that responsibility disappears. It means the review asks what conditions allowed an ordinary mistake to become an incident, rather than who made it.

The distinction is practical rather than sentimental. A review that concludes an engineer was careless produces no change, because the next engineer is also human. A review that concludes a permissive default, an unclear ownership boundary, a missing test, or an alert assigned to nobody allowed the mistake to matter produces changes the organisation can actually make.

Useful reviews tend to surface a consistent set of contributors:

- A control existed but had never been tested, so its failure was invisible.
- An alert fired and was closed as routine, because it had fired forty times before.
- Ownership of a system was ambiguous, so nobody was responsible for its patching.
- A temporary exception from two years ago had become permanent.
- The runbook existed but was wrong, because the environment had changed since it was written.

Each of these is a systemic finding, and each generalises beyond the specific incident, which is what makes them worth more than the immediate fix.

## Actions Must Be Verified, Not Merely Assigned

The most common failure of post-incident work is that corrective actions are recorded, assigned, and never verified. Six months later the same weakness produces the same incident, and the review of the second incident finds the action item from the first still open.

Three disciplines prevent it. Every action gets a **named individual** and a date, since actions assigned to a team are assigned to nobody. High-risk actions are **closed by retest**, not by a status update, using the same evidence standard as the recovery gates. And the register is **reviewed at a fixed cadence** by someone with the authority to reallocate effort, because the incident's urgency fades within a fortnight while the work usually takes longer than that.

It is also worth reporting the proportion of incidents whose corrective actions were completed on time, which is one of the more honest measures of whether an organisation learns.

## Closing an Incident Before Trust Is Restored

Recovery fails in recognisable ways. Full traffic returns because a patch was applied rather than because the path was retested. Rollback criteria are described as watching closely, which is not a criterion. Monitoring is unchanged, so a recurrence would be found the same way the original was, which was usually too late. And the review happens six weeks later, after the details have faded and the participants have moved on.

## Communication Is Part of Recovery

Technical recovery that is not communicated produces its own damage, and the audiences need different things at different times.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Audience</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Wants to know</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Frequency</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Common mistake</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Executives</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Business impact, residual risk, decisions needed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scheduled, predictable</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Technical detail nobody can act on</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Engineering teams</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Current state, what is safe to touch, what to watch</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Continuous</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Silence, so teams act on rumour</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customer-facing staff</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What they may tell customers, in approved words</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Before customers ask</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Staff improvising answers</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What happened, what it means for them, what to do</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Once facts are established</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Speculating early, then correcting</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Regulators</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Facts within statutory deadlines</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Per the obligation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Missing a clock that started at awareness</td>
    </tr>
  </tbody>
</table>

Two principles keep communication from becoming a second incident. **Say what you know, what you do not know, and when you will next update**, since a stated time for the next update removes most of the pressure for speculation. And **do not speculate about cause or scope in an early customer message**, because retracting an initial claim damages trust far more than the original incident usually does.

The notification clocks matter here. As the GDPR and HIPAA lessons established, obligations begin at awareness rather than at the completion of the investigation, which is why the legal and privacy contact is engaged during analysis rather than after recovery.

## The Cost of an Incident Is Mostly Not Technical

A final point that helps make the case for the preparation this chapter describes. The direct technical cost of an incident, engineer hours and infrastructure, is usually the smallest component.

The larger costs are the customer-facing work, the legal and regulatory response, the delayed roadmap while engineers respond and then remediate, the contractual consequences with customers who have security addenda, and the cost of the assurance work that follows. Organisations that quantify this after an incident generally discover that the preparation they declined to fund would have cost a fraction of the response they were then obliged to run.

## When an Incident Should Be Reopened

An incident is closed on the belief that the attacker is gone and the weakness is fixed. Both beliefs are testable afterwards, and a recurrence is evidence that one was wrong.

Four signals should reopen a closed incident rather than start a new one. Activity from the same attacker infrastructure or technique. Access from a credential that was supposed to have been rotated. A resource reappearing that was supposed to have been removed. Or a detection firing on the same path that was declared closed.

Treating these as new incidents is a subtle but consequential mistake, because it loses the connection to the original timeline and to the eradication work that evidently failed. The review of a reopened incident should ask specifically which eradication step did not achieve what it claimed, which is a far more useful question than starting again.

This is also the argument for a defined monitoring period after recovery, typically two to four weeks, during which detections relating to the incident are kept at heightened sensitivity and someone is explicitly responsible for watching them. Incidents are frequently declared closed at the moment the responders return to their normal work, which is exactly when a patient attacker becomes active again.

A final habit worth adopting: schedule a check on the corrective actions ninety days out, independent of whoever owns them. The action register is where post-incident work quietly dies, and an external date on a calendar is a cheap defence.

## What the Incident Tells You About Everything Else

The most valuable output of a serious incident is rarely the specific fix. It is the discovery that a class of weakness exists, and the discipline is to ask where else that class applies.

If a service account had permissions far beyond its need, the finding is not that one account was over-permissioned. It is that nothing in the process prevents that, so the question becomes how many other service accounts are in the same state, and what would change the process.

If an alert fired and was closed as routine, the finding is not that one analyst made a poor call. It is that the alert lacked the context needed to judge it, and the same is probably true of a dozen others.

Generalising each finding once, deliberately, turns a single incident into an improvement across the estate. Teams that skip this step fix the instance and meet the class again six months later in a different system, and the second review reads remarkably like the first.

## Your Turn

Take a service you know and write five recovery gates for it, covering identity, workload, data, the attack path, and monitoring. For each, write the specific test and the artefact that would prove it passed. If any gate's test is "the team believes so", rewrite it until it is something a sceptical colleague could check.

Then design the staged restoration. Name the stages, the observation period at each, and the exact signals and thresholds that would trigger a rollback. Write those thresholds as numbers.

Finally, take any past incident or outage you know of and write two findings about it: one that names a person, and one that names a condition. Then ask which of the two, if fixed, would prevent a recurrence caused by somebody else entirely. That comparison is the whole argument for blameless review, and the next lesson widens the frame from one service to the business that depends on it.
