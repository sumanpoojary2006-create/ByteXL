## Introduction

Nikhil needs thumbnails. His marketplace lets sellers upload product photos, and each photo needs three resized versions.

His first approach is a server running continuously, polling a database for unprocessed photos every ten seconds. It works, and it is idle 97 percent of the time, because sellers upload in bursts of a few dozen and then nothing for hours. He is paying for a machine to sleep, and the ten-second poll means a seller sometimes waits ten seconds for a thumbnail that takes two hundred milliseconds to produce.

The alternative is to stop thinking about a program that runs and starts asking what should happen *when a photo is uploaded*. Write only the resizing logic, attach it to the upload event, and let the platform run it once per photo, in parallel, with nothing running in between.

That shift, from a process you keep alive to a piece of logic attached to an event, is the whole idea, and it changes how the code must be written.

**Definition:** `Function-as-a-Service` is a compute model in which you deploy individual functions rather than applications, and the platform executes each function in response to an event, allocating an instance per concurrent invocation and charging only for execution time.

![Nikhil replaces an idle polling server with parallel resize functions triggered by product-photo uploads](images/11_intro_nikhil_event_functions.png)

## The Execution Model, Which Explains Everything Else

Almost every practical rule about writing functions follows from how the platform runs them, so it is worth understanding precisely.

When an event arrives and no instance is available, the platform performs an **initialisation**: it provisions an execution environment, loads your code, and runs any module-level setup. That is the cold start. It then runs your handler.

When the handler returns, the instance is not destroyed. It is frozen and kept for a while in case another event arrives. A later event reuses it and skips initialisation, which is a **warm start**. After some idle period the instance is discarded.

```text
   event 1 -->  [ init: load code, connect ]  [ handler ]   cold, slow
                                                  |
                                              (frozen)
   event 2 -->                                [ handler ]   warm, fast
   event 3 -->  [ init ] [ handler ]                        second instance,
                                                            because event 2 is
                                                            still running
```

Three consequences follow, and they are the ones that catch people out.

**One instance handles one event at a time.** Concurrency is achieved by running more instances, not by threading within one. This makes the model simple to reason about and means a hundred simultaneous uploads may mean a hundred instances, each opening its own database connection. That is the connection-exhaustion problem from the previous lesson, arriving from the inside.

**Initialisation code runs once per instance, not once per event.** This is the single most useful optimisation available: create database clients, load configuration, and compile expensive objects at module level, outside the handler, so warm invocations reuse them. Doing that work inside the handler pays the cost on every event.

**You may not rely on reuse, and you may not rely on isolation either.** An instance might be reused, so state left in a global variable can leak from one invocation to the next, which is a real source of subtle bugs when the leaked value is a previous user's data. And it might not be reused, so a cache you populate may vanish at any moment. Write as if state never persists, and clean up anything you must not leak.

![Nikhil explains cold starts, warm reuse, frozen instances, client reuse, and concurrency across function instances](images/11_concept_faas_lifecycle.png)

## Triggers Decide the Shape of the Problem

A function is defined as much by what invokes it as by what it does, and the trigger determines retry behaviour, ordering, and how failures surface.

- **HTTP**, through an API gateway. Synchronous, so the caller waits, cold starts are user-visible, and there is no automatic retry; the client decides.
- **Queue or stream.** Asynchronous, at-least-once, with the platform retrying failed invocations and typically a dead letter queue behind them. Everything from the message queue lesson applies.
- **Object storage.** Nikhil's case: an upload emits an event and the function runs. Asynchronous and retried, and note that the same upload may occasionally trigger two invocations, so the resize must be idempotent, which it naturally is if the output path is derived from the input.
- **Schedule.** A cron replacement, and the cleanest use of the model, since a job that runs for forty seconds once an hour is exactly the workload a permanent server wastes money on.
- **Database change streams.** React to a row being written, which is how a great deal of glue between systems now gets built.

The reason to enumerate these is that the retry semantics differ, and a function written without knowing which trigger it serves will handle failure wrongly. A function invoked from HTTP that throws returns a 500 to a user. The same function on a queue trigger will be retried three times and then set aside, and if it has already sent an email before failing, the user gets four.

## How the Code Must Be Written

The constraints add up to a recognisable style.

**Single purpose.** One function does one thing well: resize an image, validate a payload, send a notification. A function with an `if action ==` chain at the top has become a small monolith with a worse deployment story.

**Stateless.** Every fact the function needs arrives in the event or is fetched from a store. Local disk is temporary and unshared.

**Idempotent.** Given at-least-once triggers, running twice must be safe. Deriving output identifiers from input identifiers is the easiest way to get this for free.

**Fast to initialise.** Package size directly affects cold start. A dependency tree pulled in for one utility function is paid for on every cold start of every instance.

**Configured, not hard-coded.** Bucket names, table names, and endpoints come from environment configuration, since the same function runs in several environments.

**Defensive about time.** Functions have a hard execution ceiling. Work that might exceed it must be split, and the split must be resumable, because being killed at the limit is not a graceful shutdown.

## The Anti-Patterns Worth Naming

Three failure modes account for most disappointing FaaS systems.

**The function pinball.** Function A calls function B synchronously, which calls C, which calls D. Each hop adds a cold-start risk and network latency, billing is incurred for every function while it waits for the next, and no single place describes the flow. Chaining functions synchronously is the most common way to build something slower and more expensive than the server it replaced. The remedy is to connect functions through queues or a managed workflow service, so that each completes and hands off rather than waiting.

**The distributed monolith in miniature.** Forty functions that must be deployed together in a specific order because they share assumptions about a data shape. All the coordination cost of many deployables with none of the independence.

**The wrong workload.** A machine learning model requiring four gigabytes of memory and thirty seconds of warm-up, invoked once a second. Every constraint of the model is being fought at once. This belongs in a container that stays alive.

That last one generalises into the honest comparison. **FaaS suits work that is event-shaped, short, and intermittent. A long-running container suits work that is continuous, stateful, latency-sensitive, or heavy to initialise.** Most real systems use both, and choosing per workload rather than per organisation is what separates a considered architecture from a fashionable one.

## FaaS at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Aspect</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Function-as-a-Service</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Long-running container</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unit deployed</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A function</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An application</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Concurrency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One event per instance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many requests per process</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Idle cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Zero</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Full price</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Startup latency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cold starts on the request path</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Paid once at deployment</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">In-memory caching</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unreliable, per instance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Straightforward</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Best for</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Event glue, scheduled jobs, bursty work</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Steady APIs, stateful or heavy services</td>
    </tr>
  </tbody>
</table>

## Your Turn

Design Nikhil's thumbnail pipeline properly, on paper, as a function.

Specify the trigger, the exact event payload you expect, and what the function does with it. Then work through the questions the execution model forces. What runs at module level and what runs inside the handler, and why does that distinction cost or save money? What happens if the same upload event is delivered twice, and does your output naming make that harmless? What happens if the photo is a 40-megapixel image that exceeds your memory limit, and how do you find out that it happened? What happens if the resize succeeds but writing one of the three outputs fails, leaving the job half done?

Then take one workload from a project of your own that currently runs on a schedule or in a permanently running process, and decide honestly whether it belongs here. Estimate how many seconds per day it actually spends working. If the answer is under a few minutes, you are paying for a machine to sleep, exactly as Nikhil was. If the answer is most of the day, leave it where it is. That single calculation is the whole decision, and the next lesson pulls this module together into a method for making choices like it across every style you have now met.
