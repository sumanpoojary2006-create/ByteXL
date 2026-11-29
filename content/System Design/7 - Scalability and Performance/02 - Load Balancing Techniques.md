## Introduction

Tarun's dashboard shows eight application servers, all reporting healthy. Two are at ninety-five percent CPU and three are nearly idle.

The instances are identical, built from the same image and deployed by the same pipeline. What differs is which requests each one received, and that is decided by a component most teams configure once during setup and never revisit.

The uneven load is not a mystery. It is the predictable result of distributing requests evenly when the requests themselves are not even.

**Definition:** `Load balancing` distributes incoming requests across service instances to improve throughput, availability, and resource utilisation, using an algorithm that decides which instance receives each request.

![Healthy instances receiving very uneven shares of traffic](images/02_intro_tarun_uneven_load.png)

## Layer 4 and Layer 7 Are Different Tools

Balancers operate at one of two levels, and the choice determines what is possible.

A **layer 4** balancer works with addresses and ports and does not inspect the request. It is fast, cheap, protocol-agnostic, and knows nothing about what it is routing. It cannot retry a failed request intelligently, because it does not know whether the request was safe to retry.

A **layer 7** balancer reads the HTTP request. That lets it route by path, header, or cookie; terminate encryption; retry idempotent requests; inject tracing headers; and shift a small percentage of traffic to a new version. Nearly everything interesting happens here, at some cost per request.

Most systems want layer 7 at the edge for the routing and observability, and sometimes layer 4 deeper inside where raw throughput matters more than intelligence.

## The Algorithm Explains Tarun's Dashboard

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Technique</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How it decides</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Good fit</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Why it can go wrong</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Round robin</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Next instance in rotation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stateless instances, similar request cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Ignores current load; expensive requests pile up unevenly</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Least connections</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Instance with fewest open connections</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Long-lived or variable-cost requests</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Connections differ in cost; a cheap one counts the same as an expensive one</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Weighted</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Proportional to configured capacity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mixed instance sizes, canary releases</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weights go stale when the fleet changes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Consistent hashing</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hash of a key selects the instance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cache affinity, sticky workloads</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Some keys still move when the fleet resizes</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Latency-aware</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prefers instances responding fastest</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Heterogeneous or degraded instances</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can stampede onto a recovering instance</td>
    </tr>
  </tbody>
</table>

Tarun is almost certainly on round robin. It distributes requests evenly, and his requests are not evenly expensive: a report generation costs a hundred times a health check. Two servers that happened to receive several reports each are saturated while others handle trivial traffic.

The fix is either **least connections**, which approximates cost by duration, or separating expensive endpoints onto their own pool so that one workload cannot starve another. The second is usually better and is the bulkhead idea arriving at the routing layer.

## The Health Check Is Doing More Than You Think

A balancer only helps if it knows which instances are healthy, and most health checks are far shallower than the confidence placed in them.

A check that confirms the process is listening on a port will happily keep sending traffic to an instance whose database connection pool is exhausted, whose disk is full, or whose dependency is unreachable. The instance is running and useless, and the balancer cannot tell.

A useful check verifies that the instance can actually do its job: that it can reach its critical dependencies and is not in a degraded state. The counterweight is that a check which is too strict causes an instance to remove itself over a transient blip, and if the dependency it checks is shared, **every** instance fails the check simultaneously and the whole fleet leaves the pool at once, turning a partial degradation into a total outage.

The usual resolution is two checks: a shallow **liveness** check deciding whether to restart the process, and a deeper **readiness** check deciding whether to send it traffic, with the readiness check deliberately not failing on shared dependencies.

![Distribution algorithms paired with health checks, draining, and redundancy](images/02_concept_balancing_and_health.png)

## Draining, Sessions, and the Balancer Itself

Three operational details cause most of the remaining trouble.

**Draining.** Removing an instance without letting in-flight requests finish converts every deployment into a burst of user-visible errors. A correct removal stops new requests, waits for existing ones to complete or time out, and only then terminates. If your error rate rises on every release, this is usually why.

**Session affinity.** If a server holds session state in memory, requests from one user must return to the same instance, which is called sticky sessions. It works and it undermines balancing, because load follows users rather than capacity, and it makes instance loss user-visible. The better answer is the stateless design from the client-server lesson: put session state in a shared store so any instance can serve any request.

**Long-lived connections.** With persistent connections or WebSockets, distributing *new* connections evenly does not distribute *work* evenly. A fleet that scales out may see no relief at all, because existing connections stay where they are. Systems in this situation need connection lifetimes or deliberate rebalancing.

Finally, the balancer is itself a component that can fail, and a single one is a single point of failure in front of everything. Production arrangements use redundant balancers with health-checked failover, usually provided by the platform.

## Balancing Happens at Several Layers

Tarun's problem is at one balancer, and a real system distributes load at three or four levels, each with different properties.

**DNS** distributes across regions or data centres by returning different addresses. It is coarse, cached by resolvers for as long as the record's lifetime, and therefore slow to react to a failure, which is why DNS-based failover is measured in minutes rather than seconds.

**A network or application balancer** distributes across instances within a region, which is the layer this lesson has been about.

**A service mesh or client-side balancer** distributes calls between internal services, often making the decision inside the caller with knowledge of which instances are healthy, which avoids a network hop and moves the logic into every client.

**The database layer** distributes reads across replicas, which is the next lesson.

Knowing which layer a problem lives at prevents the common error of tuning the wrong one. Uneven CPU across instances in one region is not a DNS problem, and slow failover between regions is not fixed by a better algorithm inside one.

## Rate Limiting Belongs Here Too

A balancer that distributes load perfectly still forwards more traffic than the fleet can serve if that traffic arrives, which is where the system falls over rather than degrading.

**Rate limiting** caps how much any one client may send, protecting against both abuse and an accidental loop in somebody's integration. **Load shedding** goes further: when the system is beyond capacity, it rejects a proportion of requests immediately rather than accepting everything and serving all of it slowly.

Shedding feels wrong and is usually correct. A system accepting more work than it can complete makes every request slow, times out across the board, and often collapses entirely, whereas one that refuses ten percent quickly keeps ninety percent healthy. The layer 7 balancer is the natural place for both, because it is the first component that sees the request and the last that can cheaply refuse it.

## Autoscaling Interacts With Balancing

Adding instances automatically under load sounds like it removes the problem, and it introduces two of its own.

**New instances start cold.** They have empty caches, unwarmed connection pools, and just-in-time code that has not been compiled. A latency-aware balancer will see them responding slowly and send them less traffic, which is correct. A least-connections balancer will see them with zero connections and send them a burst, which is exactly wrong and can knock a starting instance over before it stabilises. Slow-start or warm-up settings exist for this and are frequently left at defaults.

**Scaling reacts after the fact.** Provisioning takes time, so a sharp spike is absorbed by the existing fleet while new capacity arrives, which means the balancer must survive the gap. Rate limiting and shedding cover that window, and scaling on a leading signal such as queue depth beats scaling on CPU, which only rises once the damage is done.

## Your Turn

Take a service with more than one instance and plot two things over a busy hour: requests per instance, and CPU per instance. If the two do not track each other, you have Tarun's situation, and the gap tells you that request cost varies more than the algorithm assumes.

Then read your health check and write down one failure the instance could be experiencing that the check would not catch. An exhausted connection pool and a full disk are the usual answers. Decide deliberately whether that failure should remove the instance from rotation, and whether checking it could take the whole fleet out at once.

Finally, walk through a deployment in your head. When an instance is removed, what happens to the requests it is currently serving, and to any client holding a persistent connection to it? If the answer is that they fail, you have found the reason your error rate spikes on every release, and the fix is draining rather than a faster rollout. The next lesson takes the same question to the data layer, where the instances are not interchangeable.
