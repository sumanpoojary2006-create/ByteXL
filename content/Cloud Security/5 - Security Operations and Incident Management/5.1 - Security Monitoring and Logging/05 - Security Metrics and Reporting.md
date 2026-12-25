## Introduction

A board pack contains one security slide. It reports that 4.7 million attacks were blocked last quarter, up 12 percent.

A director asks a reasonable question: are we safer than we were last year? Nobody in the room can answer it. The 4.7 million is mostly automated internet background noise absorbed by a firewall that would have absorbed it regardless. The 12 percent increase reflects internet traffic, not the company's risk. The number is real, impressive, and entirely disconnected from any decision the board could make.

Meanwhile the facts that would answer the question are not on the slide. A quarter of production accounts have no logging enabled. The median time to fix a critical finding is ninety-one days. Two of the last three incidents were detected by a customer rather than by monitoring.

**Definition:** `Security metrics` are measurements chosen to support a specific decision about control coverage, risk exposure, detection quality, response performance, or investment.

![A board celebrates millions of blocked attacks while actionable coverage, remediation, and detection facts remain hidden](./images/05_intro_vanity_metric.png)

## The Test a Metric Must Pass

Before adopting any measure, ask what decision changes if the number moves. A metric that cannot complete that sentence is decoration, however impressive.

Blocked attacks fails immediately. If it doubles, nothing is done differently. If it halves, nothing is done differently. It measures the internet, not the organisation.

Median time to remediate critical findings passes. If it rises, the remediation process needs resourcing. If it falls below target, attention can move elsewhere. Someone owns it, and it has a target.

Four further properties make a metric usable: a **precise definition** that two people would compute identically, a **named owner**, a **target or threshold**, and a **trend** rather than a single value. A number without a target cannot be judged, and a number without a trend cannot be interpreted.

## Leading and Lagging, and Why You Need Both

**Lagging** metrics describe what already happened: number of incidents, business impact, records exposed. They are the outcomes that matter and they arrive too late to steer by, and in a good quarter they are all zero, which tells you nothing about whether you were protected or lucky.

**Leading** metrics describe the conditions that produce those outcomes: control coverage, patch latency, detection precision, proportion of accounts meeting the baseline. They move before incidents do and they can be acted on.

A programme reporting only lagging metrics can show a clean quarter while its coverage silently degrades. One reporting only leading metrics can show improving hygiene while incidents continue, which usually means it is measuring the wrong controls. Both together allow the honest question: our coverage improved and our incidents did not, so which of our assumptions is wrong?

![Useful security metrics begin with a decision and connect precise definition, owner, target, trend, threshold, and action](./images/05_concept_useful_security_metrics.png)

## A Set That Answers Real Questions

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question a leader asks</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Metric</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Why this one</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Are our controls actually deployed?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Percent of production accounts meeting the security baseline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Coverage gaps are where incidents start</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can we see what is happening?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Percent of required log sources reporting in the last 24 hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A blind spot invalidates every other control</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Do we fix what we find?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Median age of open critical findings</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Discovery without remediation is theatre</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Would we notice an attack?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Percent of incidents detected internally rather than externally</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The most honest measure of detection capability</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How fast do we respond?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Median time from detection to containment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where the response process actually stalls</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is our alerting usable?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Detection precision, and alerts closed without action</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Predicts whether alerts will be ignored</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Are we accepting more risk?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Number and median age of open policy exceptions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Exceptions are risk taken deliberately and then forgotten</td>
    </tr>
  </tbody>
</table>

The fourth row deserves particular attention. **The proportion of incidents you found yourself, rather than being told about by a customer, a researcher, or a regulator, is the least gameable measure of detection capability that exists.** It is uncomfortable, which is why it rarely appears on a board slide, and it is the number the director was actually asking for.

## Segment, or the Average Will Mislead You

An organisation-wide average hides exactly what matters. Ninety-two percent baseline compliance sounds strong until the missing eight percent turns out to be the payment environment.

Segment by criticality, by regulatory scope, and by business unit. Report the worst segment alongside the average, because risk concentrates rather than distributing evenly, and a single unprotected system holding regulated data outweighs a hundred compliant test environments. This is the p99 argument from performance work, applied to security posture.

## Reporting for the Audience

The same underlying data serves three audiences and must be shaped differently for each.

**Engineering teams** need specifics attached to owners: these four resources, this deadline, this fix.

**Security leadership** needs trends, coverage, and where capability is degrading, at enough resolution to reallocate effort.

**Executives and boards** need risk expressed in business terms, decisions they are being asked to make, and what will happen if they decline. A board slide should state the exposure, the ask, and the consequence of inaction. It should not contain 4.7 million of anything.

One discipline improves executive reporting more than any other: **report your limitations.** State where data is incomplete, where a definition changed, and where a number improved because measurement changed rather than because reality did. Credibility survives a bad number and does not survive a number that quietly changed meaning between quarters.

## Metrics That Backfire

Measurement changes behaviour, and security metrics are unusually easy to satisfy in ways that make things worse. Knowing the failure modes protects against selecting a metric that will be met precisely and pointlessly.

**Counting vulnerabilities closed** rewards closing easy ones. A team measured this way will fix a hundred low-severity findings on test systems and leave the critical one on the payment gateway, because the count improves either way. Measure the age of critical open findings instead, which cannot be gamed by volume.

**Time to close incidents** rewards closing them prematurely. If the metric is duration, the fastest path is to declare resolution before the root cause is understood. Pair it with the rate of reopened incidents or recurrence.

**Number of alerts investigated** rewards generating alerts. Any metric counting activity rather than outcome will be satisfied by more activity.

**Percentage of staff trained** measures attendance. Phishing simulation click rates measure something closer to behaviour, and even those distort if people learn to report everything without reading it.

**Patch compliance percentage** hides concentration. Ninety-eight percent compliance sounds excellent and may mean every unpatched system is internet-facing.

The general principle is Goodhart's observation: when a measure becomes a target, it stops being a good measure. Two defences work in practice. **Pair every efficiency metric with a quality metric**, so speed is always reported next to rework. And **rotate what you examine closely**, so that no single number becomes the sole thing anyone optimises.

There is also a reporting discipline worth adopting: when a metric improves sharply, investigate before celebrating. A sudden fall in critical findings more often means a scanner stopped running than that the estate got safer, and finding that out yourself is considerably better than being asked about it.

## Building the Reporting Habit

Metrics fail organisationally more often than they fail analytically, and three habits determine whether a set of measures survives past its first quarter.

**Automate collection or it will not happen.** A metric requiring someone to assemble a spreadsheet each month is reported enthusiastically twice and then quietly abandoned. Metrics derived from queries against the provider APIs, the posture management tool, and the ticketing system can be regenerated on demand, which also means they can be checked by anyone who doubts them.

**Report the same measures every period.** Changing the metric set each quarter destroys the trend, which is the only part that supports a decision. If a measure must change, publish both the old and new definitions for at least one period so the discontinuity is visible rather than hidden.

**Give every metric a narrative sentence.** A number without interpretation invites the audience to invent one. "Median age of open critical findings rose from 22 to 41 days because two engineers moved to the migration project" is a report. The same figure alone is a Rorschach test.

Finally, be deliberate about who the audience is for each measure, because the same number carries different meaning at different levels. A percentage of accounts meeting the baseline is a work queue for an engineering team, a coverage trend for security leadership, and, for a board, evidence about whether the security programme is keeping pace with the growth of the estate. Reporting one number to all three audiences without reframing it is why security reporting so often lands flat.

## Start With Three, Not Thirty

Organisations building a metrics programme frequently begin by listing everything measurable, which produces a report nobody reads and a collection burden nobody sustains.

Three metrics, chosen well and reported consistently for a year, are worth more than thirty reported twice. A defensible starting set is coverage of the security baseline across production accounts, median age of open critical findings, and the proportion of incidents detected internally.

Between them they answer whether controls are deployed, whether problems get fixed, and whether you would notice an attack, which are the three questions any reasonable executive is actually asking. Everything else can be added once these are trusted, automated, and acted upon.

## Your Turn

Take the board's question, are we safer than last year, and answer it for an organisation you know using five metrics.

For each, write the precise definition, the owner, the target, and, critically, the decision that changes if it moves. Discard any metric that fails the last test, however easy it is to collect. Most people discard their first two attempts, which is the exercise working.

Then compute the honest one: of the last several security issues discovered in your environment, how many were found internally by monitoring, and how many were reported by someone outside? That ratio is your detection capability, and it is frequently the first genuinely informative security metric an organisation produces.

Finally, write the one-slide version. State the exposure in business terms, the single decision you need, and what happens if it is declined. Then remove every number that does not support that decision. What remains is a security report, and the next chapter deals with what happens when the thing you are measuring actually occurs.
