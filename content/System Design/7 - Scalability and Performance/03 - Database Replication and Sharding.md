## Introduction

Zoya's regional application is outgrowing its database, and the team's proposal is to shard.

The proposal deserves a question first: which resource is actually exhausted? Read queries, write throughput, or storage? The answer turns out to be reads, by a wide margin. Writes are comfortable and the data would fit on a single machine for another three years.

That matters because sharding and replication solve different problems, and the team is proposing the hardest and least reversible option for a problem the easier one solves.

**Definition:** `Replication` keeps copies of the same data on several nodes, primarily to scale reads and survive failures. `Sharding` splits different subsets of the data across nodes, primarily to scale writes and storage beyond one machine.

![Reads served from copies while writes are split across independent partitions](images/03_intro_zoya_read_capacity.png)

## Replication Buys Reads and Survival

With replication, writes go to a primary and are copied to replicas that serve reads. Adding replicas adds read capacity, and losing the primary means promoting a replica rather than losing the system.

The consequence that shapes application design is **replication lag**. A replica is behind the primary by some interval, usually milliseconds and occasionally much more under load.

That produces the failure users report as data loss. Someone updates their profile, the write goes to the primary, the next page reads from a replica that is two hundred milliseconds behind, and they see their old details. They conclude the save failed and do it again.

This is the **read-your-writes** problem, and it must be a deliberate decision rather than a discovery. The usual remedies are to route reads that follow a write from the same user back to the primary for a short window, or to wait for the replica to catch up before reading.

Replication also comes in two flavours with a sharp trade. **Asynchronous** replication acknowledges the write as soon as the primary has it, which is fast and can lose recent writes if the primary fails before copying them. **Synchronous** replication waits for a replica to confirm, which removes that window and adds latency to every write. Money usually justifies the second; a feed does not.

## Sharding Buys Writes and Costs Almost Everything Else

Sharding splits the data so that no node holds all of it, which is the only way past the write and storage ceiling of a single machine. It is also among the least reversible decisions in this course.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Technique</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Primary goal</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Key challenge</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Read replica</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scale reads</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Replication lag and read-your-writes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Synchronous replica</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reduce data-loss risk</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Added write latency</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Multi-region async</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Regional availability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Conflicts and visible staleness</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Range sharding</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Locality and range scans</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hot ranges, especially recent time</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hash sharding</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Even distribution</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Range queries must visit every shard</td>
    </tr>
  </tbody>
</table>

The **shard key** is the decision that determines whether sharding helps or hurts, and it must satisfy three things at once: distribute data evenly, be present in most queries so requests can be routed to one shard, and keep related data together.

Those requirements conflict, which is what makes it hard. Sharding orders by order identifier distributes beautifully and makes "all orders for this customer" query every shard. Sharding by customer identifier keeps that query on one shard and risks a **hot shard** if one customer is enormous.

![Shard key choice, distribution, cross-shard queries, and rebalancing](images/03_concept_replication_and_shards.png)

## What You Lose

Three capabilities degrade or disappear once data is split, and application code must absorb the difference.

**Transactions across shards** are not practical in most systems, so an operation touching two customers on two shards becomes a saga with compensation, exactly as in the microservices lesson.

**Joins across shards** must be done in the application, by querying each shard and combining, which is slower and more code than the database was doing for free.

**Unique constraints across shards** stop being enforceable by the database, because each shard only knows its own rows. Global uniqueness needs a separate mechanism.

Add to these that **rebalancing is a project**. Adding shards means moving data while serving traffic, which is why consistent hashing appears here, exactly as it did in the peer-to-peer lesson: it limits how much data moves when the shard count changes, rather than remapping everything.

## Exhaust the Cheaper Options First

Zoya's team should work down this list before sharding, and most teams find their answer before reaching the end.

1. **Index properly**, using the plan-reading method from Module 6. A missing index is the most common cause of a database that appears to need scaling.
2. **Cache** the hot reads, from the first lesson of this module.
3. **Move to a larger instance.** Unglamorous, immediate, and frequently buys years.
4. **Add read replicas** if reads are the constraint, which is Zoya's actual situation.
5. **Split by function**, moving one heavy table or subsystem to its own database, which is far simpler than sharding a table.
6. **Shard**, only if writes or storage genuinely exceed one machine.

The ordering reflects both cost and reversibility. Steps one to four are reversible in days. Step six is reversible in quarters, if at all, which by the first lesson of this course is exactly where the analysis effort belongs.

## Failover Is Where Replication Is Actually Tested

Replication is usually adopted for read capacity and justified by resilience, and the resilience half is the part that goes untested.

Promoting a replica when the primary fails raises questions that must be answered in advance. **Who decides**, and is it automatic or a human call? Automatic failover is fast and can trigger on a network blip, promoting a replica while the original primary is still alive and accepting writes, which is **split brain** and produces two divergent copies that must later be reconciled by hand.

**What happens to writes accepted by the old primary but not yet replicated?** With asynchronous replication they are simply lost, and somebody must decide whether that is acceptable before the incident rather than during it.

**How do applications find the new primary?** If the address is in configuration, every application needs redeploying; if it is behind DNS, the failover waits for cached records to expire.

The practical requirement is the same as the disaster recovery lesson: a failover that has never been rehearsed is a hypothesis. Teams that practise it discover the connection strings, the credentials, and the DNS record long before the night it matters.

## Read Replicas Change the Application, Not Just the Infrastructure

A final point that is easy to underestimate when replicas are proposed as an infrastructure change.

Routing reads to replicas requires the application to classify every read as tolerant of staleness or not, which is a change to application code and to the reasoning behind it. It also requires a policy for what happens when a replica is unavailable, and for how far behind is too far behind to serve.

Teams that treat this as purely an infrastructure task end up with a default that routes everything to replicas, and then spend months chasing intermittent bugs where users see stale data after their own writes. The classification work is the real project, and doing it deliberately is what makes the capacity gain safe.

## Your Turn

Establish which resource is actually your constraint, with numbers: read queries per second, write queries per second, and total data size against what a single large instance can hold. Most teams discover the answer is reads, and that the proposal on the table was for writes.

If it is reads, list every read in your application and mark each as "may be stale" or "must be current". That list is your replica routing policy, and the must-be-current entries are the read-your-writes cases that would otherwise generate support tickets describing data loss.

If it is genuinely writes or storage, choose a candidate shard key and test it on paper against your five most frequent queries, writing down how many shards each would touch. If most touch all of them, the key is wrong, and discovering that on paper costs an afternoon rather than a quarter.

Finally, write down what your largest single customer or tenant represents as a share of the data. If one key would land ten percent of your rows on one shard, you have a hot shard before you start, and the design needs to account for it rather than hope.
