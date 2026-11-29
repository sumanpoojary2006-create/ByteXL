## Introduction

Bhavna's catalogue service serves a festival sale, and the database saturates at 11 a.m. while the application servers sit at thirty percent CPU.

The arithmetic explains it. Four hundred requests a second are arriving, and roughly three hundred and eighty of them ask for the same twenty products. Each request rebuilds the same response from scratch: the same product row, the same price calculation, the same stock lookup, the same three joins. Ninety-five percent of the work the database is doing is identical to work it finished a moment earlier.

Nothing is broken. The system is simply computing the same answer several hundred times a second because nobody told it not to.

**Definition:** `Caching` stores a reusable result closer to the consumer so that later requests avoid recomputing it, trading freshness, memory, and a permanent question about correctness for latency and load.

![The same popular response computed repeatedly while the database saturates](images/01_intro_bhavna_repeated_work.png)

## Cache Only What Is Reused

A cache is worth having when the same key is requested many times within its lifetime, and worth nothing when every request is unique.

That sounds obvious and is routinely skipped. Teams add a cache because caching is what you do about slowness, without measuring the **reuse rate**: how many times the same response is produced within a given window. Bhavna's catalogue has a reuse rate of roughly twenty to one during the sale, which is excellent. A per-user dashboard assembled from that user's own data may have a reuse rate near one, where a cache adds memory, complexity, and a staleness risk in exchange for nothing.

Measure it before building. Log the cache key that *would* have been used for a day, count the repeats, and you have the answer without writing the cache.

## The Strategies, and What Each Commits You To

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Strategy</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How a read works</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Main risk</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Suits</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Cache-aside</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application checks the cache, and on a miss reads the source and stores it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every caller must implement it identically; one that forgets creates inconsistency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The default for most application caching</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Read-through</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The cache itself loads from the source on a miss</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Couples you to the cache provider's loader</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">When one library owns all access to a dataset</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Write-through</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Writes go to cache and source together</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Higher write latency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Read-heavy data that must never be stale</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Write-behind</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Writes go to cache and are persisted asynchronously</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A window in which acknowledged data can be lost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Metrics and counters, not money</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>CDN edge</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Served from a location near the user</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Invalidation is slow and sometimes partial</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Static assets and cacheable public responses</td>
    </tr>
  </tbody>
</table>

Cache-aside is the one to know properly because it is the most common. Its weakness is that the discipline lives in every caller rather than in one place, which is a Module 3 problem: the correct fix is to put the cache behind the repository or service method so there is exactly one code path, not to remind everyone to check the cache first.

## Freshness Is a Requirement, Not an Accident

Every cached value is potentially wrong, and the design question is how wrong you are willing to be, for how long, and who decided.

The useful discipline is to state **acceptable staleness per item, in seconds, agreed with someone who owns the consequence**. A product description may tolerate an hour. A price may tolerate five seconds. A stock level during a flash sale may tolerate none at all, which means it should not be cached, or should be cached with a mechanism that invalidates on write.

Two mechanisms control it. **Expiry** sets a lifetime after which the entry is discarded, which is simple and bounds staleness without knowing anything about writes. **Invalidation** removes or replaces the entry when the underlying data changes, which is precise and requires every writer to remember, making it the harder of the two to keep correct.

Most systems use expiry as the safety net and invalidation as the optimisation, because expiry fails safe when invalidation is forgotten.

![Cache placement, expiry, invalidation, and what happens on a miss or a failure](images/01_concept_cache_placement.png)

## The Key Is Part of the Correctness

A cache key must include everything that changes the answer, and the classic incident in this area comes from omitting something.

If the response varies by user, currency, region, language, or permission level, each of those belongs in the key. A cached response keyed only on the product identifier will serve one user's personalised price to another, and will serve a rupee price to someone browsing in dollars.

The most serious form is caching a personalised response under a shared key, which is a correctness and privacy failure rather than a performance one, and it has produced real incidents where users saw each other's data. The rule that prevents it: **anything that appears in the response must appear in the key, or be provably identical for all callers.**

## The Stampede Is What Takes Systems Down

The failure worth designing against explicitly is the **cache stampede**, sometimes called a thundering herd.

A popular key expires. In that instant, every concurrent request for it misses. All of them query the database. All of them compute the same value. The cache was protecting the database right up to the microsecond it stopped, and the load arrives all at once rather than spread out.

Three defences, usually combined. A **lock** so that only the first request recomputes while the others wait for its result. **Staggered expiry**, adding a small random offset to each entry's lifetime so that keys populated together do not expire together. And **serving stale while refreshing**, returning the expired value immediately and recomputing in the background, which keeps latency flat at the cost of a brief extra staleness.

The related failure is the **cache that has become load-bearing**. If the database can no longer serve full traffic without the cache, the cache is a dependency rather than an optimisation, and losing it is an outage. Most teams do not know which situation they are in, because the cache has never been cold in production.

## Where to Put the Cache

Placement decides how much work is avoided and how hard invalidation becomes, and the two pull against each other.

**In-process**, inside the application's memory, is the fastest possible lookup and is per-instance, so ten instances hold ten copies that can disagree, and invalidating one does not invalidate the others. It suits small, rarely-changing reference data such as a currency table.

**A shared cache**, such as a distributed key-value store, is one authoritative copy that all instances see, at the cost of a network round trip. This is the default for application caching and where most of Bhavna's benefit would come from.

**At the edge**, in a content delivery network, avoids reaching your infrastructure at all, which is the largest saving available and the hardest to invalidate, since purging across a global network takes time and is not always complete.

**Inside the database**, as a query or buffer cache, requires no application change and helps only with repeated identical queries.

The pattern most systems converge on is a shared cache for application data and an edge cache for static assets and public responses, with in-process caching reserved for data that is tiny and nearly immutable.

## Eviction Is Not the Same as Expiry

Two mechanisms remove entries and they are frequently confused.

**Expiry** removes an entry because it is too old, and it is about correctness. **Eviction** removes an entry because the cache is full, and it is about capacity. A cache under memory pressure will evict entries that have not expired, which means a value you expected to be cached for an hour may vanish in a minute.

The consequence is that a cache sized too small behaves like no cache at all under load, because the hit rate collapses exactly when traffic peaks and the working set exceeds the memory available. Watching **hit rate** rather than just latency is what reveals this, and a falling hit rate under load is the signal that the cache is undersized rather than misconfigured.

## Your Turn

Take an endpoint you know and estimate its reuse rate: how many times the same response is produced within a minute. That single number decides whether caching is worth anything here at all.

Then design the key on paper, listing every input that changes the response. Check it against the personalisation trap by asking whether two different users could ever be served each other's answer. If you cannot rule that out from the key alone, the key is incomplete.

Now state the acceptable staleness in seconds and name the person who would agree to it. "A few seconds" is not a specification, and the difference between five seconds and sixty is the difference between a design and a guess.

Finally, answer the two questions that separate a cache from an incident. What happens when this key expires under peak load and two hundred requests miss simultaneously? And what happens if the cache is entirely unavailable for ten minutes? If the answer to the second is that the site goes down, you have a dependency you have not accounted for, and the next lesson is about distributing load across things that can fail.
