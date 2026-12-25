## Introduction

Ananya builds the ticket booking site for her college fest in four evenings, and it is genuinely good work. Clean functions, sensible names, a database table for events and another for bookings, a page that shows the seats left. She tests it with her hostel wing, twenty people, and every booking lands correctly.

Registration opens at 6 p.m. on a Friday. Eleven thousand students hit the site in the first ninety seconds.

The site does not crash in a dramatic way. It does something more instructive. Pages take forty seconds to load, then stop loading at all. Three students end up holding a booking for the same front-row seat, because all three read "seats left: 1" in the same instant and all three wrote their booking a moment later. The payment gateway confirms money for two of those three, and the seat exists once. By 6:20 p.m. Ananya is not fixing a bug. She is issuing refunds and apologising to a fest committee.

Nothing in her code was badly written. Every function did exactly what it said. The failure lived somewhere her code never described: in what happens when eleven thousand people arrive at once, in what happens when two requests read the same number at the same moment, in what happens when the payment service says yes and the database says no. That gap between "the code is correct" and "the system works" is the entire subject of this course, and closing it requires two different kinds of thinking that beginners routinely collapse into one.

**Definition:** `Software design` is the discipline of organising code inside a program so that it is understandable and changeable, while `system design` is the discipline of arranging the components a program runs on, servers, databases, caches, queues, networks, so that the whole thing stays correct, fast, and affordable under real load and real failure.

![Ananya's college-fest ticket site succeeds with 20 test users but overloads when 11,000 students arrive, producing three bookings for one seat](images/01_intro_ananya_ticket_failure.png)

## The Two Questions Behind Every Build

Any non-trivial piece of software forces you to answer two separate questions, and the mistake Ananya made was answering only the first.

The first question is **how should this code be structured?** Which module owns the booking rules, what does a `Booking` object know about itself, where does the seat-availability check live, how do I add a waiting list next month without touching the payment logic. These are software design questions. They are answered inside a codebase, in a language, with classes, functions, interfaces, and modules.

The second question is **what should this code run on, and what happens when things go wrong?** How many machines serve the site, where do requests get distributed, what stops two simultaneous requests from selling the same seat, what happens if the database goes down mid-payment, what do we do when the traffic is a hundred times the average for exactly ninety seconds a year. These are system design questions. They are answered outside any one codebase, in terms of components, protocols, data stores, and failure behaviour.

You can answer the first question beautifully and still lose the fest, which is exactly what happened. You can also answer the second question beautifully and still end up with a system nobody can modify six months later, because the code inside each component is an unreadable knot. Both questions are load-bearing. Neither one substitutes for the other.

## What Software Design Actually Decides

Software design is the level at which a program is made intelligible to the next human being who opens it, including the version of you that returns in eight months having forgotten everything.

Its material is structure inside a process: modules, classes, functions, interfaces, and the dependencies between them. Its central concerns are the ones Module 3 of this course develops in detail:

- **Responsibility.** Which part of the code owns which decision, and does any part own too many.
- **Coupling.** How much one part must know about another's internals to work with it.
- **Abstraction.** What each part hides, so that callers can use it without understanding it.
- **Changeability.** When the fest committee asks for group bookings, how many files must be edited, and does the payment code have to be touched to add them.

The tools of software design are things like the SOLID principles, separation of concerns, and named design patterns. Its output is a codebase where a new developer can find the seat-allocation rule in under a minute and change it without breaking refunds.

Crucially, software design is judged by a human criterion. A program can be badly designed and still produce correct output forever. The cost of bad software design is not wrong answers, it is the slow, compounding expense of every future change, until a team that shipped weekly is shipping quarterly and nobody can say precisely why.

## What System Design Actually Decides

System design is the level at which a program is made survivable in the world.

Its material is components outside a single process: application servers, load balancers, databases, replicas, caches, message queues, background workers, content delivery networks, third-party services. Its central concerns are the ones the second half of this course develops:

- **Load.** What the system does when the number of simultaneous users multiplies.
- **Failure.** What the system does when a machine, a network link, or an external payment provider stops responding, because at sufficient scale something is always failing.
- **State and consistency.** Where the authoritative copy of a fact lives, and what happens when two requests try to change it at the same instant.
- **Latency.** How long a user waits, and which of the many steps in a request is responsible for most of that wait.
- **Cost.** What the design bill is every month, since infinite capacity is purchasable and almost never affordable.

Notice that Ananya's disaster was, item for item, a system design failure. Forty-second page loads were a load problem. The triple-booked seat was a consistency problem, two requests reading the same value before either wrote. The two payments against one seat was a failure-boundary problem, two systems disagreeing about what happened. No amount of tidier classes would have prevented any of the three.

## The Sharpest Test: Which Decisions Are Expensive to Reverse?

Here is a way of drawing the line that I find more useful than the usual "small versus big" framing, and it is worth carrying through the whole course.

Software design decisions are usually cheap to reverse. If you split a class badly, you can merge it back in an afternoon. If a function is doing too much, you extract a piece and your tests still pass. The blast radius is a few files and one repository.

System design decisions are usually expensive to reverse, sometimes so expensive that teams live with a wrong one for years. Choosing a database and then discovering, with four hundred gigabytes already in it, that its data model fights your access patterns is not an afternoon's work. Splitting a running product into services and then wanting to merge it back means untangling network calls, separate deployments, and separate data stores that have already drifted apart. Deciding that user identifiers are 32-bit integers is invisible until the day you exceed two billion of them, and then it is a migration touching every table and every service.

This gives you a practical rule for deciding how much thought a decision deserves: **spend design effort in proportion to reversibility, not in proportion to visibility.** The loudest arguments on a team tend to be about naming and file layout, which are cheap to change. The decisions that quietly determine whether the product survives, where state lives, what the failure mode is, what happens under contention, are frequently made in a hurry by whoever was typing.

## The Same Feature Seen From Both Levels

Take one concrete requirement from Ananya's site: **a seat must never be sold twice.**

Seen as a software design problem, the interesting questions are structural. Should the rule live inside a `Booking` service or a `SeatAllocator`? Should the availability check and the payment call sit in the same function, or is that two responsibilities glued together? If the fest later adds a rule that faculty seats are reserved until 7 p.m., where does that rule go so that it does not spread itself through six files? Good answers here mean the rule is in one place, testable on its own, and cheap to extend.

Seen as a system design problem, the interesting questions are about simultaneity and failure. Where is the authoritative record of "this seat is taken", and what mechanism guarantees that two requests arriving in the same millisecond cannot both succeed? Perhaps a database constraint that makes the second write fail outright. Perhaps a short-lived lock held while the payment completes. What happens if the payment provider is slow and the lock expires while money is still moving? What happens if the confirmation email service is down, is the booking still valid?

Both readings are about the same sentence in the requirements document. They lead to completely different work, and skipping either one produces a system that fails, just in different ways. Skip the software design and the rule gets duplicated in three places, and next term two of them get updated. Skip the system design and eleven thousand students find the flaw for you in ninety seconds.

## The Two Levels at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Aspect</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Software design</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">System design</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Unit of thought</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Classes, functions, modules, interfaces</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Servers, databases, caches, queues, networks</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Main question</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can a human understand and change this?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does this hold up under load and failure?</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Typical failure</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every change takes a week and breaks something else</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Outages, data corruption, timeouts, ruinous bills</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Cost of reversal</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Usually hours or days</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Often months, sometimes never attempted</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Judged by</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Developers reading and modifying it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Users, on their worst day, and the finance team</td>
    </tr>
  </tbody>
</table>

![Ananya connects the one-seat-one-booking rule to both software structure and system behaviour under simultaneous requests](images/01_concept_two_design_levels_v2.png)

## Design Is Not Drawing Boxes

One correction is worth making early, because the internet has taught a generation of students the wrong instinct.

System design is not the activity of producing a diagram with a load balancer, three app servers, a cache, and a database. That diagram is an *output*, and a fairly low-value one, since almost every web system produces roughly the same picture. The activity is the reasoning that justifies the picture: why a cache is there at all, what specifically is being cached, what happens when the cached value is stale, why three servers and not one, and what breaks first when the number becomes thirty.

An experienced reviewer will not ask you whether your diagram has a cache. They will ask what the cache does when the underlying data changes, and how wrong an answer the user is allowed to see. A design that cannot answer that question has not been done, no matter how tidy the boxes are. Throughout this course, treat every component you add as a claim you must defend, and every component you add as a new thing that can fail.

## Your Turn

Pick one app you used today, a food delivery app, a payment app, a college portal, and write two short lists about a single feature in it, say "apply a coupon code" or "mark attendance".

In the first list, write three questions a software designer would ask about that feature: where the rule lives, what it should hide from the rest of the code, what future change it must accommodate cheaply. In the second list, write three questions a system designer would ask: what happens if ten thousand people apply the same coupon in the same second, what happens if the service that validates coupons is down, and where the authoritative record of "this coupon has been used" is stored.

Then do the part that teaches the most. Go back through your six questions and mark each one as cheap or expensive to reverse once the product has a million users. You will usually find that the software design questions cluster on the cheap side and the system design questions cluster on the expensive side, and that one or two of them are far more expensive than anything else on the page. Those are the decisions that deserve the argument.
