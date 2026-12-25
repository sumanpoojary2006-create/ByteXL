## Introduction

Ramesh takes a job at a bank after two years at a fintech startup, and his first architecture review is disorienting.

The bank has services. Dozens of them: customer, accounts, payments, cards, statements. This sounds familiar. But nothing calls anything directly. Every message goes through a piece of infrastructure called the enterprise service bus, which routes it, transforms its format, applies rules, and delivers it. Adding a new service means a ticket to the integration team, who own the bus. The ticket queue is eleven weeks.

There is also a document, four hundred pages, defining the canonical representation of a customer for the whole bank. Every service must translate its own idea of a customer into and out of this representation. The document is on version nine. Changing it requires a committee.

At the fintech, services called each other over plain HTTP, each team deployed its own, and there was no committee. Ramesh's instinct is that the bank is simply behind. That instinct is half right, and understanding which half is what this lesson is for, because the bank's arrangement was designed by capable people to solve problems the fintech did not have.

**Definition:** `Service-oriented architecture` organises an enterprise's capabilities as reusable services sharing common infrastructure and governance, typically integrated through a central message bus, while `microservices` organise a single application as small, independently deployable services that own their data and communicate over simple protocols with no central intermediary.

![Ramesh compares the bank's centrally governed service bus with independently owned fintech microservices](images/07_intro_ramesh_soa_microservices.png)

## What SOA Was Actually Trying to Solve

SOA emerged in the early 2000s to address a genuine problem, and one that startups never face: a large enterprise with dozens of systems bought or built over thirty years, in incompatible technologies, that must now talk to each other.

A bank in 2003 might have a mainframe holding accounts, a packaged product for cards, an in-house system for loans, and an acquired bank's entire stack still running. These cannot be rewritten and cannot be replaced. What they can be is wrapped: put a service interface in front of each, define the contracts, and let integration happen through those interfaces rather than through point-to-point file transfers at midnight.

The central insight was right and remains right. **Expose capabilities as contracted services rather than integrating systems directly.** SOA also got service contracts, business-capability alignment, and reuse as first-class ideas, all of which microservices later adopted without much acknowledgement.

## The Enterprise Service Bus and the Trouble With Smart Pipes

The characteristic SOA implementation put a bus in the middle: everything publishes to it and subscribes from it, and the bus handles routing, protocol translation, format transformation, orchestration, and often business rules.

```text
   SOA with an ESB                      Microservices

  +-----+ +-----+ +-----+              +-----+   +-----+   +-----+
  | Svc | | Svc | | Svc |              | Svc |-->| Svc |-->| Svc |
  +--+--+ +--+--+ +--+--+              +-----+   +-----+   +-----+
     |       |       |                    each holds its own logic
  +-----------------------+              and talks over plain HTTP
  |  Enterprise Service   |              or a simple broker
  |  Bus: routing,        |
  |  transformation,      |             "dumb pipes, smart endpoints"
  |  orchestration, rules |
  +-----------------------+

  "smart pipes, dumb endpoints"
```

The logic is appealing: put integration concerns in one place, managed by specialists, governed consistently. In practice three things went wrong, and Ramesh is living in all three.

**The bus became a bottleneck, organisationally.** Because every integration passes through it, every integration needs the bus team, and the bus team becomes a queue that all delivery flows through. Eleven weeks is not a technology problem, it is a structural consequence of centralising a step that every project needs.

**Business logic migrated into the bus.** Routing rules become conditional rules, transformations become calculations, and eventually meaningful behaviour lives in configuration owned by neither the sending team nor the receiving one. Debugging then spans a service, a bus configuration, and another service, with three owners.

**The canonical data model collapsed under its own weight.** A single definition of "customer" for an entire bank must satisfy retail banking, cards, loans, compliance, and marketing, which genuinely mean different things by the word. The result is a four-hundred-page document with every field optional, satisfying nobody, and changing only by committee.

Microservices are, in large part, a reaction to exactly these three failures, which is why the movement's slogan is **smart endpoints and dumb pipes**: put the logic in the services and let the transport be as simple as possible.

## The Real Differences, Point by Point

The two styles differ on several axes at once, and the differences are coherent rather than arbitrary.

**Data ownership** is the sharpest. SOA services commonly share databases; it was normal for several services to read the same customer tables. Microservices treat a private data store as definitional. This single difference explains much of the rest, because shared data forces shared release schedules.

**Granularity.** SOA services are coarse, often one per major enterprise capability, sometimes very large. Microservices are finer, sized to a team's ownership.

**Governance.** SOA favours central governance: shared standards, a common data model, a central registry, an architecture board. Microservices favour decentralised governance: teams choose their own tools and are accountable for outcomes rather than for conformance.

**Communication.** SOA leaned on heavyweight standards, SOAP, WS-* specifications, and the bus. Microservices lean on lightweight ones: JSON over HTTP, gRPC, or a plain message broker used purely for transport.

**Deployment.** SOA services were often deployed together onto shared application servers, which quietly removes independent deployability. Microservices are independently deployable by definition.

**Reuse.** SOA prized reuse across the enterprise, which sounds obviously good and has a hidden cost: a service reused by nine consumers cannot change without nine conversations, so maximising reuse maximises coupling. Microservices prize replaceability over reuse, and are willing to accept some duplication to keep teams autonomous. This is the deepest philosophical difference between the two, and it is the same trade the DRY lesson made at the scale of functions.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Dimension</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">SOA</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Microservices</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scope</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The whole enterprise</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One application or product</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Often shared</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private per service</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integration</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Central bus with logic in it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Direct calls or a plain broker</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Governance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Central standards and boards</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Team autonomy with accountability</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prizes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reuse</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Replaceability and autonomy</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fails by</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Bus bottleneck, canonical model paralysis</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Operational sprawl, distributed monolith</td>
    </tr>
  </tbody>
</table>

![Ramesh compares SOA and microservices by scope, integration, deployment, governance, and data ownership](images/07_concept_soa_microservices_comparison.png)

## Is Microservices Just SOA Done Right?

The claim is common and is worth examining rather than repeating, because both answers are partly true.

In favour: both decompose by business capability, both communicate through contracts, both aim to let parts evolve separately. Adrian Cockcroft's description of microservices as "fine-grained SOA" is a fair summary of the lineage, and someone who understands one understands most of the other.

Against: the differences on data ownership and governance are not refinements, they are reversals. SOA's central bus and shared data were deliberate choices to maximise consistency and reuse across an enterprise. Microservices deliberately sacrifice both for autonomy. Two architectures that optimise for opposite ends of the same trade are related, not identical.

The judgement I would offer: **microservices kept SOA's good idea, services with contracts around business capabilities, and inverted its central decision about where intelligence and control should live.** That inversion suits a product organisation trying to move fast, and it is genuinely less suitable for an enterprise whose primary problem is making thirty heterogeneous legacy systems agree about a customer. Ramesh's bank is not behind. It is solving a different problem, and parts of its solution have aged badly while its underlying analysis has not.

It is also worth noting that the industry has partly reinvented the middle. Service meshes and API gateways put routing, retries, authentication, and observability back into shared infrastructure. The distinction that keeps this from being a return to the ESB is that a mesh carries no business logic; it handles transport concerns only. Whether that line holds under pressure is one of the open questions of current practice, and watching teams gradually push logic into their gateway is a familiar sight to anyone who lived through the first cycle.

## Your Turn

Find the integration layer in an organisation you know, a college's systems, an employer's, or a documented public architecture, and characterise it against the axes above.

Ask specifically: does any component in the middle contain a business rule, as opposed to purely routing or authenticating? Can two teams deploy without telling each other? Is there a single document defining a shared entity that everyone must conform to, and how long does it take to change? Do two services read the same tables? Those four answers place any architecture on the spectrum more accurately than the label the organisation uses for itself.

Then take the hardest position deliberately. Write the strongest possible argument that Ramesh's bank should keep its bus, using its actual constraints: legacy systems that cannot be modified, regulatory requirements for centralised audit of every message, and an integration team whose specialised knowledge is not distributable across forty product teams. Writing that argument honestly, rather than assuming the newer style wins, is the skill this lesson is really teaching, and the next lesson takes on the architecture that removes the central server entirely.
