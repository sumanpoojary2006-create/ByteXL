## Introduction

Anjali works at a travel booking company with two hundred engineers across fourteen teams, all committing to one codebase.

The release process is the problem. Deployments happen on Tuesday and Thursday evenings, and every deployment carries the accumulated changes of fourteen teams. When something breaks, and something usually does, the whole release is rolled back, including the eleven teams' changes that were fine. A team that finished a feature on Wednesday morning waits until the following Tuesday, then waits again if that release is reverted. The test suite takes fifty-one minutes, so nobody runs it locally, so failures are discovered in the shared pipeline, where they block everyone.

The engineering director calculates that the company's median time from "code written" to "customers using it" is nine days, of which about forty minutes is work.

This is the problem microservices actually solve. Not performance, not scale, not elegance. **Coordination cost between teams.** Anjali's company has it in an acute form, and the same architecture that ruined Deepak's four-person team in the first lesson of this module is, here, exactly right.

**Definition:** A `microservices architecture` structures an application as a set of small, independently deployable services, each organised around a business capability, each owning its own data, and each communicating with the others only through well-defined interfaces over a network.

![Anjali compares one shared release for fourteen teams with independently deployable travel-booking services](images/04_intro_anjali_independent_releases.png)

## The Two Constraints That Define It

Many things get called microservices. Two properties decide whether the name is earned, and both are non-negotiable.

**Independent deployability.** A service can be released to production without coordinating with any other service's release. If shipping a change to bookings requires payments to be deployed at the same moment, you have a distributed monolith: all the operational cost of many services, none of the autonomy that pays for it. This is the most common failed implementation, and it is usually detectable by asking one question in a stand-up: does anyone have to be told before you deploy?

**Decentralised data.** Each service owns its data and no other service reaches into it. Not "a shared database with a convention about which tables belong to whom", which erodes within a quarter, but a genuine boundary: a separate schema with permissions, or a separate database entirely.

That second constraint is the one teams try hardest to avoid, because it is genuinely inconvenient, and it is the one that makes the rest work. If two services share a table, neither can change its shape without the other's agreement, which means neither can deploy independently, which removes the only reason to be separate at all. A shared database is not a shortcut to microservices, it is the thing that prevents them.

```text
  Client
    |
    v
  +-------------------+
  |   API Gateway     |     one entry point, routes and authenticates
  +-------------------+
    |        |        |
    v        v        v
 +--------+ +--------+ +-----------+
 |Booking | |Payment | |Inventory  |    each owned by one team
 |Service | |Service | |Service    |
 +--------+ +--------+ +-----------+
    |          |            |
    v          v            v
 +------+   +------+     +------+
 | DB   |   | DB   |     | DB   |       nobody reads anyone else's
 +------+   +------+     +------+
```

## Conway's Law Is the Reason This Works

Melvin Conway observed in 1967 that organisations design systems that mirror their own communication structures. The observation has held up remarkably well, and it is the key to why microservices help Anjali and hurt Deepak.

If fourteen teams share one deployable unit, the architecture forces them into a single communication structure: everyone must coordinate with everyone, because everyone's code ships together. Fourteen teams' worth of coordination is what produced a nine-day lead time.

Align each service with one team that owns one business capability, and the coordination cost drops because it now only needs to happen at the interfaces. This is why the sizing advice you will hear, "a service should be small enough for a small team to own", is better than any line-count rule. The unit of a microservice is a **team's worth of responsibility**, not a number of files. A service owned by half a person is overhead; a service owned by four teams is a monolith with extra steps.

The corollary is uncomfortable and worth stating: **if you do not reorganise your teams, you will not get the benefit.** Fourteen teams that still need each other's approval will produce fourteen services that still deploy together.

## What You Have to Build Before It Works

A monolith gets a great deal for free. Distributing it means building each of those things explicitly, and this list is the honest cost of entry.

- **Automated deployment per service.** Fourteen manual deployment processes is not an architecture, it is a staffing problem. Continuous delivery is a prerequisite, not a nice-to-have.
- **Service discovery.** Services must find each other without hard-coded addresses, since instances come and go.
- **An API gateway.** One entry point for clients, handling routing, authentication, and rate limiting, so that every service does not reimplement them.
- **Distributed tracing.** A single user action now spans six services. Without a correlation identifier threaded through every call and a tool that assembles the trace, debugging is reading six log files by timestamp, which is what Deepak's team was reduced to.
- **Centralised logging and per-service monitoring.** You need to know which service is unhealthy before you can know why.
- **Contract testing.** Integration testing every combination is combinatorially impossible. Instead each consumer publishes its expectations of a provider, and the provider's build fails if it breaks them.

Martin Fowler's "you must be this tall to ride" list is the summary: rapid provisioning, basic monitoring, rapid deployment, and a culture where teams own their services in production. Without those, distributing the system distributes the problems and none of the benefits.

![Anjali explains independently deployable services that own their data over a shared operational platform](images/04_concept_microservices_boundaries.png)

## The Hard Parts That Do Not Go Away

Some difficulties are not tooling gaps; they are consequences of the network, and they must be designed around.

**Distributed transactions do not exist in any usable form.** In a monolith, booking a seat and charging a card share one transaction and either both happen or neither does. Split across services, you get a **saga**: a sequence of local transactions where each step has a compensating action if a later step fails. If payment succeeds and inventory allocation fails, you must issue a refund, and that refund can itself fail. Business processes that were invisible in a monolith become explicit workflows you write, test, and monitor.

**Eventual consistency becomes visible to users.** A booking confirmed in one service may take a second to appear in another, so the customer's "my trips" page can briefly lack the trip they just booked. This is not a bug to fix, it is a property to design for, usually by telling the interface the truth ("processing") rather than pretending.

**Every call can fail in new ways.** Timeouts, partial failures, duplicate delivery, and out-of-order arrival are all now ordinary. Every remote call needs a timeout, a retry policy with backoff, and a circuit breaker, and every operation needs to be idempotent, which is the REST lesson's point arriving with consequences.

**Tail latency amplifies.** A page that fans out to eight services is as slow as the slowest of the eight. If each has a 1 percent chance of a slow response, the page has roughly an 8 percent chance, which is how a system of individually fast services delivers a sluggish experience.

**Cross-cutting changes are expensive.** Adding a field that six services must understand is six pull requests, six deployments, in a compatible order. In a monolith it was one commit.

## Microservices at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Dimension</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Monolith</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Microservices</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deployment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Everyone together</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Each team on its own schedule</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Failure isolation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One crash takes all</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Contained, if callers degrade gracefully</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Consistency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transactions, for free</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sagas and compensation, hand-written</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Debugging</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One stack trace</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Distributed trace, if you built one</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Technology choice</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One stack</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Per service, with a fragmentation risk</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Suits</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One or two teams</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many teams needing autonomy</td>
    </tr>
  </tbody>
</table>

## How Anjali Should Actually Do It

Not the way Deepak did. The reliable approach is incremental, and it has a name, the **strangler fig pattern**: leave the monolith running, put a routing layer in front of it, and extract one capability at a time, redirecting traffic for that capability to the new service while everything else continues untouched. The monolith shrinks over years and is never rewritten.

Choosing what to extract first has an answer too. Take the capability with the clearest boundary, the least shared data, and the most independent change rate. Payments and notifications are common first choices. Do not start with the thing at the centre of the domain, which is the most entangled and where a mistaken boundary is most expensive.

And be prepared to find that the boundary is wrong. Boundaries drawn from the code are usually worse than boundaries drawn from the business, and the reliable indicator that you got one wrong is that two services always change together. When that happens, merging two services back into one is the correct engineering response, not an admission of defeat.

## Your Turn

Take a system you know that has grown past one team, or imagine Anjali's booking company, and propose a first extraction.

Name the one capability you would take out of the monolith, and justify it on three axes with specifics: how self-contained its data is, how differently it changes from the rest, and which single team would own it end to end including being paged at night. If you cannot name that team, stop, because a service without an owner becomes everyone's problem and therefore nobody's.

Then write the bill. List everything you would need to build before that service could go to production: its pipeline, its monitoring, its alerting, how callers find it, what happens when it is down, how a request is traced across the boundary, and what compensating action covers a workflow that fails halfway. Estimate it in weeks.

Finally, compare that estimate against the coordination cost you are paying today, measured the way Anjali's director measured it: median days from code written to customers using it. If the second number is small, you have Deepak's situation and the answer is a modular monolith. If it is nine days and rising, you have Anjali's, and the bill is worth paying. The next lesson goes back inside a single deployable unit to look at the arrangement that most of them use.
