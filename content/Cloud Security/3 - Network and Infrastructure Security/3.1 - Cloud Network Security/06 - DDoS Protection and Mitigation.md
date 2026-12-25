## Introduction

A clothing retailer runs a two-day sale. The engineering team has prepared carefully: autoscaling is configured generously, the database has read replicas, and the content delivery network is warmed.

The sale goes perfectly. The site stays up for both days, response times never exceed four hundred milliseconds, and nobody is paged. The team is congratulated in the Monday meeting.

Eleven days later the cloud bill arrives, and it is twenty-eight lakh rupees higher than the previous month. Investigation shows that a large share of the traffic during those two days did not come from customers. It came from a botnet, requesting the same set of large product images and the same expensive search endpoint, from tens of thousands of addresses, at a rate that looked exactly like enthusiasm.

The site never went down, because the architecture did precisely what it was built to do. It scaled. It scaled to serve an attack, obediently, for forty-eight hours, and billed the retailer for the privilege.

This is why a lesson on denial of service in a cloud course cannot be only about downtime. In an elastic environment, an availability attack often converts into a financial one, and the outcome depends on which limits you set. **DDoS protection** in the cloud is as much about bounding cost as about staying online.

**Definition:** A `denial of service` attack aims to make a service unavailable to legitimate users by exhausting a resource. A `distributed` denial of service, or DDoS, sources the attack from many machines at once, typically a `botnet` of compromised devices, which makes blocking by address ineffective.

![A retailer's site stays fast while autoscaling serves two days of attack traffic and raises the bill by twenty-eight lakh rupees](images/06_intro_ddos_financial_attack.png)

## Three Kinds of Attack, Three Kinds of Defence

Attacks are grouped by which resource they exhaust, and the grouping matters because the defences do not transfer.

**Volumetric attacks** consume bandwidth. The goal is simply to send more traffic than the connection can carry, measured in gigabits or terabits per second. `Amplification` is the usual technique: the attacker sends small requests, with your address forged as the sender, to servers that reply with much larger responses, so a modest amount of attacker bandwidth produces an enormous flood aimed at you.

**Protocol attacks** consume connection state rather than bandwidth. The classic is the SYN flood, which begins many connections and completes none, filling the table where the server tracks half-open connections until legitimate connections cannot be accepted. The traffic volume can be modest, which is what makes it efficient.

**Application layer attacks** consume your application's own resources. They send requests that look entirely legitimate and are expensive to serve: a search with no filters, a report generation, a login attempt that triggers a slow password hash. A few thousand requests per second, well chosen, can exhaust a database that would have survived a much larger flood of requests for a static image.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Type</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Exhausts</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Defended by</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Who defends it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Volumetric</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Bandwidth</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Absorbing capacity far larger than the attack</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The provider, largely automatically</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Protocol</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Connection state</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Managed load balancers that terminate connections</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mostly the provider</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application layer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Your CPU, database, and money</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rate limits, caching, bot detection, cost ceilings</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
    </tr>
  </tbody>
</table>

The last column is the honest summary of this lesson. Moving to a major cloud provider genuinely solves most of the first two rows, because absorbing a large flood requires capacity no individual organisation can build, and the providers have it. It does not solve the third row, and the third row is where the retailer's twenty-eight lakhs went.

![Volumetric, protocol, and application-layer DDoS attacks are matched to resource-specific defenses and cost boundaries](images/06_concept_ddos_defenses.png)

## What the Provider Does for You

Every major provider operates always-on protection at the network edge, included at no additional cost. Traffic entering their network is continuously analysed, and traffic matching known attack patterns is dropped before it reaches your resources.

Two properties of cloud infrastructure make this work.

**Anycast routing** advertises the same address from many locations worldwide, so an attack aimed at that address is naturally distributed across dozens of data centres rather than converging on one. An attack that would overwhelm any single site is divided into fragments that no single site notices.

**Scrubbing capacity** measured in terabits per second exists at the edge, shared across all customers, which is capacity no individual organisation would ever build for an event that may occur once in three years.

Paid tiers, such as advanced protection plans, add three things worth understanding before dismissing them as upsell: detection tuned to your application's normal traffic rather than generic thresholds, access to the provider's response team during an incident, and financial protection so that scaling charges incurred while under attack are credited back. That third item is the direct answer to the retailer's bill, and it is often the argument that justifies the subscription.

## What You Must Do Yourself

Five measures address the application layer, and they are ordered here by value for effort.

**Put a content delivery network in front of everything.** A CDN serves cached content from hundreds of locations, which means an attack requesting the same product images repeatedly is absorbed by the CDN and never reaches your servers. The retailer's attackers requested the same large images tens of thousands of times, which is exactly the traffic a CDN is built to serve for free from cache. A high cache hit ratio is a security control, which is not how most teams think about it.

**Never expose the origin.** A CDN and a WAF are worthless if an attacker can find the address of your actual servers and aim past the protection. Origin servers should accept traffic only from the CDN's ranges or through a private path, and historical DNS records, certificate transparency logs, and old subdomains regularly reveal origin addresses that teams believed were secret.

**Apply rate limits.** Limit requests per source, and set them per endpoint rather than globally: a login endpoint might permit ten attempts a minute from one source while a product page permits three hundred. This is the highest-value WAF feature from the previous lesson, and it defends against credential stuffing at the same time.

**Cap the scaling.** Autoscaling should have a maximum, chosen deliberately, and a budget alarm that fires when spend departs from normal. This is the control the retailer lacked entirely. There is a genuine trade here, because a maximum that is too low turns a financial attack back into an outage, and the right answer is a limit set above realistic peak demand with an alert well below it, so a human decides rather than a policy guessing.

**Make expensive operations cost the requester something.** Require authentication for the costly search, add a challenge when a source's behaviour looks automated, paginate results, and impose timeouts. An endpoint that performs two seconds of database work for an anonymous request is a denial of service vulnerability regardless of any attacker's intent.

## The Cost Question, Stated Plainly

The retailer's situation deserves a name because it is now common: `economic denial of service`, in which the attack does not remove your availability but converts it into a bill.

It is a genuine dilemma rather than a solved problem, and being able to articulate the trade is what a security engineer is for.

If you cap capacity strictly, an attack takes your site down, which costs you customers and revenue during an event you did not choose. If you let capacity scale freely, your site stays up and an attacker can, in principle, spend your money at a rate they control. There is no configuration that avoids both.

The workable position has three parts. Set a ceiling above genuine peak demand, so ordinary business events never touch it. Alert on spend velocity rather than on a monthly total, because a monthly threshold notices on the twelfth day. And decide the response in advance, in writing, so that a person at two in the morning is executing a decision rather than making one.

That written decision is worth drafting before you need it. It should say who may authorise raising the ceiling, who may authorise degrading service to protect cost, and what the business considers an acceptable outcome. A team that has never discussed this will spend the first ninety minutes of an incident debating philosophy.

## Responding While It Happens

A runbook for an active attack, in the order the steps actually matter.

1. **Confirm it is an attack and not success.** A product going unexpectedly viral looks similar in the first ten minutes. Traffic source distribution, request diversity, and conversion rate distinguish them quickly: real customers browse variously and occasionally buy, while attack traffic requests a narrow set of paths and buys nothing.
2. **Identify the pattern.** Which endpoints, which sources, which user agents, which countries, which request signatures. The mitigation follows from the pattern, and time spent characterising is not time wasted.
3. **Apply the narrowest effective block.** A rate limit on the one endpoint under attack, then a geographic or reputation filter if the sources concentrate, then broader measures. Broad blocks turn away legitimate customers, so they are an escalation rather than a starting point.
4. **Protect the expensive path.** If the attack targets a costly operation, disable or degrade that feature deliberately. Serving a slightly reduced site is a decision; having the database fall over is an accident.
5. **Engage the provider.** On a paid protection tier, their response team can act at the edge in ways you cannot from inside your account.
6. **Watch the spend, continuously**, and treat the ceiling as a live decision rather than a setting.

Two things belong on this list by their absence. Do not attempt to block individual addresses by hand, because a botnet has more addresses than you have patience. And do not pay a ransom demand accompanying the attack, both because payment marks you as a paying target and because a great many such demands accompany attacks the sender cannot actually sustain.

## Designing for Graceful Degradation

The deepest defence is architectural, and it belongs to the design principles of Module 6 as much as to this lesson.

A system that fails all at once has one outcome available under overload. A system built to shed load has several. Static content continues to serve when the database is struggling. Search degrades to cached popular results instead of live queries. Personalised recommendations disappear and the page still renders. Writes are queued rather than rejected.

The retailer's site survived because it scaled. A site designed to degrade would have survived by serving cached pages to unauthenticated traffic and reserving expensive operations for signed-in customers, at a fraction of the cost. That design is better on the ordinary days too, which is the usual sign that a security measure is actually an engineering improvement.

## Your Turn

Take any web application you know and list its five most expensive operations: the requests that consume the most database work, computation, or bandwidth per call.

For each one, write down whether it requires authentication, whether its result can be cached, and how many times per minute a single anonymous source can currently invoke it. The last column is your attack surface for an application layer attack, and for most applications at least one row will read "unlimited".

Now pick the worst row and write three mitigations: one rate limit with a specific number, one caching or degradation change, and one architectural change that makes the operation cheaper. Note which of the three you could deploy this afternoon and which would take a sprint, because in a real incident you will only have the first.

Finally, answer the retailer's question in advance. If an attack doubled your infrastructure spend every hour, at what number would you want a human woken up, and what would you want them empowered to do without asking anybody? Write those two answers as a single sentence each. That sentence is the shortest useful incident plan in this entire course, and almost no organisation has written it before the night it is needed.
