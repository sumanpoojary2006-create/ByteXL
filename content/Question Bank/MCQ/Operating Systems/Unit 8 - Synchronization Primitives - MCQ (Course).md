# Operating Systems 8: Synchronization Primitives — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Synchronization Primitives
- **Chapter:** Unit 8
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 8 Unit 8 topics (Mutexes; Semaphores; Mutual Exclusion and Ordering with Semaphores; Condition Variables; Monitors; Reader-Writer Locks; Lock Granularity and Contention; Synchronization Problem Solving)
- **Taxonomy:** Subject `tactical`, topic `synchronization-and-deadlocks`, subtopics `mutex-locks`, `semaphores` and `monitors` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 8 material only. Classical problems, deadlock handling and memory management are excluded.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 8 Unit 8 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Who may unlock the mutex?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A thread in an inventory service locks a mutex before updating a shared stock count. Another thread tries to lock the same mutex while the first still holds it.

What happens to the second thread?

A. It is ended by the operating system at once
B. It takes the lock too, and both enter together
C. It waits until the first thread unlocks the mutex
D. It skips the update and carries on with its work

### 2. Three printers, a semaphore of three

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Counting semaphore

An office has 3 identical printers. A counting semaphore starts at 3 and each job does `wait` before using a printer and `post` after finishing. Four jobs start at once.

What happens to the fourth job?

A. It blocks until one of the other jobs finishes and posts
B. It prints at the same time on a busy printer
C. It is thrown away without any message
D. It uses a fourth printer that appears automatically

### 3. Wait until the data is ready

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Ordering with a semaphore

A semaphore `ready` starts at 0. Thread B must not read a result until thread A has produced it. Thread A calls `post(ready)` after producing the result. Thread B calls `wait(ready)` before reading.

What does thread B do if it reaches `wait` first?

A. It reads the result at once, because the semaphore is already open
B. It blocks until thread A posts, so B reads after the result exists
C. It ends at once, because the semaphore value is 0
D. It sets the semaphore to 1 itself and carries on regardless

### 4. One at a time with a semaphore

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Mutual exclusion

A binary semaphore starts at 1. Each thread calls `wait` before entering a critical section and `post` after leaving it. Thread A is inside the section.

What happens when thread B calls `wait`?

A. The value is 0, so B blocks until A calls `post`
B. The value stays at 1, so B is let in straight away
C. B is ended by the kernel because the section is busy
D. The value goes up to 2, so B enters the section as well

### 5. Why wait on a condition

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Condition variables

A consumer thread holds a mutex and finds that a queue is empty. It calls `cond_wait`, which atomically releases the mutex and puts the thread to sleep until another thread signals.

Why does `cond_wait` release the mutex?

A. So that the queue itself is deleted by the library
B. So a producer can lock the mutex, add an item and signal
C. So that any later signal from a producer is ignored
D. So that the consumer thread can finish its work faster

### 6. The lock that comes with the data

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** monitors
**Is Curriculum Based:** Yes
**Assessment type:** Monitors

A monitor bundles shared data with the procedures that use it. Only one thread can be active inside the monitor's procedures at any time, and the language enforces this.

What is the main advantage over using a bare mutex?

A. Monitors let many threads change the data at the same time
B. Monitors make the shared data much bigger in memory
C. Monitors remove the need for using threads at all
D. Mutual exclusion is built in, so no one can forget to lock

### 7. Many readers, one writer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Reader-writer locks

A catalogue is read thousands of times for every update. A reader-writer lock allows any number of readers at the same time, but a writer needs the lock to itself.

Which situation is allowed?

A. One thread writing while five read
B. A writer and a reader together
C. Five threads reading together
D. Two threads writing together

### 8. One big lock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Lock granularity

A web cache uses one lock for the whole table. Eight threads each need only their own small part of the table, but they all wait for the same lock.

What is the likely problem, and what could help?

A. The lock is too small, so one bigger lock would be better
B. The table is empty, so adding more items would help
C. There are too few threads, and removing locks would help
D. Heavy contention; smaller locks on parts of the table help

### 9. Slots for the producer

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Producer-consumer

A buffer has 5 slots. A semaphore `empty` starts at 5 and counts free slots. A semaphore `full` starts at 0 and counts filled slots. The producer does `wait(empty)` and `post(full)`. The consumer does `wait(full)` and `post(empty)`.

The producer adds 3 items and the consumer has not yet taken any. What are the values of `empty` and `full`?

A. `empty` is 0 and `full` is 5
B. `empty` is 5 and `full` is 0
C. `empty` is 2 and `full` is 3
D. `empty` is 3 and `full` is 2

### 10. What the semaphore's value tells you

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Semaphore tracing

A semaphore starts at 2. Three threads call `wait` and then one thread calls `post`.

What is the state at the end?

A. The third thread was released, and the value is 0
B. All three threads entered at the same time, and the value is -1
C. The value is 3, and nobody is blocked any longer
D. The first two threads are still blocked at the end

---

## Instructor Key

### 1. C

A mutex allows only one owner at a time, so a second thread that tries to lock it must wait. That is how mutual exclusion is enforced. Option B would break the guarantee. Option A is not what a lock does, and Option D would lose the update.

### 2. A

`wait` decrements the count and blocks when it would go below zero. After three jobs the count is 0, so the fourth waits for a `post`. Option D invents extra hardware. Option B overlaps jobs on one printer, and Option C is not what a semaphore does.

### 3. B

A semaphore starting at 0 acts like a gate that is closed. `wait` blocks until `post` raises it, which forces the order A then B. Option A would defeat the ordering. Option D is not what `wait` does, and Option C is not what happens at zero.

### 4. A

When A entered, `wait` brought the value from 1 to 0. B's `wait` finds 0 and blocks until A's `post` makes it 1 again. Option D would let two threads in. Option B ignores A's `wait`, and Option C is not what a semaphore does.

### 5. B

If the consumer kept the mutex while sleeping, a producer could never get in to add an item, and the consumer would wait for ever. Releasing it lets the producer work. Option D is not the purpose. Option A would destroy the data, and Option C defeats the point.

### 6. D

A monitor hides the locking inside the structure, which reduces mistakes such as a missing unlock. Option B is not a benefit. Option A would break mutual exclusion, and Option C is untrue.

### 7. C

Readers do not change the data, so they can share the lock. A writer must be alone. Option A, Option D and Option B each put a writer with someone else.

### 8. D

A single coarse lock makes all threads take turns even when they use different data. Finer-grained locks let them proceed independently, at the cost of more complexity. Option A reverses the remedy. Option B is unrelated, and Option C would introduce races.

### 9. C

Each added item uses one free slot and adds one filled slot, so `empty` falls from 5 to 2 and `full` rises from 0 to 3. Option D swaps them. Option B is the start, and Option A is a full buffer.

### 10. A

The first two `wait` calls take the value to 0. The third blocks, and the `post` hands its permit to the third thread, so the value stays at 0 and nobody is left waiting. Option B lets a third thread in without a permit. Option C counts the post as an extra value, and Option D blocks the wrong threads.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Counting semaphore | 2 |
| Ordering with a semaphore | 3 |
| Mutual exclusion | 4 |
| Condition variables | 5 |
| Monitors | 6 |
| Reader-writer locks | 7 |
| Lock granularity | 8 |
| Producer-consumer | 9 |
| Semaphore tracing | 10 |

## Unit 8 Topic Coverage

| Unit 8 topic | Questions |
|---|---|
| 1 Mutexes | 1 |
| 2 Semaphores | 2, 10 |
| 3 Mutual Exclusion and Ordering with Semaphores | 3, 4 |
| 4 Condition Variables | 5 |
| 5 Monitors | 6 |
| 6 Reader-Writer Locks | 7 |
| 7 Lock Granularity and Contention | 8 |
| 8 Synchronization Problem Solving | 9 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
