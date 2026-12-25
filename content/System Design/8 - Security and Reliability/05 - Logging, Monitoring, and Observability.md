## Introduction

Aryan's team is told that checkout fails intermittently, and they have no way to investigate it.

The CPU charts are flat, which proves nothing, because the failure affects one request in forty and consumes no measurable resources. The logs contain the answer, spread across six services, in free text, with no shared identifier connecting the lines that belong to one customer's checkout. Each service logs its own internal user ID, and none of them match.

The data exists. Assembling it into the story of one failed checkout is impossible, which is the same as not having it.

**Definition:** `Observability` is the ability to understand a system's internal state from its external outputs, particularly for questions nobody anticipated when the system was built.

![A request traced across services versus a CPU chart that explains nothing](images/05_intro_aryan_broken_trail.png)

## Monitoring Answers Known Questions, Observability Answers New Ones

**Monitoring** checks conditions you predicted: is CPU above eighty percent, is the error rate above two percent, is the queue longer than a thousand. It is essential and it only ever answers questions somebody thought to ask in advance.

**Observability** is the property that lets you investigate a condition nobody predicted, which is where intermittent failures live by definition. If a novel question requires deploying new code to answer, the system is not observable.

The distinction is practical rather than semantic. Aryan's team has monitoring. What they lack is the ability to ask "show me everything that happened during this specific customer's failed checkout", which was not a question anyone anticipated.

## The Correlation Identifier Is the Highest-Value Thing Here

One mechanism does more than any other, and it is close to free.

Generate a unique identifier at the edge, attach it to every log line, and propagate it on every outbound call so downstream services attach it too. Six unrelated log streams become one readable story, and the investigation Aryan cannot perform becomes a single query.

Two details make it work. It must be **propagated across service boundaries**, usually as a header, or the trail breaks at the first hop. And application logs must include it alongside their own identifiers, because the internal user ID that differs per service is exactly what prevents correlation today.

This is the same idea as the incident-analysis join key from the security world, and it is worth doing before you need it, since it cannot be applied retroactively to logs already written.

## Four Signals, Four Different Jobs

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Signal</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Best used for</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Weakness</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Metrics</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Trends, alerting, dashboards</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Error rate, p99 latency, queue depth</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Aggregated, so it cannot explain one request</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Logs</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Detailed context for a specific event</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An authorisation decision and its inputs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Expensive at volume; useless without correlation</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Traces</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The path of one request across services</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which downstream span consumed the latency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Usually sampled, so a specific request may be missing</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Business signals</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether the system is doing its job</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Checkout completion rate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Lags the technical cause</td>
    </tr>
  </tbody>
</table>

The fourth row is the one most teams omit and the one that would have caught Aryan's problem on day one. Checkout completion falling from ninety-eight to ninety-four percent is unambiguous, customer-relevant, and visible long before anyone reports a bug. **A business signal is the most reliable indicator that something is wrong, because it measures the outcome rather than a proxy for it.**

![Metrics, logs, traces, and business signals answering different questions](images/05_concept_signal_types.png)

## Structure the Logs, and Never Use an Average

Two practices decide whether the data is usable.

**Log structured events rather than sentences.** A log line as key-value fields can be filtered, grouped, and aggregated. The same information as prose requires regular expressions that break whenever someone rewords the message.

**Report percentiles, not averages.** This is the Module 1 point arriving where it does the most damage. A checkout failing for 2.5 percent of requests is invisible in every average and obvious in an error rate broken down by endpoint. A p99 latency of twelve seconds hides completely behind a mean of three hundred milliseconds. Averages describe a customer who does not exist.

## Alert on Symptoms, Route Causes to Dashboards

The fastest way to make an alerting system useless is to alert on causes.

High CPU is a cause. It may or may not mean anything for users, and an alert that wakes someone at 3 a.m. for a condition no customer noticed teaches the team to ignore the channel. Then the alert that mattered arrives and is ignored too.

Alert on what customers experience: elevated error rate, latency past a threshold, a business signal moving, a queue backing up faster than it drains. Send causes to dashboards where someone investigating can find them.

Two supporting disciplines. Every alert needs a **documented response**, or the person woken up is improvising. And alerts closed with no action should be **counted and reviewed**, because a high rate is telling you the threshold is wrong rather than that the team is careless.

## Cost and Privacy Are Design Constraints

Observability data grows faster than the system that produces it, and two constraints must be decided deliberately rather than discovered.

**Cost.** Retain high-value, low-volume signals such as audit and control-plane events for a long time; keep high-volume signals hot for a short window and archive them. The retention that matters is measured against how long a problem typically goes unnoticed, since retention shorter than that guarantees the interesting incidents are uninvestigable.

**Privacy.** Applications leak sensitive data into logs more than anywhere else, because logging a full request body is the easiest possible debugging aid. That puts passwords, tokens, card numbers, and personal data into a system with broader access and longer retention than the database it came from. Redact by default in the logging layer, using known-sensitive field names, rather than relying on every call site to remember.

## Service Level Objectives Turn Reliability Into a Number

Aryan's team has no agreed definition of "working", which is why nobody noticed checkout degrading until customers said so.

A **service level indicator** is a measurement of something users care about: the proportion of checkout requests that succeed within two seconds. A **service level objective** is the target for it: 99.5 percent over a rolling thirty days. Together they convert reliability from an adjective into a number that can be reported, alerted on, and traded against other work.

The mechanism that makes this useful in practice is the **error budget**. If the objective is 99.5 percent, the remaining 0.5 percent is a budget that may be spent. Spend it and the team stops shipping features and works on reliability; leave it unspent and the team can take more risk, ship faster, and run bolder experiments.

That reframes an argument teams have constantly, between shipping and stability, as an arithmetic question with an agreed answer, rather than a recurring negotiation between people with different instincts.

## Instrument the Journey, Not the Server

The instinct when adding observability is to measure the infrastructure, because that is what the tooling offers by default.

The more useful frame is to start from a user journey and ask what would tell you it is failing. For checkout: the completion rate, the p99 latency of each step, the error rate per payment provider, and the queue depth of anything asynchronous in the path. Those four would have identified Aryan's problem, its scope, and probably its cause within a morning.

Infrastructure metrics remain worth collecting, and they belong on the dashboard an investigator opens after a symptom alert fires, rather than on the pager. The ordering principle is simple: **alert on the journey, investigate with the infrastructure.**

## Your Turn

Take a request in a system you know and try to follow one specific user's journey through the logs end to end. Note exactly where the trail breaks. That break is where a correlation identifier is missing, and it is the highest-value fix available to you.

Then classify your alerts as symptoms or causes, and count how many would wake someone for something no user would notice. That ratio explains how seriously the team currently treats a page.

Now name the one business signal that best represents your system working: completion rate, bookings per minute, messages delivered. Check whether it is measured and alerted on. If not, it is almost certainly the most valuable thing you could add this month.

Finally, look at what your application logs on an error path, and ask what a person with access to the log aggregation system could learn about a customer that they could not learn from the database. If the answer is anything, you have a privacy problem hiding inside a debugging convenience.
