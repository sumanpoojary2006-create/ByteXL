# Operating Systems 8: Synchronization Primitives — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 8 Unit 8 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Only the owner unlocks

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Mutex ownership

A mutex has an owner, which is the thread that locked it. A programmer writes code in which a different thread unlocks the mutex.

What is the usual rule about which thread may unlock a mutex?

A. Any thread may unlock any mutex whenever it likes
B. A mutex can never be unlocked once it is locked
C. The thread that locked it should be the one to unlock it
D. Only the main thread of the program can unlock one

### 2. Lock, update, unlock

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Mutex use

A thread updates a shared balance. The code is: lock the mutex, add to the balance, unlock the mutex. Another thread does the same at the same time.

What does the mutex guarantee?

A. The two updates happen one after the other, never together
B. The balance can never be changed by any thread
C. The balance is saved to the disk after each update
D. The two updates happen at the same moment on two cores

### 3. Trying the lock without waiting

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Try-lock

A thread calls `trylock` on a mutex held by another thread. Unlike `lock`, `trylock` never blocks.

What does `trylock` do when the mutex is held by another thread?

A. It ends the other thread that holds the lock
B. It fails at once, and the thread can do something else
C. It waits quietly until the mutex has become free
D. It takes the lock by force from the other thread

### 4. What wait does to the count

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Semaphore operations

A semaphore holds the value 2. A thread calls `wait`.

What is the semaphore's new value, and what happens to the calling thread?

A. The value becomes 1 and the thread continues
B. The value becomes 3 and the thread continues
C. The value becomes 0 and the thread blocks
D. The value stays 2 and the thread blocks

### 5. A semaphore, step by step

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Semaphore tracing

A semaphore starts at 1. The calls happen in this order: `wait`, `post`, `wait`, `wait`.

What is the state after the fourth call?

A. The value is -1 and nobody is blocked
B. The value is 1 and nobody is blocked
C. The value is 2 and the fourth caller continues
D. The value is 0 and the fourth caller is blocked

### 6. A pool of database connections

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Counting semaphore

A service has 10 database connections. It uses a semaphore starting at 10. Each request does `wait` before taking a connection and `post` when it returns it.

What does the value of the semaphore tell you at any moment?

A. How many connections are free
B. How many requests have ever been made
C. How many requests are waiting
D. How many connections the database has

### 7. Making B wait for A

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Ordering with a semaphore

Task A must finish before task B starts. A semaphore `done` starts at 0. Which pair of calls enforces the order?

A. Both call `post(done)` at the end
B. B calls `post(done)` when it finishes, and A calls `wait(done)` before it starts
C. Both call `wait(done)` at the start
D. A calls `post(done)` when it finishes, and B calls `wait(done)` before it starts

### 8. One or many in the section?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Mutual exclusion

A semaphore protects a critical section, and an engineer must decide its starting value. Only one thread may be inside at a time.

What starting value should the semaphore have so that only one thread is inside at a time?

A. 2
B. 10
C. 1
D. 0

### 9. Why the loop around wait

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Condition variables

A thread uses a condition variable like this: while the queue is empty, call `cond_wait`. A colleague asks why it is a `while` loop and not a single `if`.

Why is the wait written inside a `while` loop and not a single `if`?

A. The compiler needs a loop in order to compile this
B. A loop makes the waiting thread run faster than an if
C. A single `if` would never compile in any language
D. After waking, the condition may be false, so recheck it

### 10. Signal one or wake everyone

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Condition variables

A condition variable has three threads waiting. One item has just been added to a queue, which only one thread can take.

Which call is most suitable?

A. `broadcast`, which wakes all three
B. `signal`, which wakes one waiting thread
C. `exit`, which ends the process
D. Neither, because waiting threads wake by themselves

### 11. Why the mutex goes with the condition

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Condition variables

A condition variable is always used together with a mutex that protects the data being tested.

What does the mutex protect?

A. The shared data that the condition is about
B. The clock speed of the CPU in the computer
C. The name chosen for the condition variable
D. The size of the stack of the waiting thread

### 12. What a monitor is made of

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** monitors
**Is Curriculum Based:** Yes
**Assessment type:** Monitors

A monitor is a programming construct. It contains shared data, the procedures that use it, and the synchronisation needed.

How many threads can execute inside the monitor at the same time?

A. Any number of threads can be inside the monitor at once
B. Only one thread can be executing inside the monitor at any time
C. A monitor has no shared data
D. A monitor runs on a separate computer

### 13. Why programmers prefer monitors

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** monitors
**Is Curriculum Based:** Yes
**Assessment type:** Monitors

A programmer forgets to unlock a mutex after an error and the program hangs. A colleague suggests using a language that offers monitors, such as Java's `synchronized` methods.

Why might using monitors reduce mistakes like forgetting to unlock a mutex?

A. The language no longer needs to support threads
B. The method now runs with no lock of any kind at all
C. The lock is taken and released for the method itself
D. The method is deleted from the code after it runs

### 14. A reader-writer lock in use

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Reader-writer locks

A reader-writer lock is held by three readers. A writer arrives and asks for the lock.

What happens to the writer?

A. It enters at once and works alongside the readers
B. It waits until all three readers have released it
C. It skips the update and carries on elsewhere
D. It ends the three readers that hold the lock

### 15. Too many readers

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Reader-writer locks

A reader-writer lock always lets new readers in while any reader is inside. Readers arrive continuously, and a writer is waiting.

What problem can arise for the waiting writer when new readers keep being admitted?

A. The data may slowly become too large to store
B. The lock may slowly become too small to use
C. The readers may all wait for ever at the lock
D. The writer may wait for ever, which is starvation

### 16. Fine-grained locks

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Lock granularity

A database uses a separate lock for each row instead of one lock for the whole table.

What is the main benefit, and what is the cost?

A. More threads can work at once, but the design is more complex
B. The same number of threads can work, and nothing changes
C. Fewer threads can work at once, and the design is simpler
D. The locks disappear, so there is no cost

### 17. Eight threads, one lock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Contention computation

Eight threads each need the same lock for 10 ms of work. They all arrive at the same moment, and the lock lets one thread in at a time.

How long does it take for all eight to finish the locked work?

A. 18 ms
B. 10 ms
C. 80 ms
D. 8 ms

### 18. The lock that is never released

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Problem solving

A function locks a mutex and then returns early on an error without unlocking it. Later calls to the same function hang.

What is the cause of the hang in later calls to the function?

A. The mutex is too small to protect the function
B. The mutex was never unlocked, so later callers wait
C. The mutex has been deleted by the operating system
D. The function ran so fast that the lock was skipped

### 19. A bug in the order

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Problem solving

A program uses two mutexes. Thread A locks M1 and then M2. Thread B locks M2 and then M1. The program sometimes hangs.

What is the likely cause, and what is a common fix?

A. The program uses too little memory, and adding more fixes it
B. The threads run too fast, and slowing them fixes it
C. A circular wait, which locking in one fixed order fixes
D. The mutexes are too big, and shrinking them fixes it

### 20. Mutex or semaphore?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Synchronization Primitives
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Primitive selection

A developer needs to protect a shared counter from simultaneous updates, and in another place to limit a pool of 4 workers to 4 jobs at a time.

Which primitive should the developer use for the counter, and which for the pool of four workers?

A. A mutex for both
B. A semaphore starting at 0 for both
C. A counting semaphore starting at 4 for the counter, and a mutex for the pool
D. A mutex for the counter, and a counting semaphore starting at 4 for the pool

---

## Instructor Key

### 1. C

A mutex represents ownership of a critical section, so the thread that locked it is the one that unlocks it. Option A would break the idea of ownership. Option B would make it unusable, and Option D is not a rule.

### 2. A

The mutex enforces mutual exclusion on the critical section, so the updates cannot overlap. Option D describes parallel execution, which the lock prevents. Option C describes storage, and Option B is not what a lock does.

### 3. B

`trylock` makes one attempt and returns a result straight away, which lets the caller carry on with other work. Option C describes the normal `lock`. Option D would break mutual exclusion, and Option A is not something locks do.

### 4. A

`wait` subtracts 1 from the value if it is positive, and the thread carries on. It blocks only when the value would go below zero. Option B adds instead of subtracting. Option D blocks needlessly, and Option C subtracts too much.

### 5. D

After the first `wait` the value is 0. `post` makes it 1, the second `wait` makes it 0, and the third `wait` finds 0 and blocks. Option B forgets the last `wait`. Option A lets the value go negative, and Option C counts the `post` twice.

### 6. A

A counting semaphore tracks the number of available resources. The value is the number of free connections. Option B would need a separate counter. Option C is not tracked by the value, and Option D is a fixed setting.

### 7. D

B must block until A signals, so A posts when done and B waits before starting. Option B reverses the roles. Option C would block both for ever, and Option A would not stop B from running early.

### 8. C

A value of 1 allows one thread in, and the next waits. A value of 0 would block every thread. Values of 2 or 10 would let that many threads in together. This is a binary semaphore used as a lock.

### 9. D

A thread can be woken when another thread has already taken the item, or by a spurious wake-up, so it must recheck the condition. Option B is not a reason. Option A and Option C are untrue.

### 10. B

With one item, waking one thread is enough, and waking all three would make two of them go back to sleep. Option A is wasteful here. Option D is untrue, and Option C has nothing to do with it.

### 11. A

The condition depends on shared data, such as a queue's length, so the check and the change must be protected. Option C, Option D and Option B are not what the mutex guards.

### 12. B

A monitor enforces mutual exclusion automatically on its procedures. Option A would defeat that. Option C contradicts the definition, and Option D is untrue.

### 13. C

A monitor-style construct acquires the lock on entry and releases it on exit, even when an error occurs, which removes the chance of forgetting. Option B, Option A and Option D are untrue.

### 14. B

A writer needs exclusive access, so it waits for the readers to finish. Option A would let a writer change data being read. Option D and Option C are not what locks do.

### 15. D

If readers keep coming, there may never be a moment with no readers, so the writer starves. Some locks stop admitting new readers when a writer is waiting. Option C is the opposite case. Option B and Option A are not issues.

### 16. A

Fine-grained locking reduces contention because threads touching different rows do not block each other. It needs more locks to manage and more care to avoid deadlock. Option C reverses the effect. Option B ignores the change, and Option D removes the locks.

### 17. C

The threads take turns, so the total is 8 × 10 = 80 ms. If they had separate locks they could work together and finish in about 10 ms. Option B assumes no waiting. Option D is the number of threads, and Option A adds them.

### 18. B

A locked mutex stays locked until its owner releases it, so the code must unlock on every path, including errors. Option C, Option D and Option A are untrue.

### 19. C

If each thread holds one mutex and waits for the other, neither can proceed, which is a deadlock. Locking in a fixed global order breaks the circle. Option D, Option A and Option B describe things that do not cause this hang.

### 20. D

A mutex gives one-at-a-time access, which suits a counter. A counting semaphore starting at 4 allows four holders, which suits a pool. Option C swaps them. Option A cannot limit the pool to four, and Option B would block everyone.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Mutex ownership | 1 |
| Mutex use | 2 |
| Try-lock | 3 |
| Semaphore operations | 4 |
| Semaphore tracing | 5 |
| Counting semaphore | 6 |
| Ordering with a semaphore | 7 |
| Mutual exclusion | 8 |
| Condition variables | 9, 10, 11 |
| Monitors | 12, 13 |
| Reader-writer locks | 14, 15 |
| Lock granularity | 16 |
| Contention computation | 17 |
| Problem solving | 18, 19 |
| Primitive selection | 20 |

## Unit 8 Topic Coverage

| Unit 8 topic | Questions |
|---|---|
| 1 Mutexes | 1, 2, 3, 20 |
| 2 Semaphores | 4, 5, 6, 20 |
| 3 Mutual Exclusion and Ordering with Semaphores | 7, 8 |
| 4 Condition Variables | 9, 10, 11 |
| 5 Monitors | 12, 13 |
| 6 Reader-Writer Locks | 14, 15 |
| 7 Lock Granularity and Contention | 16, 17 |
| 8 Synchronization Problem Solving | 18, 19 |

## Difficulty and Answer-Key Balance

- Foundational: 8 questions
- Intermediate: 12 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
