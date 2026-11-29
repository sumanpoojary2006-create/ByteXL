## Introduction

Farida owns the order service at an online grocery company, and her code has a function called `place_order` that she has now edited eleven times without changing a single thing about orders.

The first version saved the order. Then marketing wanted a confirmation email, so a call to the email service went in. Then operations wanted the warehouse notified. Then finance wanted a ledger entry. Then the loyalty team wanted points awarded. Then analytics wanted a record. Then customer support wanted a timeline entry. Then the fraud team wanted a check.

Her function is now sixty lines, of which four are about orders. It imports seven other services' clients. It has been the cause of three incidents, none of them order-related: once the loyalty service was slow and every order in the country took nine seconds, once the analytics endpoint returned an error and orders failed outright, and once a marketing deployment changed an email API and orders could not be placed.

The deeper problem is not the length of the function. It is the direction of knowledge. **Farida's service, which should care only about orders, has been made responsible for knowing every part of the company that is interested in orders.** Every new interested party is a change to code that has nothing to do with them.

**Definition:** An `event-driven architecture` is one in which components communicate by producing and consuming `events`, immutable records of something that has already happened, so that a producer needs no knowledge of who consumes its events or what they do with them.

![Farida replaces seven direct service calls with one OrderPlaced event for independent subscribers](images/06_intro_farida_order_events.png)

## An Event Is a Fact, Not an Instruction

The distinction that makes this architecture work is between a command and an event, and it is worth getting exactly right.

A **command** is an instruction to a specific recipient to do something: `SendConfirmationEmail`. It is addressed, it expects to be obeyed, and the sender usually wants to know whether it worked. Commands are phrased in the imperative.

An **event** is a statement that something happened: `OrderPlaced`. It is not addressed to anyone, it cannot be refused because it is already true, and the producer neither knows nor cares who is listening. Events are phrased in the past tense, and the past tense is not a naming convention, it is the semantics. `OrderPlaced` is a fact about the world. `PlaceOrder` is a request that might be denied.

Farida's function issues seven commands. If she publishes one event instead, the direction of dependency reverses: interested parties subscribe to her, rather than her being edited to call them.

```text
   Before                             After

   Order Service                      Order Service
     |  |  |  |  |  |  |                    |
     v  v  v  v  v  v  v              publishes OrderPlaced
   email warehouse ledger                   |
   loyalty analytics support                v
   fraud                            +-------------------+
                                    |   Event broker    |
   (knows all seven)                +-------------------+
                                      |   |   |   |   |
                                      v   v   v   v   v
                                  email loyalty ledger ...
                                    (each subscribes itself)
```

Adding an eighth consumer now requires no change to the order service at all. That is the whole return, and it is large: it converts "edit a critical service" into "deploy a new subscriber", which is a change one team can make alone.

## What the Producer Gains Beyond Decoupling

Three further benefits fall out, and each addresses one of Farida's incidents.

**Temporal decoupling.** The consumer need not be available when the event is produced. The broker holds the event until the loyalty service recovers, so a downstream outage stops being an upstream failure. Farida's third incident, orders failing because a marketing API changed, becomes impossible.

**Load buffering.** A burst of ten thousand orders during a lunchtime promotion becomes ten thousand events in a queue, consumed at whatever rate each consumer can manage. Without this, the burst arrives at every downstream service simultaneously and the slowest one determines whether orders can be placed at all.

**An audit trail by construction.** The event stream is a record of what happened and when, which is valuable for debugging, for analytics, and for regulators. It is also the foundation of event sourcing, below.

The cost of all three is stated in one word, and it is the honest headline of this lesson: **asynchrony**. The moment the order service stops waiting, it stops knowing. It cannot tell the customer that the email was sent, because it does not know, and it never will.

![Farida explains asynchronous event flow and the difference between a command and an immutable event](images/06_concept_event_driven_flow.png)

## Three Levels of Event, and How Much to Put In One

Not all events carry the same weight, and choosing badly causes specific, predictable pain.

**Event notification** carries only the fact and an identifier: `OrderPlaced {order_id: 8841}`. It is tiny and it forces every consumer to call back for details, which reintroduces coupling and load on the producer, and can produce a race in which the consumer asks before the order is visible.

**Event-carried state transfer** carries the data consumers need: the order lines, the customer identifier, the total. Consumers work without calling back, which is the real decoupling, at the cost of larger events, some duplicated data, and a schema that becomes a contract you must evolve carefully. This is the common default and usually the right one.

**Event sourcing** goes furthest: the event stream becomes the authoritative record of state, and current state is derived by replaying events. It gives perfect auditability and the ability to reconstruct any past moment, and it is substantially harder to work with, since querying, schema changes, and privacy deletion all become non-obvious. It is a specialist choice, correct in finance and ledger-like domains, and frequently adopted by teams who did not need it.

A practical rule for sizing: **an event should contain what a reasonable consumer needs to act without asking, and nothing that is not a fact about the thing that happened.** Adding a field because one consumer wants it starts the slide back toward the producer knowing its consumers.

## Choreography and Orchestration

With events, a multi-step business process can be arranged two ways, and the choice recurs constantly.

In **choreography**, each service reacts to events and emits its own, with no central controller. Order publishes `OrderPlaced`, payment reacts and publishes `PaymentCaptured`, warehouse reacts to that and publishes `ShipmentDispatched`. It is maximally decoupled, and its weakness is that the overall process exists nowhere: to answer "what happens when someone orders?", you must read six services and assemble the flow in your head.

In **orchestration**, one component holds the process explicitly and directs the steps. The flow is readable in one place, failures and compensation are easier to reason about, and you have reintroduced a component that knows about the others.

The workable guidance is to use choreography for reactions that are genuinely independent, sending an email, awarding points, updating analytics, and orchestration for processes that have a defined outcome someone will ask about, such as an order-to-delivery workflow with money in it. Farida's seven consumers are all in the first category, which is why events suit her exactly.

## The Costs You Must Design For

Being honest about these is what separates a useful lesson from a sales pitch.

**No single place shows the flow.** This is the largest day-to-day cost. Understanding what happens after an order requires tooling: an event catalogue, consumer registration, and distributed tracing that follows a correlation identifier through every hop.

**Eventual consistency is visible.** The loyalty points appear a second after the order. The interface must tell the truth about this rather than pretend.

**Delivery is at-least-once, so duplicates happen.** Brokers guarantee delivery, not exactly-once delivery, because exactly-once across a network is not achievable in general. Every consumer must therefore be idempotent, usually by recording processed event identifiers and ignoring repeats. Awarding loyalty points twice for one order is the standard way this bites.

**Ordering is only partial.** Most brokers guarantee order within a partition, typically keyed by something like the order identifier, and none guarantees global order. Consumers that assume `OrderPlaced` always precedes `OrderCancelled` will eventually be wrong, and must handle events arriving out of sequence.

**Schema evolution is a contract problem.** Once five consumers depend on a field, removing it breaks them silently, at runtime, with no compile-time warning. Add fields, never repurpose them, and use a schema registry once you have more than a handful of event types.

**The broker becomes critical infrastructure.** It is now a component whose failure stops everything, and it needs the same replication, monitoring, and operational care as a database.

## Event-Driven at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Aspect</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Request-response</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Event-driven</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who knows whom</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Caller knows callee</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Producer knows nobody</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adding a consumer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Edit the caller</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deploy a subscriber</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Downstream outage</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Upstream fails too</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Events wait in the broker</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reading the flow</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Follow the calls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Needs tracing and a catalogue</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Consistency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Immediate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Eventual, and user-visible</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Suits</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A caller that needs an answer now</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many independent reactions to one fact</td>
    </tr>
  </tbody>
</table>

The last row is the decision rule. If the caller needs the answer to continue, use a request. If the caller is merely announcing something and others may care, use an event. Farida's confirmation email is the second kind, and treating it as the first is what put marketing's API in the path of every order in the country.

## Your Turn

Take a function in a system you know that does one central thing and then notifies several other parties, an order, a registration, a submitted assignment, a raised ticket, and rewrite it as an event publication.

Name the event in the past tense and design its payload: write down every field, and beside each one justify it as a fact about what happened rather than as something a particular consumer asked for. Then list the consumers, and for each, state what it does and whether the original caller genuinely needed to know the outcome. Usually one of them does and the rest do not, and that one may need to stay a synchronous call.

Then work through the failure cases, which is where this architecture is won or lost. For each consumer, answer three questions in writing: what happens if it receives the event twice, what happens if it receives this event before an earlier one, and what happens if it is down for two hours and then processes a backlog of nine thousand events at once. If your answer to the first is "points are awarded twice", you have found the reason idempotency keeps returning in this course, and the next lesson looks at the older architectural family that first tried to solve the coupling problem Farida has.
