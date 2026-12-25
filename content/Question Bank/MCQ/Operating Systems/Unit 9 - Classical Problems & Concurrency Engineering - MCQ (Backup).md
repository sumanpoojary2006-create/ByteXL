# Operating Systems 9: Classical Problems & Concurrency Engineering — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Classical Problems & Concurrency Engineering
- **Chapter:** Unit 9
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 7 Unit 9 topics (The Producer-Consumer Problem; The Readers-Writers Problem; The Dining Philosophers Problem; Thread-Safe Data Structures; Priority Inversion and Priority Inheritance; Lock Contention, Convoys and Starvation; Debugging Concurrent Programs)
- **Taxonomy:** Subject `tactical`, topic `synchronization-and-deadlocks`, subtopic `classic-problems-of-synchronization` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 9 material only. Deadlock handling algorithms and memory management are excluded.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 7 Unit 9 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The empty buffer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Producer-consumer

An order-processing consumer thread takes orders from a shared buffer that a producer thread fills. The buffer is currently empty.

What should the consumer do?

A. Take the last order again and process it twice
B. Create a fake order so that the work can go on
C. Wait until the producer adds an order to the buffer
D. End the producer so that it stops adding orders

### 2. The semaphore that guards the indexes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Producer-consumer

A bounded buffer uses two counting semaphores, `empty` and `full`. A programmer notices that two producers could still update the buffer's `in` index at the same time.

What else is needed to stop two producers updating the `in` index at the same time?

A. A mutex or binary semaphore around the buffer update itself
B. Nothing, since `empty` and `full` already protect the index
C. A third counting semaphore that starts at zero
D. A larger buffer so that the producers never meet

### 3. No check for a full buffer

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Producer-consumer

A producer writes into a 4-slot buffer without checking whether it is full. It writes 6 items before the consumer reads any.

What is the consequence of writing six items into the 4-slot buffer without checking?

A. The consumer reads all six items in the right order
B. The last two items overwrite the first two, so they are lost
C. The buffer grows by itself so that all six items are kept
D. The producer is stopped by the CPU after four items

### 4. Why readers can share

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Readers-writers

Ten threads only read a configuration table, and one thread occasionally updates it.

Why can the ten readers be allowed in at the same time?

A. Reads do not change the data, so readers cannot interfere
B. Readers are always faster than writers, so they go first
C. Each reader gets a secret private copy of the table
D. The CPU blocks all but one reader so that they take turns

### 5. Giving writers a chance

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Readers-writers

A lock is changed so that a waiting writer stops new readers from entering. The readers already inside finish, and then the writer enters.

What is the benefit, and what is the possible cost?

A. Both sides benefit, and there is no cost to anyone
B. Readers no longer wait, but writers may starve instead
C. Nobody can enter the lock at all while it is in use
D. Writers no longer starve, but readers may wait longer

### 6. Mutex or reader-writer lock?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Readers-writers

A shared cache is read about 99 times for every 1 update. A developer wonders whether a simple mutex or a reader-writer lock is better.

Which lock suits this cache better, and why?

A. A reader-writer lock, because the readers can proceed together
B. A mutex, because it lets the readers work together freely
C. They are identical in speed for this kind of workload
D. Neither can be used with a cache that is shared

### 7. The circle at the table

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Dining philosophers

In the dining philosophers problem, each of five philosophers holds one fork and waits for the neighbour's fork.

Which of the four deadlock conditions do the five philosophers, each holding one fork and waiting for the next, show?

A. None, since nobody is waiting
B. No preemption only, because forks are taken by force
C. Mutual exclusion only, because forks are shared by everyone
D. Circular wait, because each waits for the next in a ring

### 8. Numbering the forks

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Dining philosophers

The forks are numbered 1 to 5. Each philosopher must pick up the lower-numbered of their two forks first.

Why does picking up the lower-numbered fork first stop deadlock at the table?

A. It makes all of the forks heavier to pick up
B. It makes the philosophers eat in complete silence
C. It breaks the circle, so the waits cannot form a ring
D. It gives each philosopher two forks from the start

### 9. Deadlock or starvation?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Dining philosophers

At the table, philosopher 1 is never able to eat because the two neighbours always grab the forks first, but the others keep eating happily.

What is the situation called in which philosopher 1 never eats while the others do, and why?

A. A race condition on the forks that they all share
B. Deadlock, since nobody can ever make any progress at all
C. A memory leak in the program that serves the table
D. Starvation, since the others progress but one never does

### 10. A shared stack

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Thread-safe data structures

Two threads push items onto a shared stack, and one thread pops items. The stack's top index is updated with plain code.

What protection does the stack need?

A. A faster processor so that the threads finish sooner
B. A lock around push and pop, or atomic updates of the top
C. A bigger array to hold the items of the stack
D. More threads that pop items off the shared stack

### 11. One big lock around a structure

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Thread-safe data structures

A hash table uses one lock for all operations. It is correct, but with many threads it becomes slow.

What is the cause, and what is a possible improvement?

A. Contention on one lock; a lock per bucket may help
B. The lock is too fast; slowing the lock down helps
C. The hash function is too long; a shorter key helps
D. The table is too empty; adding more items helps

### 12. Compare-and-swap in a counter

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Thread-safe data structures

A lock-free counter is updated with compare-and-swap. A thread reads 10, calculates 11, and tries CAS(10, 11), but another thread has already changed the value to 11.

What should the first thread do?

A. Write 11 anyway, since it is the value it computed
B. Re-read the value, recompute, and try again
C. Give up and simply lose its own update for good
D. End the whole program because the CAS failed

### 13. Which three tasks?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Priority inversion

Priority inversion needs a shared lock and tasks of different priorities.

Which scenario shows priority inversion at work?

A. Three equal tasks share a lock fairly
B. A high task and a medium task share the lock while the low task sleeps
C. A high task waits for a lock held by a low task, while a medium task runs
D. A single task holds a lock for ever

### 14. Back to normal afterwards

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Priority inheritance

Under priority inheritance a low-priority task is temporarily raised to the high task's priority while it holds a lock.

What happens to the low-priority task's priority when it releases the lock?

A. It keeps the high priority for ever
B. It returns to its original low priority
C. It is moved to another lock
D. It is ended

### 15. The spacecraft that kept resetting

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Priority inversion

A spacecraft's computer kept resetting. Engineers found that a low-priority task held a lock, a high-priority task waited for it, and a medium-priority task kept running. A watchdog saw the high task miss its deadline and reset the system.

What was the underlying problem?

A. A virus, which was fixed by an antivirus program
B. A full disk, which was fixed by deleting old files
C. A broken antenna, which was fixed by replacing it
D. Priority inversion, fixed with priority inheritance

### 16. Queueing up behind a lock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Lock convoy

A busy lock is held briefly by each thread, but whenever a thread releases it, the next thread must be woken and scheduled. Many threads spend most of their time queued behind the lock and doing context switches.

What is the problem called in which threads line up behind a busy lock?

A. A lock convoy, where threads line up behind a busy lock
B. Demand paging, where pages load on use
C. Priority aging, where tasks climb priority levels
D. Thrashing, where memory is exhausted

### 17. Deadlock or starvation again

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Starvation

One low-priority thread never gets the lock because other threads keep getting it first, though the lock is released regularly.

Is this a deadlock, and why or why not?

A. No, it is a memory leak in the lock's code
B. Yes, it is deadlock, because the thread is waiting
C. No, it is starvation, since others still use the lock
D. Yes, because every waiting thread is deadlocked

### 18. The highest rate the lock allows

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Contention computation

A service takes a global lock for 2 ms on every request. Many threads handle requests, but only one can hold the lock at a time.

What is the highest number of requests per second the service can handle?

A. 50 requests per second
B. 500 requests per second
C. 2,000 requests per second
D. 2 requests per second

### 19. A race checker

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Debugging

A team runs its program under a thread sanitizer, a tool that watches memory accesses while the program runs. It reports that two threads wrote to the same variable without any lock.

What has the thread sanitizer found, and why is it a likely cause of the bug?

A. A broken disk that is slowing down all the reads
B. A missing network cable between the two machines
C. A data race, a likely cause of the intermittent bug
D. A syntax error in the source code of the program

### 20. Making a rare bug happen more often

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Debugging

A concurrency bug appears once in a thousand runs. The team wants to reproduce it reliably before fixing it.

Which approach helps most to reproduce the one-in-a-thousand bug?

A. Remove all of the threads from the test program
B. Print every step to the screen while it runs
C. Run it just once and hope that it happens to fail
D. Run it often with more threads to widen the timing

---

## Instructor Key

### 1. C

A consumer must block when the buffer is empty and resume when the producer adds an item. Processing old or invented data is wrong. Option A repeats data, Option B fabricates data, and Option D removes the source of work.

### 2. A

The counting semaphores track slots, but they do not stop two producers from changing the same index together. A lock around the insertion provides mutual exclusion. Option D does not remove the overlap. Option C would not help, and Option B wrongly assumes the semaphores guard the index.

### 3. B

A fixed buffer has no room for extra items. Without a check, the producer wraps around and overwrites items that were not yet consumed. Option C assumes a buffer that grows. Option D assumes hardware help that does not exist, and Option A is not possible.

### 4. A

Concurrent reads of unchanged data are safe. Only a writer, who changes the data, needs exclusive access. Option B is not the reason. Option D would defeat sharing, and Option C is not how it works.

### 5. D

Blocking new readers lets the writer in, which prevents writer starvation, but readers wait while a writer is pending. Option B describes reader preference. Option A ignores the trade-off, and Option C is untrue.

### 6. A

A mutex makes readers take turns even though reads are harmless. A reader-writer lock lets them overlap, which helps when reads dominate. Option B reverses the effect of a mutex. Option C ignores the difference, and Option D is untrue.

### 7. D

Each philosopher waits for a fork held by the next, forming a cycle, which is circular wait. Option B is part of the story but not the shown condition. Option C says the forks are shared, which is false, and Option A contradicts the situation.

### 8. C

Taking resources in a fixed global order prevents a circular wait. Option D, Option A and Option B are not effects of the rule.

### 9. D

In a deadlock nobody progresses. Here the system as a whole keeps working while one participant is passed over, which is starvation. Option B would stop everyone. Option A and Option C are different problems.

### 10. B

Concurrent updates of the top index can lose items. Mutual exclusion or atomic updates make each operation indivisible. The other options do not remove the race.

### 11. A

A single lock serialises all operations. Per-bucket locks let threads working on different buckets proceed together. Option C, Option D and Option B do not address contention.

### 12. B

A failed CAS shows that the value changed, so the thread should retry with the new value. Writing blindly can lose the other update. Option A, Option C and Option D do not give a correct result.

### 13. C

The classic case is a high-priority task blocked on a lock owned by a low-priority task that cannot run because a medium task keeps the CPU. Option B does not make the high task wait behind a lower one. Option A has no priority difference, and Option D has no waiting.

### 14. B

The boost lasts only while the task holds the lock the high task needs. Afterwards the priority returns to normal. Option A would distort scheduling, and Option D and Option C are untrue.

### 15. D

This is the Mars Pathfinder case. Enabling priority inheritance on the lock stopped the medium task from starving the lock holder. Option C, Option B and Option A do not match the facts.

### 16. A

A lock convoy happens when a heavily used lock causes threads to queue and switch repeatedly, even if each hold is short. The other terms refer to scheduling and memory concepts.

### 17. C

In a deadlock nobody can proceed. Here other threads progress and only one is passed over, which is starvation. Option B confuses waiting with deadlock. Option D makes the same mistake, and Option A is unrelated.

### 18. B

One request needs the lock for 2 ms, so one second allows 1,000 / 2 = 500. More threads cannot beat this limit. Option C divides the wrong way, Option D treats 2 ms as 2 s, and Option A is far too low.

### 19. C

Thread sanitizers detect unsynchronised accesses to shared data, which are data races. Option D, Option A and Option B are not what the tool reports.

### 20. D

Stress testing and more threads increase the number of different interleavings tried, which makes rare races more likely to appear. Removing threads removes the bug. Option C relies on luck, Option A hides the problem, and Option B changes timing and may hide it.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Producer-consumer | 1, 2, 3 |
| Readers-writers | 4, 5, 6 |
| Dining philosophers | 7, 8, 9 |
| Thread-safe data structures | 10, 11, 12 |
| Priority inversion | 13, 15 |
| Priority inheritance | 14 |
| Lock convoy | 16 |
| Starvation | 17 |
| Contention computation | 18 |
| Debugging | 19, 20 |

## Unit 9 Topic Coverage

| Unit 9 topic | Questions |
|---|---|
| 1 The Producer-Consumer Problem | 1, 2, 3 |
| 2 The Readers-Writers Problem | 4, 5, 6 |
| 3 The Dining Philosophers Problem | 7, 8, 9 |
| 4 Thread-Safe Data Structures | 10, 11, 12 |
| 5 Priority Inversion and Priority Inheritance | 13, 14, 15 |
| 6 Lock Contention, Convoys and Starvation | 16, 17, 18 |
| 7 Debugging Concurrent Programs | 15, 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 7 questions
- Intermediate: 13 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
