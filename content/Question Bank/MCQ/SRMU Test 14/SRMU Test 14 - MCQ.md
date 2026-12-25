# SRMU Test 14 - MCQ (new questions)

The twelve questions SRMU Test 14 was missing: 2 Operating Systems, 7 Introduction to System Design and Scalability, 3 End-to-End Application Architecture and Case Study.
Subject `tactical`, 2 marks each, no tags, all `hard`. Topics and subtopics reuse ByteXL's existing taxonomy. Explanations below are the authoring record; the uploaded questions carry none.

## Question 1 (hard / apply / memory-management / demand-paging)

A workstation takes 100 nanoseconds to read a word from memory when the page is resident, and 8 milliseconds to service a page fault. Profiling a design tool shows one fault for every 1,000 memory references. What is the effective memory access time the tool actually sees?

1. About 108 nanoseconds per reference
2. About 8.1 microseconds a reference **(correct)**
3. About 8 milliseconds a reference
4. About 900 nanoseconds a reference

**Answer:** 2

**Explanation:** The effective time is the weighted average of the two paths: 0.999 x 100 ns plus 0.001 x 8,000,000 ns, which is 99.9 ns plus 8,000 ns, or roughly 8.1 microseconds. The figure near 100 nanoseconds is the tempting one, because a fault rate of one in a thousand sounds negligible, but a fault costs 80,000 times a resident access, so even a rare fault dominates the average: this is why demand paging is tuned on fault rate rather than on hit rate. The 8 millisecond figure ignores the 999 fast references, and 900 nanoseconds corresponds to no arithmetic on these numbers.

## Question 2 (hard / evaluate / processes-and-scheduling / scheduling-algorithms)

A time-sharing server runs round robin with a 100 ms quantum, and each context switch costs 1 ms. To sharpen response time for interactive sessions, an engineer proposes cutting the quantum to 4 ms. What does that do to the fraction of CPU time lost to switching?

1. It rises from about 1 per cent to about 4 per cent
2. It is unchanged, as a switch still costs 1 ms
3. It falls, since each switch now moves less work
4. It rises from about 1 per cent to about 20 per cent **(correct)**

**Answer:** 4

**Explanation:** Each slice costs one switch, so the overhead is the switch time over the slice plus the switch: 1/101, near 1 per cent, against 1/5, which is 20 per cent. The unchanged answer is the tempting one, because the cost of a single switch really does not move, but shrinking the quantum makes switches twenty-five times more frequent, and it is the frequency that sets the tax. Four per cent comes from reading the new quantum as a percentage rather than computing the ratio, and overhead cannot fall, because no less work is saved and restored per switch.

## Question 3 (hard / apply / system-design / scalability-and-performance)

A booking service sustains 2,000 requests a second, and each request holds one worker thread for an average of 50 ms from start to finish. Ignoring any headroom for queueing, how many worker threads must be resident for the service to keep up?

1. About 100 threads **(correct)**
2. About 40 threads
3. About 1,000 threads
4. About 2,000 threads

**Answer:** 1

**Explanation:** Little's Law gives the number in flight as the arrival rate times the time each one stays: 2,000 a second times 0.05 seconds is 100. The figure of 2,000 is the tempting one, because that is the headline throughput, but a thread is only busy for a twentieth of a second, so one thread serves twenty requests a second and the fleet needs a fraction of the request count. Forty inverts the relationship, and 1,000 halves the request rate rather than scaling it by the residence time.

## Question 4 (hard / analyze / system-design / scalability-and-performance)

A product page is cached with a 60-second time to live and is read 50,000 times a second. Every 60 seconds the database saturates for a moment and latency spikes, then recovers on its own. Enlarging the cache changes nothing. What is the most likely cause?

1. The cache evicts the entry early because memory is short
2. The time to live is too long, so readers are served stale data
3. The entry expires and every reader rebuilds it at once **(correct)**
4. The database query plan regresses as its statistics go stale

**Answer:** 3

**Explanation:** This is a cache stampede: at the instant the entry expires there is no cached copy, so all 50,000 readers in that moment miss and hit the database with the same query, and the load subsides as soon as one of them repopulates the entry. The eviction answer is the tempting one, because a missing entry is exactly the symptom, but eviction under memory pressure would be continuous and would improve with a larger cache, and this spike is periodic and indifferent to cache size. A stale read would not touch the database at all, and a plan regression would not recover on a 60-second cycle. The usual fixes are a single-flight lock on the rebuild, or jittered expiry so keys do not fall due together.

## Question 5 (hard / evaluate / system-design / scalability-and-performance)

A cache tier places keys on ten nodes using hash(key) modulo the node count. An eleventh node is added during a traffic peak and the database is immediately overwhelmed, though the cache tier itself is healthy. Which change prevents a repeat the next time a node joins?

1. Raise the time to live on cached entries
2. Place keys with consistent hashing on a ring **(correct)**
3. Add nodes only in a low-traffic maintenance window
4. Route requests by least connections, not round robin

**Answer:** 2

**Explanation:** With modulo placement, changing the divisor from 10 to 11 moves roughly ten elevenths of all keys to a different node, so almost the whole cache is cold at once and every request falls through to the database. Consistent hashing moves only the share of keys belonging to the new node, about one eleventh. The maintenance window is the tempting answer, because it does reduce the blast radius, but it treats the symptom and the tier still loses most of its entries whenever it is resized. A longer time to live does not help entries that have moved node, and the balancing policy governs which server answers a request, not which node owns a key.

## Question 6 (hard / apply / system-design / database-design)

A distributed store keeps five replicas of every key, and is configured to acknowledge a write after two replicas confirm it and to answer a read from two replicas. Clients occasionally read a value older than one already acknowledged. Which change guarantees a read observes the latest acknowledged write?

1. Set the write count to one and leave the read count at two
2. Increase the number of replicas kept per key from five to seven
3. Place one replica of each key in every availability zone
4. Set the read count to four and leave the write count at two **(correct)**

**Answer:** 4

**Explanation:** A read is guaranteed to overlap the latest write when the read count plus the write count exceeds the replica count. Here two plus two is four, which is not greater than five, so the two replicas answering a read can both be ones that missed the write. Raising the read count to four makes it six, so at least one replica in every read quorum has the new value. Adding replicas is the tempting answer, because more copies sounds like more safety, but seven replicas with the same counts widens the gap rather than closing it. Lowering the write count makes staleness more likely, and spreading replicas across zones changes where failures land, not which version a quorum sees.

## Question 7 (hard / analyze / system-design / database-design)

An application writes to a primary database and reads from asynchronous replicas. Users report that a profile edit sometimes vanishes the moment they save it and returns a few seconds later. Which fix addresses the cause without giving up the read replicas?

1. Send a user's reads to the primary briefly after they write **(correct)**
2. Add more read replicas to spread the query load further
3. Cache the rendered profile page for a few seconds after a save
4. Enlarge the connection pool the replicas keep for readers

**Answer:** 1

**Explanation:** The write lands on the primary and the read is answered by a replica that has not applied it yet, so the edit is invisible until replication catches up. Pinning that user's reads to the primary for the length of the replication lag gives read-your-writes consistency while everyone else keeps reading replicas. Caching the page after a save is the tempting answer, because it would hide the symptom for that one user on that one page, but the stale value is still what any other read path returns, and a cache pinned to the wrong version is now a second source of staleness. More replicas and bigger pools address load, and lag here is a matter of timing, not capacity.

## Question 8 (hard / apply / system-design / introduction-to-system-design)

A photo service expects 10 million uploads a day. Each photo is stored at an average of 2 MB, and every photo is kept in three replicas. Roughly how much raw storage does one year of uploads consume?

1. About 7 petabytes
2. About 60 terabytes
3. About 22 petabytes **(correct)**
4. About 220 petabytes

**Answer:** 3

**Explanation:** Ten million uploads at 2 MB is 20 TB a day of unique data, three replicas make it 60 TB a day, and 365 days of that is about 21,900 TB, near 22 petabytes. Sixty terabytes is the tempting answer, because it is the correct daily figure and the number the arithmetic lands on first, but the question asks for a year. Seven petabytes omits the replication factor, and 220 petabytes is an order of magnitude out. Estimates like this are the point of a capacity sketch: they decide early whether a design needs object storage and a retention policy or fits on a few disks.

## Question 9 (hard / analyze / system-design / security-and-reliability)

Serving one page requires four independent internal services to answer in sequence, and each of them is available 99.9 per cent of the time. What is the availability of the page itself, and what follows from that?

1. About 99.9 per cent; the weakest service sets the ceiling
2. About 99.6 per cent; a chain is worse than its weakest link **(correct)**
3. About 99.99 per cent; independent failures rarely coincide
4. About 96 per cent; the four failure rates are added together

**Answer:** 2

**Explanation:** Availability multiplies along a serial dependency chain: 0.999 to the fourth power is about 0.996, so the page is down about four times as often as any one service, near 35 hours a year rather than 9. The weakest-link answer is the tempting one, because that is the correct intuition for a chain's strength, but every dependency contributes its own outages and they accumulate. The 99.99 figure has it backwards, and 96 per cent comes from adding the failure rates as whole percentages. This is the standard argument for cutting the number of synchronous dependencies on a request path, or making them optional.

## Question 10 (hard / evaluate / system-design / architectural-styles)

An order flow spans three microservices with separate databases: payment, inventory and shipping. The team needs an order to leave no partial state if the shipping step fails, but refuses to hold locks across service boundaries. Which approach fits both constraints?

1. A two-phase commit coordinated over the three databases
2. One shared database with a transaction spanning all three
3. A retry loop on the shipping call until it finally succeeds
4. A saga of local transactions with compensating actions **(correct)**

**Answer:** 4

**Explanation:** A saga commits each step locally and, when a later step fails, runs a compensating transaction for each completed step: refund the payment, release the reservation. Nothing is locked across services, and the flow ends in a consistent state. Two-phase commit is the tempting answer, because it does deliver atomicity, but it holds prepared locks in every participant until the coordinator decides, which is precisely the coupling the team ruled out. A shared database undoes the service boundaries, and an unbounded retry cannot resolve a shipping failure that will never succeed, such as an undeliverable address.

## Question 11 (hard / analyze / system-design / architectural-styles)

An order service publishes events to a queue that guarantees at-least-once delivery. After a consumer crashes and restarts, some customers are charged twice. Which change fixes the double charge without weakening the delivery guarantee?

1. Acknowledge receipt of each message before processing it at all
2. Switch the queue to at-most-once delivery instead
3. Make the consumer idempotent, keyed on the event identifier **(correct)**
4. Add a second consumer so the backlog drains faster

**Answer:** 3

**Explanation:** At-least-once means a message can be redelivered when a consumer dies between processing and acknowledging, so the consumer must be able to see the same event twice and act once: record the event identifier with the charge and ignore an identifier already recorded. Acknowledging first is the tempting answer, because it does stop the redelivery, but it converts the duplicate charge into a lost charge whenever the crash falls after the acknowledgement. Switching to at-most-once trades one failure for the other and is ruled out by the question, and a second consumer changes throughput, not correctness.

## Question 12 (hard / evaluate / system-design / architectural-styles)

A dashboard page takes 3 seconds to load. A trace shows 40 ms at the content delivery network, 60 ms at the API gateway and 120 ms in the application, with the rest spent on a downstream call that the page issues 30 times in a loop, each taking about 90 ms. Which change should the team make first?

1. Fetch the 30 records in one downstream request **(correct)**
2. Add more application servers behind the balancer
3. Raise the API gateway's timeout for this route
4. Move the application nearer the delivery network

**Answer:** 1

**Explanation:** Thirty sequential calls at 90 ms are 2.7 seconds, which is 90 per cent of the page load; the other three hops together are 220 ms. Replacing the loop with one batched request collapses the dominant term, and no amount of tuning elsewhere can, because the remaining hops cannot fall below zero. Adding servers is the tempting answer, because a slow page reads as an overload, but the trace shows the application itself busy for only 120 ms and otherwise waiting. Raising the timeout only lets the page stay slow without erroring, and moving the application nearer the edge chases the smallest hop on the trace.
