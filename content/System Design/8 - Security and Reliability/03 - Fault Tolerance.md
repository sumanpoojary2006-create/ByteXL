## Introduction

Sameer's application goes down completely because the recommendations service stops responding.

The mechanism deserves attention because it is so ordinary. Recommendations does not crash or refuse connections; it simply stops replying. Every request that calls it waits. Because the call has no timeout, each waiting request holds a worker thread. Within ninety seconds every thread in the pool is blocked on a service the application could have done without entirely.

Pages that never touch recommendations stop loading. The checkout fails. The health check fails, so the load balancer removes healthy instances. A feature nobody was waiting for has taken down the entire application.

**Definition:** `Fault tolerance` is the ability of a system to continue delivering acceptable service despite the failure of some of its components, achieved by bounding the effect of each failure rather than by preventing failure.

![One failing dependency exhausting the threads of an otherwise healthy application](images/03_intro_sameer_thread_exhaustion.png)

## Every Remote Call Needs a Deadline

The most important and least glamorous control is the timeout, because without one there is no upper bound on how long a failure ties up a resource.

Two details make timeouts effective rather than decorative. The value should come from the **observed p99** of that call rather than a round number somebody liked, because a timeout longer than any successful call has ever taken is not protecting anything. And timeouts must be **shorter as you go deeper**: if the user-facing request has a three-second budget, a call three levels down cannot have a five-second timeout, or the outer request has already given up while inner work continues to consume resources.

The failure Sameer met, a dependency that hangs rather than refuses, is specifically the one timeouts address. A service that refuses connections fails fast and is easy to handle; a service that accepts and never answers is the dangerous case, and it is the more common one under load.

## Bounding the Blast Radius

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Mechanism</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it bounds</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Failure if misused</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Timeout</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How long one call can consume a resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Too short causes false failures and retries under load</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Retry with backoff</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transient faults</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Without backoff and a budget, retries amplify an outage</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Circuit breaker</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Repeated calls to a known-failing dependency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Badly tuned thresholds flap between open and closed</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Bulkhead</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How much of the resource pool one dependency can consume</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Under-used capacity if pools are sized too rigidly</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Idempotency</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The damage a retry can do</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weak key design turns a retry into duplicate work</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Graceful degradation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What the user loses when a part fails</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Silent degradation nobody notices or measures</td>
    </tr>
  </tbody>
</table>

The **bulkhead** is what would have saved Sameer directly. Named after ship compartments, it gives each dependency its own bounded slice of the resource pool, so that calls to recommendations can exhaust ten threads and never the other ninety. The optional dependency then fails alone rather than taking the application with it.

The **circuit breaker** complements it. After a threshold of failures it stops attempting the call for a period, failing immediately instead. That protects the caller from waiting and gives the struggling dependency room to recover rather than being hammered by traffic it cannot serve.

![Timeouts, retries, breakers, and bulkheads bounding the blast radius of a fault](images/03_concept_blast_radius_bounds.png)

## Retries Are the Mechanism Most Likely to Cause the Outage

Retrying is the obvious response to a failure and the easiest to get catastrophically wrong.

A service under strain receives retries from every client, which multiplies its load at precisely the moment it is least able to cope. What was a partial degradation becomes total, and the system cannot recover because the retry traffic never subsides. This is a **retry storm**, and it is a leading cause of outages that outlast their original trigger.

Three controls make retries safe. **Exponential backoff**, so each attempt waits longer than the last. **Jitter**, a random offset so that a thousand clients do not retry in lockstep. And a **retry budget**, capping retries as a proportion of total traffic, so the system cannot spend more than a small fraction of its capacity on them.

And the precondition underneath all of it: **only retry operations that are safe to repeat.** A retried payment without an idempotency key charges twice, which is the theme running through this entire course arriving one final time.

![Sameer contrasts a synchronized retry storm with exponential backoff, jitter, retry budgets, and idempotent safe retries](images/03_concept_retry_storm_safe_retries.png)

## Decide What Degraded Looks Like

The design question that Sameer's team never answered: which dependencies are essential, and which are optional?

Recommendations are optional. A page without them is slightly worse and entirely usable. Once that is decided, the implementation follows: a short timeout, a bulkhead, a circuit breaker, and a fallback that renders the page without the panel.

The discipline is to make that decision explicitly for every outbound call, and to state what the user sees in each degraded mode. A recommendations panel that quietly disappears is a good answer. A page that fails to load is not, and the difference is a design decision rather than a technical constraint.

## Test the Failure Paths, Because They Have Never Run

Code that handles a dependency being down is code that has usually never executed. The first time it runs is during an incident, which is the worst possible time to discover a bug in it.

The remedy is to fail things deliberately in a controlled environment. Make a dependency hang rather than refuse, since hanging is both harder and more common. Watch what happens to the thread pool. Confirm the timeout fires, the breaker opens, the fallback renders, and the alert reaches someone.

Ten minutes of that experiment teaches more than any amount of reading, and it is the only way to know whether the mechanisms above are configured or merely present.

## Redundancy Only Helps If Failures Are Independent

Adding a second instance doubles capacity and improves availability only when the two cannot fail for the same reason at the same time.

Shared dependencies defeat this quietly. Two instances behind one balancer, reading one database, using one identity provider, in one availability zone, are redundant against a process crash and not against anything else. The mathematics of availability assumes independence, and correlated failure is why a system with three of everything still experiences total outages.

Two questions expose it. **What do these replicas share?** Follow the list: power, network, hypervisor, region, credentials, configuration, deployment. And **what would a bad deployment do?** A defect rolled out simultaneously to all instances is perfectly correlated, which is why staged rollouts and canary releases are a reliability control rather than a process nicety.

## Failure Is Normal at Scale

A shift in mindset worth stating explicitly, because it changes how systems get designed.

At small scale, failure is an event: a machine dies occasionally and someone fixes it. At large scale, failure is a constant condition. With a thousand machines, something is always failing, and a design that treats failure as exceptional will spend all its time in the exception path.

The practical consequence is that recovery must be automatic and routine rather than manual and heroic. Instances are replaced rather than repaired. Health checks remove and restore capacity without anyone being paged. A failed request is retried safely because idempotency was designed in.

This is also why the mechanisms in this lesson are configured rather than coded per call site. A timeout policy, a retry policy, and a circuit breaker applied consistently through a client library or a service mesh survive the developer who did not read the guidelines, which is the same paved-road argument that appeared in the security lessons.

## Graceful Degradation Is a Product Decision

Deciding what a degraded system still does is not purely technical, and treating it as technical produces defaults nobody would have chosen.

The question is what to keep when capacity or a dependency is lost. An e-commerce site under strain might disable recommendations, personalisation, and review counts while protecting browse, search, and checkout, because those three are the revenue path. A messaging app might drop read receipts and typing indicators before message delivery.

Making that list in advance, with whoever owns the product, means the degradation is a designed experience rather than whatever happens to fail first. It also means the mechanism can be deliberate: feature flags that shed optional work under load, which is a control you can exercise rather than a failure you observe.

## Your Turn

List every outbound call in a service you know and mark each essential or optional. Then check what timeout each one has. In most codebases at least one has none, and that one is Sameer's outage waiting to happen.

For each optional dependency, write down what the user should see when it is unavailable, in concrete terms. If the answer is "an error page", the dependency is not really optional and the design has not absorbed the distinction.

Then check your retry configuration for the three controls: backoff, jitter, and a budget. Missing any of them means your retries are an amplifier rather than a recovery mechanism.

Finally, run the experiment. In a test environment, make one dependency hang rather than refuse connections, and watch your thread pool. Whatever you learn in that ten minutes is the most valuable thing in this lesson, and the next one deals with failures large enough that bounding them is not enough.
