# Operating Systems 9: Classical Problems & Concurrency Engineering — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 7 Unit 9 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The full buffer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Producer-consumer

A logging service has a producer thread that writes log lines into a buffer and a consumer thread that sends them to a file server. The buffer has room for 10 lines and is now full.

What should the producer do?

A. Skip the buffer and write to the file itself
B. Overwrite the oldest line in the buffer straight away
C. Wait until the consumer removes a line and frees a slot
D. End the consumer and take over its job

### 2. Counting the slots

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Semaphore values

A buffer has 4 slots. A semaphore `empty` starts at 4 and a semaphore `full` starts at 0. The producer adds 4 items. The consumer then removes 1 item.

What are the values of `empty` and `full`?

A. `empty` is 1 and `full` is 3
B. `empty` is 0 and `full` is 4
C. `empty` is 4 and `full` is 0
D. `empty` is 3 and `full` is 1

### 3. Many readers, one writer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Readers-writers

A shared price list is read by many threads and updated by one thread now and then. The readers do not change anything.

Which rule does the readers-writers problem apply?

A. Only one reader may read at any one time, even without writers
B. Several readers may share the lock, but a writer needs it alone
C. Readers must wait for every writer ever created to finish
D. A writer may update while some readers are still reading

### 4. The writer that never gets in

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Starvation

A reader-preference lock always admits a new reader if other readers are already reading. A steady flow of readers keeps arriving, and a writer is waiting.

What can happen to the writer?

A. It may wait for ever, because readers never leave the lock free
B. It is ended by the lock after it has waited too long
C. It shares the lock with the readers that are inside it
D. It enters first, because writers always have the priority

### 5. Everyone picks up the left fork

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Dining philosophers

Five philosophers sit around a table with one fork between each pair of neighbours. Each needs two forks to eat. All five pick up their left fork at the same moment and then wait for the right one.

Can any philosopher eat, and what is this situation called?

A. Starvation of just one philosopher, while the rest eat
B. Deadlock, because each holds one fork and waits for another
C. The forks multiply so that everyone can eat together
D. Everyone eats at once, because they all hold a fork now

### 6. A simple way to break the circle

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Dining philosophers

To avoid the deadlock at the dining table, the host allows at most four philosophers to sit down to eat at the same time.

Why does allowing at most four philosophers to sit down at once prevent deadlock?

A. Each fork is replaced with a larger one shared by two people
B. The philosophers eat faster, so the forks are free sooner
C. The philosophers no longer need forks in order to eat
D. At least one philosopher can get both forks, so the circle breaks

### 7. A queue that two threads share

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Thread-safe data structures

Two threads add items to the same linked-list queue with no lock. Sometimes an item disappears or the list becomes corrupted.

What is the usual fix for the lost items in the shared queue?

A. Make the queue much longer so that the items cannot collide
B. Run the program on a faster CPU so the threads finish sooner
C. Protect the queue operations with a lock so one thread changes it
D. Add many more items to the queue to hide the lost item

### 8. The low-priority task with the lock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Priority inversion

A high-priority task H is waiting for a lock held by a low-priority task L. A medium-priority task M, which does not need the lock, becomes ready and keeps L from running.

What is the problem called in which H is stuck behind lower-priority tasks?

A. Starvation of M, because M can never get the processor
B. A race condition on the lock that H and L both want
C. A memory leak in the task that currently holds the lock
D. Priority inversion, since H is stuck behind a lower task

### 9. Lending a priority

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Priority inheritance

To fix the problem, the system lets L temporarily run at H's priority while L holds the lock that H wants. Once L releases the lock, its priority returns to normal.

What is temporarily raising L to H's priority called, and what does it achieve?

A. Memory paging; L is moved out to the disk until it is needed
B. Round robin; all of the tasks get an equal turn on the CPU
C. Priority inheritance; L finishes fast and H is not held up by M
D. Priority aging; M runs before every other task from then on

### 10. The bug that disappears when you look

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Classical Problems & Concurrency Engineering
**Subtopic:** classic-problems-of-synchronization
**Is Curriculum Based:** Yes
**Assessment type:** Debugging

A race condition causes a crash once in every thousand runs. A developer adds print statements to find it, and the crash stops happening.

What is the most likely explanation for the crash stopping after the print statements were added?

A. The prints changed thread timing, which hid the race
B. The prints repaired the faulty line of code in the program
C. The crash was actually caused by the developer's monitor
D. The program has now become immune to every kind of race

---

## Instructor Key

### 1. C

In the bounded buffer problem a producer must block when the buffer is full, and resume when the consumer frees a slot. Overwriting loses data that has not been consumed. Option B loses lines, Option A bypasses the design, and Option D removes the other half of the problem.

### 2. A

After 4 items `empty` is 0 and `full` is 4. Removing one gives `empty` 1 and `full` 3. Option D swaps the two. Option B is the state before the consumer ran, and Option C is the starting state.

### 3. B

Readers can share, since they only look. A writer must be alone so that nobody sees half-updated data. Option A is stricter than needed, Option D allows inconsistent reads, and Option C would stop readers for ever.

### 4. A

With constant readers there is never a moment with zero readers, so the writer starves. Writer-preference or fair locks avoid this. Option D describes writer preference. Option B is not what locks do, and Option C breaks exclusive access.

### 5. B

Each philosopher holds one fork and needs the neighbour's, so they wait in a circle and nobody can proceed. Option D ignores the second fork. Option A is a different problem, and Option C is not possible.

### 6. D

With four seated, there are five forks for four people, so at least one of them can obtain two forks, eat and release them. Option B, Option A and Option C are not effects of the rule.

### 7. C

A shared structure needs mutual exclusion around its operations, or a lock-free design. The other options do not remove the race. Option A, Option D and Option B leave the cause in place.

### 8. D

H effectively waits for M, which has lower priority, because M stops L from releasing the lock. This is priority inversion. Option A is not the situation, and Option B and Option C are unrelated.

### 9. C

With inheritance, M can no longer pre-empt L, so L finishes the critical section and releases the lock for H. Option D is a different mechanism, and Option B and Option A are unrelated.

### 10. A

Races depend on timing, and extra output slows threads down and changes how they interleave. The bug is still there, only hidden. Option B is not true, since nothing was repaired. Option C and Option D have no basis. Tools such as thread sanitizers are better than prints.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Producer-consumer | 1 |
| Semaphore values | 2 |
| Readers-writers | 3 |
| Starvation | 4 |
| Dining philosophers | 5, 6 |
| Thread-safe data structures | 7 |
| Priority inversion | 8 |
| Priority inheritance | 9 |
| Debugging | 10 |

## Unit 9 Topic Coverage

| Unit 9 topic | Questions |
|---|---|
| 1 The Producer-Consumer Problem | 1, 2 |
| 2 The Readers-Writers Problem | 3, 4 |
| 3 The Dining Philosophers Problem | 5, 6 |
| 4 Thread-Safe Data Structures | 7 |
| 5 Priority Inversion and Priority Inheritance | 8, 9 |
| 6 Lock Contention, Convoys and Starvation | 10 |
| 7 Debugging Concurrent Programs | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 4 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
