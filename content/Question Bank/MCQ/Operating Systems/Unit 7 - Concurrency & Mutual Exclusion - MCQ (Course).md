# Operating Systems 7: Concurrency & Mutual Exclusion — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Concurrency & Mutual Exclusion
- **Chapter:** Unit 7
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 9 Unit 7 topics (Concurrency and Parallelism; Race Conditions; Atomicity and Interleavings; The Critical-Section Problem; Peterson's Solution; Hardware Atomic Operations; Spinlocks; Sleeping Locks; Memory Reordering and Barriers)
- **Taxonomy:** Subject `tactical`, topic `synchronization-and-deadlocks`, subtopics `the-critical-section-problem`, `petersons-solution` and `mutex-locks`, and topic `inter-process-communication`, subtopic `race-conditions`, from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 7 material only. Semaphores, monitors, classical problems and deadlock are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 9 Unit 7 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Two jobs on one core

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A small kiosk has a single-core processor. It switches quickly between a payment task and a receipt-printing task, so both seem to make progress together.

Is the kiosk's behaviour concurrent, parallel or both, and why?

A. Neither, because one core can only run one task ever
B. Parallel, because two tasks run at the exact same instant
C. Concurrent, because the tasks overlap in time, but not parallel
D. Parallel, because the tasks switch quickly between each other

### 2. Two withdrawals at once

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** race-conditions
**Is Curriculum Based:** Yes
**Assessment type:** Race recognition

A bank account holds 100. Two ATMs each check the balance, see 100, and allow a withdrawal of 80 at the same time, with no lock. Each then subtracts 80 from the balance it read.

What is the problem, and what is it called?

A. Both withdrawals pass the check, which is a race condition
B. The ATMs run too slowly, which is called starvation
C. The bank has too little money, which is called deadlock
D. The balance is checked twice, which is called aging

### 3. Why counter++ is not one step

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Interleaving trace

A shared counter holds 5. Two threads each run `counter++`. Each increment is three steps: read the value, add 1, and write it back.

| Step | Thread | Action |
|---:|---|---|
| 1 | T1 | reads 5 |
| 2 | T2 | reads 5 |
| 3 | T1 | writes 6 |
| 4 | T2 | writes 6 |

What is the counter after both increments, and what should it have been?

A. It is 7, and that is correct
B. It is 6, but it should have been 7
C. It is 6, and that is correct
D. It is 5, but it should have been 6

### 4. The three rules of a critical section

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Requirement recognition

A solution to the critical-section problem must satisfy three requirements: mutual exclusion, progress and bounded waiting.

Which requirement says that a process must not be made to wait for ever while others keep entering?

A. Bounded waiting
B. Progress
C. Atomicity
D. Mutual exclusion

### 5. Two flags and a turn

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** petersons-solution
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

Peterson's solution uses a shared array `flag[2]` and a shared variable `turn` so that two processes can take turns in a critical section without special hardware.

How many processes does Peterson's solution handle?

A. Exactly ten processes
B. Two processes
C. Only one process
D. Any number of processes

### 6. An instruction that cannot be split

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Hardware atomic operations

Modern CPUs provide an instruction such as test-and-set, which reads a memory location and sets it to 1 as one indivisible step. No other core can interleave a step in the middle.

Why is an indivisible test-and-set instruction useful for building locks?

A. It removes the need for any memory in the computer
B. It makes every program on the machine run much faster
C. It lets two threads share the same lock at the same time
D. It checks and takes the lock in one step, so just one wins

### 7. Spinning for a quick lock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Spinlock reasoning

A thread uses a spinlock, which repeatedly checks the lock in a loop until it is free. The lock is held for only about 1 µs each time, and the machine has many cores.

Is a spinlock a good choice here?

A. No, because a spinlock cannot work on multi-core machines
B. No, because the lock would be held for ever by its owner
C. Yes, because the wait is very short and no context switch is needed
D. Yes, because spinning uses no CPU time at all while it waits

### 8. Letting the waiter sleep

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Blocking lock

A thread tries to take a mutex that another thread holds for a long time, such as 50 ms. The mutex puts the waiting thread to sleep instead of letting it spin.

What is the advantage of putting the waiting thread to sleep during a 50 ms wait?

A. The waiter finishes sooner than it would otherwise
B. The lock is released earlier by the owner
C. The waiter can enter the critical section at the same time as the owner
D. The CPU can run other threads while the waiter sleeps

### 9. The flag that arrived before the data

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Memory reordering

Thread A writes `data = 42` and then sets `ready = 1`. Thread B waits for `ready` to become 1 and then reads `data`. On some CPUs the writes can become visible to other cores in a different order from the program order, and there is no barrier.

What may thread B read?

A. It reads 42 only if thread A runs first
B. It always reads 0, because the writes are lost
C. It may see `ready` as 1 yet read an old `data`
D. It always reads 42, because the code is in order

### 10. Taking the lock for the whole update

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** race-conditions
**Is Curriculum Based:** Yes
**Assessment type:** Race fix

Two threads add to a shared total. Without protection, the total sometimes comes out wrong. A developer wraps the read-add-write inside a lock, so that only one thread is in that code at a time.

What problem does the lock around the read-add-write fix, and what is the protected code called?

A. It removes the race, and the protected code is the critical section
B. It removes the lock, and the protected code is the stack
C. It makes the code run in parallel, and the protected code is the heap
D. It removes the shared total, and the protected code is the kernel

---

## Instructor Key

### 1. C

Concurrency means several tasks are in progress during the same period, even if one core runs them in turns. Parallelism needs several cores executing at the same instant. Option B needs a second core. Option A ignores time slicing, and Option D confuses switching with simultaneous execution.

### 2. A

A race condition happens when the result depends on the timing of unsynchronised accesses to shared data. Both checks saw 100 before either withdrawal was recorded, so the account can be overdrawn. Option D and Option B name unrelated problems, and Option C describes a different failure.

### 3. B

Both threads read the old value 5, so the second write overwrites the first one. An update is lost, and the counter shows 6 instead of 7. This is why `counter++` is not atomic. Option A assumes no interleaving. Option D ignores the writes, and Option C accepts the wrong total.

### 4. A

Bounded waiting limits how many times others can enter before a waiting process gets its turn, so nobody starves. Mutual exclusion allows only one process inside at a time. Progress says the decision about who enters cannot be postponed for ever, and atomicity is not one of the three.

### 5. B

Peterson's classic algorithm is designed for two processes. Each sets its own flag to show interest and sets `turn` to the other, and the one that must wait spins until it is safe. Option D would need a different algorithm. Option A and Option C do not describe it.

### 6. D

A lock needs 'check that it is free' and 'mark it taken' to happen together. An atomic instruction guarantees that, so only one thread wins. Option B is not its purpose. Option A is untrue, and Option C defeats mutual exclusion.

### 7. C

For very short waits on a multi-core machine, spinning for a moment is cheaper than putting the thread to sleep and waking it up again. Spinning does use CPU time, so it is poor for long waits. Option A is false, since spinlocks are common in kernels. Option D is false, and Option B is not what the figures say.

### 8. D

A sleeping thread uses no CPU, so other work can run. The price is a context switch when it sleeps and another when it wakes. Option A is not guaranteed. Option B is not affected, and Option C would break mutual exclusion.

### 9. C

Compilers and CPUs may reorder memory operations for speed. Without a memory barrier or atomic operation, the flag can become visible before the data. Option D assumes program order is what other cores see. Option B and Option A invent outcomes that the hardware does not guarantee.

### 10. A

A lock around the update gives mutual exclusion, so the interleaving that lost updates cannot happen. The protected code is called the critical section. Option B, Option C and Option D use wrong names for the effect and for the region.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 5 |
| Race recognition | 2 |
| Interleaving trace | 3 |
| Requirement recognition | 4 |
| Hardware atomic operations | 6 |
| Spinlock reasoning | 7 |
| Blocking lock | 8 |
| Memory reordering | 9 |
| Race fix | 10 |

## Unit 7 Topic Coverage

| Unit 7 topic | Questions |
|---|---|
| 1 Concurrency and Parallelism | 1 |
| 2 Race Conditions | 2, 10 |
| 3 Atomicity and Interleavings | 3 |
| 4 The Critical-Section Problem | 4, 10 |
| 5 Peterson's Solution | 5 |
| 6 Hardware Atomic Operations | 6 |
| 7 Spinlocks | 7 |
| 8 Sleeping Locks and Blocking Synchronization | 8 |
| 9 Memory Reordering and Memory Barriers | 9 |

## Difficulty and Answer-Key Balance

- Foundational: 6 questions
- Intermediate: 4 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
