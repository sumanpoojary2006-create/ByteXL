## Introduction

An education trust runs a scholarship portal. Applications open on the first of June and close on the thirtieth, and in those thirty days about ninety thousand students apply, with two-thirds of them arriving in the final seventy-two hours. For the other eleven months the site serves a few hundred visits a day.

The trust's two servers are sized for the June peak. They cost the same in February, when they are almost entirely idle, as they do in June, when they are barely adequate. Someone must patch their operating systems, renew their certificates, and be reachable when a disk fills at midnight. The trust has one part-time technical volunteer.

The annual bill is not enormous, but the shape of it is absurd: they are paying for a year of capacity to serve three days of demand, and paying a person to look after machines that spend most of their existence waiting.

The alternative is not a cheaper server. It is an operating model in which there is no server to size, patch, or pay for when nobody is using it.

**Definition:** `Serverless` is a cloud operating model in which the provider allocates and manages compute resources on demand, the developer deploys only application code and configuration, billing is proportional to actual use, and idle capacity costs nothing.

![A technical volunteer compares year-round owned servers with a serverless scholarship portal that scales for the final application spike](images/10_intro_scholarship_serverless.png)

## Serverless Is Broader Than Functions

Students usually meet the term through function-as-a-service, which the next lesson covers in detail, and conclude that serverless means "small functions". It is wider than that, and the wider reading is the more useful one.

A serverless architecture is one assembled from managed components that share four properties: no servers for you to provision or patch, automatic scaling including scaling to zero, per-use billing, and built-in availability. Compute is one such component. So are managed databases that scale on demand, object storage, authentication providers, managed queues, API gateways, and content delivery networks.

The scholarship portal rebuilt this way has no machines in it at all:

```text
   Browser
     |
     v
  +-------------------+     static pages and assets
  | CDN + object      |     served from storage, no server
  | storage           |
  +-------------------+
     |
     v
  +-------------------+     +---------------------+
  |   API gateway     |---->| Functions           |  run only while a
  +-------------------+     | (submit, validate)  |  request is in flight
     |                      +---------------------+
     v                                |
  +-------------------+               v
  | Managed auth      |      +---------------------+
  +-------------------+      | Managed database    |
                             +---------------------+
```

In February this architecture costs a few hundred rupees, because almost nothing runs. In the last seventy-two hours of June it scales to whatever is needed without anyone being woken up. Nobody patches anything. For an organisation with one part-time volunteer, that operational property is worth more than the money.

## What You Give Up

The costs are real and specific, and choosing serverless without knowing them produces a different set of 2 a.m. problems rather than none.

**Cold starts.** When no instance is warm, the platform must allocate one, load your code, and initialise it before handling the request. Depending on runtime and package size this adds anywhere from tens of milliseconds to several seconds. It affects the first request after idleness and a proportion of requests during a sharp ramp, which means it lands exactly during the traffic spike you adopted serverless to handle. Mitigations exist, smaller deployment packages, lighter runtimes, provisioned warm capacity, but provisioned warmth is a paid, always-on reservation, which is the thing you were trying to avoid.

**Execution limits.** Serverless compute is bounded in duration, memory, and package size. Work that runs for an hour does not fit and must be restructured into steps, which is genuine redesign rather than configuration.

**Statelessness is mandatory.** Nothing survives between invocations, and you cannot rely on local disk, in-process caches, or long-lived connections. Any state must live in a managed store, and every piece of state you push outward is another call over a network.

**Database connections become a real constraint.** Traditional databases allow a bounded number of connections, and a serverless platform that scales to a thousand concurrent instances will attempt a thousand connections. This is a classic and expensive surprise, and it forces either a connection proxy or a data store designed for this pattern.

**Local development and debugging are harder.** A system made of managed services is difficult to run on a laptop, and its behaviour under load is difficult to reproduce. Testing shifts toward deployed environments, which is slower and needs discipline.

**Vendor lock-in is unusually deep.** This is not merely about the compute service, which is portable enough. It is that a serverless architecture is assembled from a specific provider's gateway, identity, queue, and database, each with its own semantics. Moving is not a port, it is a redesign. This may be an entirely acceptable trade, and it should be a decision rather than a discovery.

**The cost curve inverts at steady high load.** Per-request billing is excellent when usage is spiky and terrible when it is constant, because you are paying a premium for elasticity you are not using. There is a crossover point, and the next section is about finding it.

![A serverless application map separates customer responsibility for code, data, and access from provider-managed infrastructure and scaling](images/10_concept_serverless_responsibility.png)

## Where the Crossover Sits

The economics are the most decision-relevant part of this topic, and they are approachable with arithmetic rather than intuition.

Serverless bills roughly per request and per gigabyte-second of execution. A server bills per hour whether or not it is used. So the comparison is between *utilisation-weighted* cost and *provisioned* cost.

A workload at 2 percent average utilisation, like the scholarship portal, is paying for fifty times the capacity it uses on a server, and serverless is dramatically cheaper. A workload running steadily at 60 or 70 percent utilisation, twenty-four hours a day, is using what it pays for, and a reserved instance will usually be several times cheaper than the equivalent in per-request billing.

Two adjustments make this comparison honest, and both favour serverless more than the raw compute numbers suggest. First, include the cost of people: patching, on-call, capacity planning, and certificate renewal are real hours, and for a small team they are the dominant cost. Second, include the cost of over-provisioning for peaks you must survive, since a server sized for the June peak is idle capacity you have already bought.

The pattern that follows is what mature organisations actually do: **serverless for spiky, event-driven, and infrequent work, and provisioned capacity for steady high-volume work**, in the same system. The scholarship submission endpoint and the nightly report generator belong on different models, and treating "serverless or not" as an architecture-wide decision is the mistake.

## What Serverless Suits, and What It Does Not

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Good fit</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Why</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Poor fit</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Spiky or seasonal traffic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You pay for the peak only while it happens</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Steady high-volume services</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Event-triggered processing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The model is event-shaped already</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Long-running jobs and batch work</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Small teams without operations staff</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Patching and capacity are the provider's job</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Workloads needing sub-50 ms consistently</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prototypes and low-traffic internal tools</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Costs nothing while nobody uses them</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Systems needing portability across providers</td>
    </tr>
  </tbody>
</table>

One more consideration that rarely appears in comparisons and matters in practice: **serverless changes what your team spends its attention on, not just what it spends money on.** A team on servers thinks about capacity, patching, and process health. A team on serverless thinks about cost per request, cold starts, and the semantics of six managed services. Neither is free of operational thinking; the topics are simply different, and the second set is unfamiliar enough that teams often underestimate the learning.

## Your Turn

Take a small system you have built and price it both ways, with real numbers rather than impressions.

For the server model, take the smallest instance that could handle your peak, multiply by hours in a month, and add an honest estimate of the human time spent per month on patching, monitoring, and incidents. For the serverless model, estimate requests per month and average execution time, and apply your provider's published per-request and per-gigabyte-second rates. Then calculate your average utilisation: the fraction of provisioned capacity actually used across a month.

You will usually find a clear answer, and more importantly you will find the crossover: the utilisation at which the two costs meet. Knowing that number for your own workload is what turns this from a preference into an engineering decision.

Then design for the failure mode that is unique to this model. Write down what a user experiences on a cold start of your slowest path, and what your traffic pattern implies about how often that happens. If your answer is "the first applicant every morning waits three seconds", that may be entirely acceptable; if it is "a third of applicants during the June rush wait three seconds", it is not, and you have found the thing to measure before committing. The next lesson goes inside the compute part of this model and looks at the function as a unit of deployment in its own right.
