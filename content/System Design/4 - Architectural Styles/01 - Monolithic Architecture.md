## Introduction

Deepak's team of four has a working product: a school management platform used by nineteen schools, eight months old, one codebase, one deployment. It is doing fine.

Then Deepak reads about microservices, and the reasoning is persuasive. Independent scaling. Independent deployment. Small teams owning small services. He spends a quarter splitting the product into nine services: attendance, fees, timetable, messaging, reports, admissions, users, notifications, and a gateway.

Six months later the team is slower than it has ever been. A feature that touches attendance and messaging, which is most features, now requires two repositories, two deployments in the correct order, and an API contract negotiated between two people who sit at the same table. A bug in the fee calculation used to be one stack trace; it is now a hunt across three services' logs, correlated by hand. The team of four is operating nine deployment pipelines, nine sets of monitoring, and nine databases, which is roughly two services of operational load per developer. Local development requires running nine processes, so a new intern loses two days before she can see a page render.

Deepak did not choose a bad architecture. He chose an architecture whose benefits are real and whose costs are paid in coordination, and he had four people, which is not enough people to have a coordination problem worth solving.

**Definition:** A `monolithic architecture` is one in which the entire application is built, deployed, and run as a single unit, with all its modules in one codebase executing in one process and typically sharing one database.

![Deepak's four-person team becomes slower after splitting one healthy school platform into nine independently operated services](images/01_intro_deepak_coordination_cost.png)

## What a Monolith Actually Is

The word is used loosely and often as an insult, so it is worth defining by what is true of it rather than by its reputation.

```text
              +-------------------------------------------+
   Browser -->|            One deployed process           |
   Mobile  -->|                                           |
              |  Admissions  Attendance  Fees  Messaging  |
              |      |            |        |        |     |
              |      +------ in-process calls ------+     |
              |                    |                      |
              +--------------------|----------------------+
                                   v
                          +------------------+
                          | One database     |
                          +------------------+
```

A monolith has internal modules. That is the point most often missed: monolithic does not mean unstructured. Admissions, attendance, and fees are separate modules with separate responsibilities, exactly as Module 3 of this course insists they should be. What makes the architecture monolithic is that they are compiled, deployed, and run together, and they call each other as functions rather than over a network.

A **big ball of mud**, where every module reaches into every other and no boundaries exist, is a different thing entirely, and conflating the two is the source of most bad advice in this area. A ball of mud can be monolithic or distributed; distributing it simply spreads the mud over a network, where it is harder to see and slower to fix.

## The Case For, Which Is Stronger Than It Sounds

Monoliths get taught as the naive starting point everyone graduates from. In practice, most successful systems are monoliths for a long time, and several very large ones still are. The advantages are concrete.

**One deployment.** There is one artefact and one version. "What is running in production?" has a single answer, which sounds trivial until you have stood in an incident where the answer is a matrix of nine versions and someone has to work out which combination is live.

**In-process calls cannot fail in the interesting ways.** A function call does not time out, does not get retried, does not arrive twice, and does not partially succeed. Every one of those failure modes appears the moment a call crosses a network, and each one needs handling code that did not exist before.

**One database means real transactions.** A fee payment that must update a ledger, mark an invoice paid, and record an audit row can do all three in a single transaction that either fully happens or fully does not. Splitting those across services replaces one `COMMIT` with a distributed workflow, compensating actions, and a category of bug where two of the three succeeded.

**Refactoring across boundaries is cheap.** If the line between attendance and messaging turns out to be in the wrong place, a monolith lets you move it with an editor's rename command in an afternoon. Once that line is a published API between two deployed services, moving it is a migration involving versioning, backwards compatibility, and two release cycles.

**Debugging is one stack trace.** The single greatest daily productivity difference, and the one Deepak's team felt most.

**It is cheap.** One pipeline, one monitoring setup, one on-call rota, one hosting bill.

Martin Fowler's advice, after watching many teams do what Deepak did, is worth repeating exactly: **start with a monolith, and split when the pain of not splitting exceeds the pain of splitting.** The reason is that you do not know where the service boundaries are until the domain has taught you, and boundaries drawn on day one are drawn with the least information you will ever have.

## The Case Against, Which Is Real

The costs are equally concrete, and they arrive with scale, of people more than of traffic.

**Scaling is all or nothing.** If the reporting module is CPU-hungry for two hours a night, you scale the entire application, including the login page that needed no help. You are buying capacity for everything to get capacity for one thing.

**Blast radius is the whole process.** A memory leak in the PDF generator does not take down PDF generation, it takes down the application, because they share a process. One module's bad day is everyone's outage.

**Technology is locked in.** The whole thing is one language and one runtime. If a machine learning feature would be far easier in Python and the monolith is Java, you are choosing between the wrong tool and a new architecture.

**Build and test times grow with the codebase, and everyone pays them.** A twenty-minute test suite is a twenty-minute tax on every change, including a one-line typo fix, and it is the single most reliable way to make a team stop deploying often.

**Deployment coordination becomes a queue.** With four developers, one deployment pipeline is fine. With sixty, everyone's changes ride together, one person's bad merge blocks everyone's release, and the natural response is to release less often, which makes each release larger and riskier. This, not traffic, is what actually pushes large organisations to split.

**Boundaries erode without enforcement.** Nothing stops a developer in a hurry from reaching directly into the fees module's tables from the attendance module. The compiler permits it, the tests pass, and six months later the modules are welded together. This is the real failure of monoliths in practice, and it is a discipline problem that a network boundary happens to solve by making the wrong thing impossible rather than merely discouraged.

## The Modular Monolith Is the Answer Most Teams Want

The choice is not binary, and the middle option is underrated because it has no marketing behind it.

A **modular monolith** is deployed as one unit and internally structured as if the modules were services. Each module owns its data, exposes an explicit internal interface, and is forbidden from reaching into another module's tables. The discipline is enforced by tooling rather than goodwill: package visibility rules, module systems, an architecture test that fails the build when the attendance package imports a fees repository, or separate schemas within the one database with permissions that make cross-reads impossible.

What this buys is the ability to defer the decision. You get the operational simplicity of one deployment, and if a module later needs to become a service, the extraction is tractable because the boundary already exists and is already respected. A monolith with real internal boundaries can be split in weeks. A ball of mud cannot be split at all, which is why teams that try usually end up with a distributed ball of mud, the worst of both.

If Deepak had spent his quarter enforcing module boundaries inside the existing codebase rather than distributing it, he would have gained most of the benefit he was seeking and none of the operational cost.

![Deepak presents a modular monolith with one deployment and explicit internal capability boundaries](images/01_concept_modular_monolith.png)

## Monolith at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Dimension</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Monolith</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it means day to day</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deployment</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One artefact, one version</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Simple, but everyone releases together</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Internal calls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Function calls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No timeouts, no retries, no partial failure</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Usually one database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Real transactions across features</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scaling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whole application together</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Wasteful when load is uneven</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Failure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Shared process</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One module's crash is everyone's outage</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Team size it suits</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Roughly one to two teams</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Above that, the release queue becomes the bottleneck</td>
    </tr>
  </tbody>
</table>

## The Signals That It Is Time to Split

Rather than a rule, a list of symptoms that are actually evidence. A monolith is telling you it has outgrown itself when several of these are true at once:

- Deployments have become infrequent because they are risky, and they are risky because they are infrequent.
- Teams routinely block each other in the release queue, and the number of people who must agree before a release keeps growing.
- One part of the system has genuinely different scaling needs, such as a video transcoder or a report engine, and you are provisioning the whole application for its peak.
- One part has genuinely different reliability requirements, such as payments, that you are unwilling to expose to the rest of the process.
- The test suite has grown long enough that developers avoid running it, which is the point at which the safety net stops existing.

Notice that traffic appears only twice on that list, and team coordination appears repeatedly. This is the most useful thing to carry out of this lesson: **architecture at this level is usually a response to organisational scale, not to load.** Deepak's team had no coordination problem, which is why solving one cost him six months.

## Your Turn

Take any system you have worked on and write its "split test" honestly.

First, count. How many people commit to it, how often is it deployed, how long does the test suite take, and how many separate teams must agree before a release goes out. Those four numbers predict whether a monolith is straining better than any architectural argument will.

Then find the module with the most different profile from the rest, in scaling, in reliability, or in technology needs. Write one paragraph arguing that it should become a separate service, and be specific about what you would gain in numbers rather than adjectives. Then write a second paragraph arguing the opposite, and list what you would have to build to make the split safe: a network call where a function call used to be, a retry policy, a way to handle a partial failure that a transaction used to prevent, a second deployment pipeline, and a second set of dashboards.

If the second paragraph is longer than the first, and for most student projects and small products it will be, you have just demonstrated the reasoning Deepak skipped. The next lesson steps back to the arrangement underneath all of these styles, the split between the client asking and the server answering.
