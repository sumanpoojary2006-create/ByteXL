# Operating Systems 7: Concurrency & Mutual Exclusion — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 9 Unit 7 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Four cores, four tasks

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A video-encoding app splits a job into four independent tasks and runs them on a four-core machine, one task per core, all at the same instant.

What is it called when four independent tasks run on four cores at the same instant?

A. Time slicing, because one core switches between tasks
B. Serial execution, because the tasks run one after another
C. Parallel execution, because tasks run on several cores at once
D. Blocking, because the tasks wait for each other

### 2. Why overlap even on one core

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Concurrency benefit

A single-core server handles requests that spend most of their time waiting for a database. The server handles many requests concurrently.

What is the main benefit of handling many mostly-waiting requests concurrently on one core?

A. The CPU runs other requests while one waits
B. The database itself becomes much faster to answer
C. The server needs to handle fewer requests overall
D. Each single request finishes much faster on its own

### 3. What is a race condition?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** race-conditions
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A programmer sees that a program sometimes prints different results on different runs, although the input is always the same. Two threads update a shared variable without any lock.

What causes the results to differ from run to run?

A. The compiler has silently removed the shared variable
B. The result depends on thread timing, a race condition
C. The computer's memory is broken and gives wrong data
D. The input file is being read incorrectly each time

### 4. Check, then act

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** race-conditions
**Is Curriculum Based:** Yes
**Assessment type:** Check-then-act

A ticket system checks whether seat 12 is free and, if so, books it. Two customers both check at the same moment, both see the seat free, and both book it.

Why did both bookings succeed?

A. Check and booking were not one protected step
B. The seat had been free for a very long time
C. The customers used two different web browsers
D. The system has far too many seats available

### 5. What atomic means

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A library says that its `increment` function is atomic.

What does it mean for the `increment` function to be atomic?

A. It is allowed to run only once in the program
B. It always runs on a separate core of its own
C. It can never be used together with any locks
D. It is one step no other thread can interrupt

### 6. How wrong can the total be?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Interleaving reasoning

Two threads each add 1 to a shared counter 1,000 times, without a lock. The counter starts at 0.

Which final value is impossible?

A. 2,500
B. 2,000
C. 1,500
D. 1,000

### 7. Mutual exclusion, progress, bounded waiting

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Requirement recognition

A designer tests a lock algorithm and finds that two threads were inside the critical section at the same time.

Which requirement has been broken?

A. Fairness of the CPU
B. Progress
C. Bounded waiting
D. Mutual exclusion

### 8. The four parts of a process

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** the-critical-section-problem
**Is Curriculum Based:** Yes
**Assessment type:** Structure recognition

A process that uses a critical section is usually written as: an entry section, the critical section, an exit section, and the remainder section.

What does the entry section do?

A. It performs the actual work on the shared data
B. It runs only after the process has finished
C. It asks permission to enter, such as taking a lock
D. It releases the lock after the work is done

### 9. What Peterson's variables mean

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** petersons-solution
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

In Peterson's solution, a process sets `flag[i] = true` and sets `turn` to the other process before it waits.

What does `flag[i]` tell the other process?

A. Process i has crashed with a fatal error
B. Process i has finished running its program
C. Process i is currently inside the kernel
D. Process i wants to enter the critical section

### 10. Is Peterson's solution enough today?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** petersons-solution
**Is Curriculum Based:** Yes
**Assessment type:** Limitations

Peterson's solution is correct on paper. On modern processors that reorder memory operations, an implementation without barriers can fail.

Why can Peterson's solution fail on modern processors without barriers?

A. The algorithm uses far too many processes to work
B. The CPU or compiler may reorder the flag and turn writes
C. Peterson's solution needs a network connection to work
D. The flag variables are too large for the cache

### 11. Test-and-set in plain words

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Hardware atomic operations

A lock uses test-and-set. The instruction returns the old value of the lock variable and sets it to 1 in one atomic step. A thread that gets back 0 knows it took the lock.

What does it mean for the thread if test-and-set returns 1?

A. The lock was already taken, so the thread must retry
B. The thread may skip the critical section for ever
C. The thread now owns the lock and can enter
D. The lock no longer exists, so it was deleted

### 12. Compare and swap

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Hardware atomic operations

Compare-and-swap (CAS) changes a memory location to a new value only if it still holds the expected old value, and does this as one atomic step. A counter holds 7. Two threads both try CAS(7, 8).

What is the outcome for each of the two threads?

A. Both succeed, and the counter becomes 9 in the end
B. One succeeds and the counter becomes 8; the other fails
C. Both fail, and the counter simply stays at 7 for now
D. Both succeed, and the counter becomes 8 twice over

### 13. How much CPU does a spin waste?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Spinlock cost

A thread spins on a lock for 50 µs while another thread holds it. A context-switch pair, sleeping and then waking, would cost 10 µs.

Which is cheaper for a 50 µs wait, spinning or sleeping and waking, and why?

A. They both cost the same for a wait like this
B. Spinning, because it avoids the cost of sleeping
C. Sleeping, since the switches cost 10 µs against 50 µs
D. Neither of them costs any CPU time at all

### 14. A spinlock on one core

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Spinlock limits

A program uses a spinlock on a machine with a single core. Thread A holds the lock and is preempted. Thread B starts and spins, waiting for the lock.

What is the problem when thread B spins on a single-core machine while thread A holds the lock?

A. B takes the lock at once, because A has been preempted
B. B wastes its time slice, since A cannot run to release the lock
C. Nothing is wrong, because spinning is free on a single core
D. A releases the lock by itself while it is preempted

### 15. Which lock for which wait?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Lock selection

A developer must choose between a spinlock and a sleeping mutex for two cases. Case 1: the lock is held for a few nanoseconds. Case 2: the lock is held while reading a file from disk.

Which lock should be used for case 1 and which for case 2?

A. Both cases: sleeping mutex
B. Both cases: spinlock
C. Case 1: sleeping mutex. Case 2: spinlock
D. Case 1: spinlock. Case 2: sleeping mutex

### 16. Where does a blocked waiter wait?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Blocking lock

A thread calls `pthread_mutex_lock` on a mutex that is already held. The thread does not spin. It is moved to a wait queue and is woken when the lock is released.

What state is the waiting thread in?

A. Blocked, waiting on the mutex's queue
B. Terminated, since the call has returned
C. Running on one of the cores right now
D. Ready, using up CPU time to spin on the lock

### 17. Why compilers reorder

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Memory reordering

A compiler may change the order of two independent writes to make a program faster, because it assumes a single thread observes them. Another thread may depend on that order.

What can a programmer use to prevent such reordering?

A. A faster network connection to the machine
B. A bigger monitor for the programmer's desk
C. A memory barrier or a suitable atomic operation
D. A much longer name for the shared variable

### 18. What a memory barrier does

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Memory reordering

A memory barrier is inserted between the write to `data` and the write to `ready` in thread A.

What does the barrier guarantee?

A. Both of the writes are removed from the code
B. `data` becomes visible before `ready` does
C. The whole program now runs twice as fast
D. Thread B is always started before thread A

### 19. Flag first, data later

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Memory reordering

Thread A writes `data = 42` and then `ready = 1`. A barrier is placed between the two writes. Thread B waits for `ready` to become 1, then reads `data`.

What does thread B read?

A. Always 0, because the barrier clears the data
B. It depends entirely on the speed of the network
C. 42, since the barrier orders the data before the flag
D. An old value, because thread B started first

### 20. The lock that was never released

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Concurrency & Mutual Exclusion
**Subtopic:** mutex-locks
**Is Curriculum Based:** Yes
**Assessment type:** Blocking lock

A thread locks a mutex, does its work, and then forgets to unlock the mutex before returning. Other threads later try to lock the same mutex.

What happens to the other threads?

A. The mutex is released automatically when the thread returns
B. They run the critical section at the same time
C. They take the lock at once, since the owner has finished
D. They block for ever, waiting for a lock that nobody will release

---

## Instructor Key

### 1. C

Running tasks at the same instant on different cores is parallelism. Time slicing is concurrency on a single core. Option A describes one core switching, and Option B runs tasks one by one. Option D describes waiting.

### 2. A

While one request waits for I/O, the CPU can run another, which raises throughput even without extra cores. A single request is not made quicker. Option D is not guaranteed. Option C and Option B have no basis.

### 3. B

A race condition is a bug where the outcome depends on how the threads happen to interleave. It appears and disappears with timing, which is what makes it hard to find. Option C, Option D and Option A have no support in the description.

### 4. A

The gap between checking and booking allowed another thread to slip in. The fix is to make the two steps one critical section, for example with a lock. Option B is not the cause. Option D and Option C are unrelated.

### 5. D

An atomic operation appears to happen all at once. Other threads see either the state before it or the state after it, and never the middle. Option B is about cores. Option A limits calls, and Option C is untrue.

### 6. A

There are 2,000 increments in all, so the counter cannot be higher than 2,000. Lost updates can make it lower, perhaps 1,500 or even about 1,000. Option B is the expected value with no losses. Options C and D are both possible with lost updates.

### 7. D

Mutual exclusion means that at most one process is inside the critical section. Two inside at once breaks it. Progress and bounded waiting concern who enters next and how long a process waits.

### 8. C

The entry section is where the process asks to enter. The exit section releases, and the critical section does the shared work. Option D describes the exit section. Option A describes the critical section, and Option B has no such section.

### 9. D

The flag array shows who is interested, and `turn` decides who must wait when both want to enter. Option B, Option A and Option C are not what the flag records.

### 10. B

The algorithm assumes memory operations become visible in program order. Reordering can break that, so real code needs barriers or atomic operations. Option A, Option D and Option C are untrue.

### 11. A

A returned 1 means someone else had already set the lock, so this thread did not get it. Option C would be the result of getting 0. Option D and Option B are not what the value means.

### 12. B

CAS is atomic, so only the first thread finds 7 and swaps it for 8. The second sees 8 and its comparison fails, so it can try again. Option A would lose the safety of CAS. Option C and Option D are not possible with an atomic step.

### 13. C

Spinning burns 50 µs of CPU time, whereas sleeping costs about 10 µs of switching. Spinlocks pay off only when the wait is shorter than the switch cost. Option B reverses the comparison. Option A and Option D are not true.

### 14. B

With one core, only one thread runs at a time. While B spins, A cannot run to release the lock, so B only burns its time slice. Option A is not possible. Option D cannot happen while A is not running, and Option C is untrue.

### 15. D

For a few nanoseconds, spinning is cheaper than switching. For a disk read, spinning would waste a core for milliseconds, so the waiter should sleep. Option C swaps the choices. Option B and Option A apply one choice to both.

### 16. A

A thread waiting on a sleeping lock is blocked, and it becomes ready when the owner releases the lock. Option C would mean it is spinning. Option B would mean it has finished, and Option D would mean it has a core.

### 17. C

Barriers and atomic operations tell the compiler and CPU not to move memory accesses across a point. The other options have no effect on ordering.

### 18. B

A barrier orders memory operations so other cores see them in the intended sequence. It does not speed up the program or remove writes. Option C, Option D and Option A are not its effects.

### 19. C

With the barrier the data write is visible before the flag write, so once B sees `ready` equal to 1 it will read 42. Option D has no support. Option A misreads the barrier, and Option B is unrelated.

### 20. D

A mutex stays locked until its owner unlocks it, so forgetting to unlock leaves every waiter blocked. Option C assumes the lock is released for free. Option A would be a feature of some languages but not of plain mutexes, and Option B breaks mutual exclusion.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 3, 5, 9 |
| Concurrency benefit | 2 |
| Check-then-act | 4 |
| Interleaving reasoning | 6 |
| Requirement recognition | 7 |
| Structure recognition | 8 |
| Limitations | 10 |
| Hardware atomic operations | 11, 12 |
| Spinlock cost | 13 |
| Spinlock limits | 14 |
| Lock selection | 15 |
| Blocking lock | 16, 20 |
| Memory reordering | 17, 18, 19 |

## Unit 7 Topic Coverage

| Unit 7 topic | Questions |
|---|---|
| 1 Concurrency and Parallelism | 1, 2 |
| 2 Race Conditions | 3, 4, 19 |
| 3 Atomicity and Interleavings | 5, 6 |
| 4 The Critical-Section Problem | 7, 8, 20 |
| 5 Peterson's Solution | 9, 10 |
| 6 Hardware Atomic Operations | 11, 12 |
| 7 Spinlocks | 13, 14, 15 |
| 8 Sleeping Locks and Blocking Synchronization | 15, 16, 20 |
| 9 Memory Reordering and Memory Barriers | 10, 17, 18, 19 |

## Difficulty and Answer-Key Balance

- Foundational: 12 questions
- Intermediate: 8 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
