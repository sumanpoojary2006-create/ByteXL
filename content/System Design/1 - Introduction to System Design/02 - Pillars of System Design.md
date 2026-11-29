## Introduction

Rakesh runs a pharmacy delivery service in Pune with fourteen employees and one engineer, and he has three complaints on his desk this Monday morning.

The first is from a customer whose order page took eleven seconds to load on Sunday evening, so she gave up and phoned the shop instead. The second is from a delivery partner whose app showed him an address that had been corrected two hours earlier, so he drove to the wrong building. The third is from Rakesh's accountant, who has noticed that the cloud bill went from eighteen thousand rupees a month to fifty-one thousand, and would like to know what changed.

Rakesh's engineer looks at the three complaints and sees three unrelated fires. That reading is wrong, and understanding why is the point of this lesson. The three complaints are measurements of three different properties of the same system, and those properties are not independent. The engineer had, six weeks earlier, added extra servers so that pages would never be slow, and put a copy of the address data close to the delivery app so that it would load instantly. The first decision produced the bill. The second produced the stale address. Neither was careless. Each was a choice to buy one property with another, made without noticing that a purchase was happening.

Every system design decision you will ever make is a purchase of this kind. The currency is a small set of properties that systems are judged on, and knowing their names is what lets you notice the price before you pay it.

**Definition:** The `pillars of system design` are the core qualities every system is evaluated against, chiefly `scalability`, `reliability`, `availability`, `performance`, `maintainability`, `security`, and `cost`, which cannot all be maximised at once, so that design consists largely of choosing which to favour and by how much.

![Rakesh reviews a slow order page, a stale delivery address, and a cloud bill that rose from eighteen thousand to fifty-one thousand rupees](images/02_intro_rakesh_three_complaints.png)

## Scalability: Does It Still Work When the Numbers Multiply?

`Scalability` is the ability of a system to handle growing work by adding resources, without a redesign and without the cost per user exploding.

The word students usually skip over is *growing*. A system that serves a thousand users well is not thereby scalable. Scalability is a statement about the shape of the curve, not about a single point on it. If handling ten times the users requires ten times the machines, that is expensive but honest linear scaling. If it requires a hundred times the machines, something in the design is fighting you, typically a shared resource that every request must queue for.

There are two ways to add resources, and the distinction runs through the rest of this course:

- **Vertical scaling** means making one machine bigger: more CPU, more memory, faster disk. It is simple, requires no code changes, and hits a hard ceiling, because the largest machine you can rent is a fixed thing and the price rises faster than the capacity.
- **Horizontal scaling** means adding more machines and spreading work across them. It has no ceiling in principle, and it introduces every hard problem in this course: how requests are distributed, where shared state lives, and what happens when the machines disagree.

Ananya's fest site from the previous lesson failed on exactly this axis. It worked at twenty users and collapsed at eleven thousand, not because the code became wrong, but because every request was competing for one database on one machine.

## Reliability and Availability Are Not the Same Thing

These two get used interchangeably in conversation, and separating them is one of the most useful corrections a beginner can make.

`Reliability` is the probability that the system does the correct thing when asked. A reliable system does not lose your order, does not charge you twice, does not show one user another user's prescriptions.

`Availability` is the proportion of time the system is able to respond at all. An available system answers when you knock.

They come apart in both directions, which is what makes the distinction real rather than academic. A system that is up twenty-four hours a day but silently drops one order in every two hundred is highly available and deeply unreliable, and it is the more dangerous of the two failures because nobody gets paged. A system that refuses all requests for ten minutes during a database failover, rather than accepting orders it might not honour, is briefly unavailable and perfectly reliable, and that is frequently the correct engineering choice. Rakesh's delivery partner driving to a stale address is a reliability failure with perfect availability. Nothing was down. Something was wrong.

Availability is conventionally quoted in "nines", and the numbers are worth committing to memory because they reframe what promises actually cost:

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Availability</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Downtime per year</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Downtime per month</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it takes</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">99% (two nines)</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">3.65 days</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">7.2 hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One server, someone who notices</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">99.9% (three nines)</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">8.76 hours</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">43 minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Redundant servers, monitoring, on-call</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">99.99% (four nines)</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">52.6 minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4.3 minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Automatic failover, no manual steps</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">99.999% (five nines)</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5.26 minutes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">26 seconds</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Multi-region, and a very large budget</td>
    </tr>
  </tbody>
</table>

Read the last row carefully. Five nines means that from the moment something breaks, detecting it, deciding what to do, and recovering must all finish in under half a minute, every month, forever. No human can be in that loop. That is why the jump from three nines to five is not an incremental cost, it is a different system.

## Performance: Latency and Throughput Are Different Complaints

`Performance` splits into two measures that beginners often merge.

`Latency` is how long one request takes, measured from the user's point of view. `Throughput` is how many requests the system completes per second. Improving one can worsen the other. Batching thirty database writes into a single transaction raises throughput considerably and makes the thirtieth user wait longer, which is a latency cost.

The second correction matters even more in practice: **never describe latency with an average.** Suppose the order page responds in 200 milliseconds for ninety-nine requests out of a hundred, and in twelve seconds for the hundredth. The average is a comfortable 318 milliseconds, and it describes the experience of nobody at all. What matters is the tail, quoted as percentiles: p50 is the median request, p95 is the request slower than 95 percent of others, p99 is the bad one. Rakesh's Sunday-evening customer was somewhere past p99. The dashboard showing a healthy average was not lying, it was answering a question nobody had asked.

The tail also compounds. If a single page quietly makes ten internal calls and each has a one-in-a-hundred chance of being slow, the chance that the page is slow is roughly one in ten. Tail latency is the reason a system made of individually fast components can feel sluggish, and it is a recurring theme once we reach microservices.

![Rakesh compares the latency of one pharmacy-delivery request with overall throughput and sees how average response time hides a slow p99 tail](images/02_concept_latency_throughput_tail.png)

## Maintainability, Security, and Cost

Three more pillars complete the set, and they are the ones that get omitted from student diagrams because they do not appear as boxes.

`Maintainability` is how cheaply the system can be understood, changed, and operated by people who did not build it. It is the pillar that decides the *rate* of everything else. A team that cannot deploy safely cannot fix reliability problems quickly, which means their availability is capped by their maintainability, whatever the architecture diagram promises. Module 3 of this course is entirely about this pillar.

`Security` is the system's ability to resist misuse: keeping data readable only by those entitled to it, and keeping actions performable only by those authorised. It is the one pillar that cannot be added at the end, because it is a property of every path through the system, and an attacker only needs the one path you forgot. Module 8 develops this.

`Cost` is the pillar students treat as somebody else's problem, and the one that ends the most projects. Every other pillar can be bought with money, which means cost is what makes design a real discipline rather than a shopping list. Rakesh's fifty-one thousand rupee bill was not a billing error, it was a design choice made visible a month later. A design that ignores cost is not a design, it is a wish.

## The Pillars Pull Against Each Other

The single most important thing to take from this lesson is that these properties conflict, in specific and predictable ways.

- **Availability against consistency.** Keeping a copy of the address data near the delivery app made it fast and available even if the main database was busy. It also meant that for a while the copy was wrong. You may have the answer immediately or you may have the latest answer, and when the network between two components is misbehaving you frequently cannot have both.
- **Performance against cost.** Almost any latency problem can be solved by spending money on machines, caches, or geographic replication. The question is never whether it can be solved, but whether the improvement is worth the monthly bill.
- **Scalability against maintainability.** Splitting a system into many independently scalable services buys elasticity and costs you simplicity, since debugging now spans network boundaries and separate logs.
- **Security against performance and usability.** Encrypting everything, verifying every request, and re-authenticating often all cost milliseconds and user patience.

This is why the honest answer to almost every system design question in an interview or a review begins "it depends", and why that answer is only acceptable when followed by *on what*. Rakesh does not need five nines. He needs three, a bill under thirty thousand, and an address that is never stale for a delivery partner who is already on the road. Stating which pillars you are optimising, and which you are deliberately sacrificing, is the design. Everything after that is implementation.

![Rakesh balances scalability, reliability, availability, performance, maintainability, security, and cost around his pharmacy delivery system](images/02_concept_seven_pillar_tradeoffs_v2.png)

## The Pillars at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Pillar</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The question it answers</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How it is measured</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Scalability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does it hold up as load grows?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cost and latency per additional user</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Reliability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Does it do the correct thing?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Error rate, data-loss incidents</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Availability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Is it able to answer at all?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Uptime percentage, the nines</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Performance</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How long does a user wait?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">p50, p95, p99 latency and throughput</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Maintainability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How cheap is the next change?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Lead time to deploy, time to recover</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Security</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can it be misused?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attack surface, incidents, audit findings</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Cost</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can we afford to keep it running?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Monthly spend per active user</td>
    </tr>
  </tbody>
</table>

## Your Turn

Take Rakesh's pharmacy delivery service and write a one-page pillar profile for it, as if you were the engineer answering his three complaints.

For each of the seven pillars, write one sentence stating the target you would commit to, in a number wherever a number is possible. Availability as a percentage, latency as a p95 figure, cost as a monthly rupee ceiling. Vague targets like "should be fast" are the thing this exercise exists to break you of.

Then write the sentence most students never write: for each pillar, name what you are giving up to hit that target. If you promise 99.99 percent availability, say which pillar pays for it. If you promise a p95 under 300 milliseconds for the delivery partner's address screen, say how stale that address is allowed to be, in seconds, and who signs off on that number. A design nobody can price is a design nobody can approve, and the next module is entirely about how those numbers get extracted from the people who actually know them.
