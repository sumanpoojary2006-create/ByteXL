# Operating Systems 4: Threads & Multithreading — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Threads & Multithreading
- **Chapter:** Unit 4
- **Scope:** All 8 Unit 4 topics (Why Threads Exist; Thread Ownership and Resource Sharing; Processes vs Threads; User-Level and Kernel-Level Threads; Thread Lifecycle and the Thread Control Block; POSIX Threads; Thread Pools; Thread Safety, Reentrancy and Thread-Local Storage)
- **Taxonomy:** Subject `tactical`, topics `processes-thread-and-process-scheduling` (subtopics `benefits-of-threads`, `definition-of-thread`, `concept-of-multithreads`) and `processes-and-scheduling` (subtopics `multithreading-models`, `thread-libraries`, `threading-issues`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, address or counter represents. Tracing and computation questions give the starting state, the rule being applied and every step in time order.
- **Evidence rule:** Students never need to invent an unstated cost, latency, address range, table size, priority or starting state. Everything needed to answer is on the page.
- **Scope guard:** Unit 4 material only. CPU scheduling algorithms, inter-process communication, synchronisation primitives and deadlock are excluded; locks appear only as a remedy and are not analysed; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 8 Unit 4 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Six downloads, one core

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Overlapped-wait computation

A fare-comparison service fetches six airline web pages on a machine with a single core. Each fetch needs 200 ms of waiting for the network, then 10 ms of CPU time to parse the page.

| Version | How it works |
|---|---|
| X | Fetches the pages one after another in one thread: 6 × 210 ms = 1,260 ms |
| Y | Starts one thread per page, all at the same moment |

The network waits of different threads overlap completely. The single core runs one thread at a time.

How long does version Y take?

A. About 260 ms
B. About 210 ms
C. About 630 ms
D. About 1,260 ms

### 2. What thread B can see

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Shared-versus-private analysis

In a hospital bed-management service, threads A and B belong to the same process. They run the same worker function. In order, thread A does the following four things.

| # | What thread A does |
|---:|---|
| 1 | Sets the global variable `limit` to 5 |
| 2 | Sets its own local variable `x` to 5 (B has a local `x` of 1) |
| 3 | Closes file descriptor 4, which both threads were using |
| 4 | Calls `chdir("/data")` |

Exactly what does thread B observe afterwards?

A. `limit` is unchanged, B's `x` is still 1, a write to descriptor 4 still works, and relative paths resolve under `/data`
B. `limit` reads 5, B's `x` is still 1, a write to descriptor 4 fails, and relative paths now resolve under `/data`
C. `limit` is unchanged, B's `x` is 5, a write to descriptor 4 still works, and relative paths are unchanged
D. `limit` reads 5, B's `x` is 5, a write to descriptor 4 fails, and relative paths are unchanged

### 3. Fifty megabytes through a pipe

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Communication-cost computation

Two designs run the same parallel job at a weather-forecasting centre. In the process design, workers exchange data through pipes, and every byte is copied twice, once from the sender into the kernel and once from the kernel into the receiver, each at 5 GB/s. In the thread design, workers hand over a pointer to shared memory, and no bytes are copied.

| Workload | Data exchanged per round | Rounds |
|---|---|---:|
| X | 50 MB | 20 |
| Y | 1 KB | 20 |

How much copying time do the pipes add to each workload?

A. About 200 ms for X and about 4 µs for Y, because each byte is copied once
B. About 400 ms for X and about 400 ms for Y, because the cost depends only on the number of rounds
C. About 400 ms for X and about 8 µs for Y, so threads win clearly on X and hardly matter on Y
D. About 8 µs for X and about 400 ms for Y, because small messages cost the most

### 4. Four waits, three mappings

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Mapping-model timeline

A news site's image-resizing program has four user threads, and each makes one blocking `read` that takes 100 ms to complete. The machine has four cores and the disk can serve all four reads at once. Ignore CPU time.

| Model | Mapping |
|---|---|
| M1 | Many-to-one: all four user threads on one kernel thread |
| M2 | One-to-one: each user thread has its own kernel thread |
| M3 | Many-to-many: four user threads on a pool of two kernel threads |

How long does each model take to finish all four reads?

A. M1 400 ms, M2 100 ms, M3 200 ms
B. M1 400 ms, M2 100 ms, M3 100 ms
C. M1 100 ms, M2 100 ms, M3 100 ms
D. M1 400 ms, M2 400 ms, M3 200 ms

### 5. Where each thread is right now

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Thread-state tracing

A process in a ride-sharing dispatcher has three threads on a machine with two cores. Each thread has its own state.

| Time | Event |
|---|---|
| t0 | A runs on core 0, B runs on core 1, C is waiting for a core |
| t1 | B issues a disk read and blocks |
| t2 | The scheduler dispatches C onto core 1 |
| t3 | The disk read completes; no time slice has ended yet |

What are the states of A, B and C immediately after t3?

A. A running, B running, C running; none are blocked
B. A running, B blocked, C running; one is blocked
C. A running, B runnable, C runnable; none are blocked
D. A running, B runnable, C running; none are blocked

### 6. The loop that passes the same address

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Argument-passing analysis

A payroll program starts three workers in a loop and then joins them. Each worker prints the value its argument points to.

```c
long i;
for (i = 0; i < 3; i++)
    pthread_create(&t[i], NULL, worker, &i);
for (int k = 0; k < 3; k++)
    pthread_join(t[k], NULL);
```

A worker reads `*arg` at some unpredictable moment after it starts, and the loop variable `i` keeps changing while the loop runs.

What will the three workers print, and how can the program be made to print what the programmer expects?

A. Not guaranteed: a worker may print 0 to 3; a separate argument per thread fixes it
B. It always prints `3 3 3`, because the loop always finishes before any worker starts
C. It prints `0 1 2` in some order, because each thread gets its own copy of `i`
D. It always prints `0 1 2`, because threads always start in the order they were created

### 7. A pool sized for the wrong machine

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Pool-size computation

A ticket-resale service runs in a container whose scheduling limit is 2 cores on a host that reports 64 cores. Each task spends 45 ms waiting for a database and 5 ms computing. The pool-size rule is:

```text
threads = cores x (1 + wait time / compute time)
```

What pool size should the service use?

A. 128 threads
B. 640 threads
C. 20 threads
D. 2 threads

### 8. The function that guards itself and still hangs

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Thread-safety versus reentrancy

In a telecom billing system, a logging function `log_msg` locks a mutex, formats a message into a static buffer, writes it, and unlocks. Many threads call it at once and it works correctly. One day a signal handler runs on a thread that was inside `log_msg` and holding the lock, and the handler calls `log_msg` too. The program hangs.

What does the hang reveal about `log_msg`, and how could the function be made safe for the signal handler too?

A. `log_msg` is both thread-safe and reentrant, because the lock protects it in every case
B. `log_msg` is reentrant but not thread-safe, because the hang shows the lock is missing
C. `log_msg` is neither, because a lock can never make a function thread-safe
D. `log_msg` is thread-safe but not reentrant; a caller-supplied buffer would make it reentrant

### 9. Which of these must change when the CPU moves to another thread?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Thread-control-block analysis

A smart speaker's kernel switches from one thread to another thread of the same process. Six items are listed.

| Item | Description |
|---|---|
| A | The general registers and program counter |
| B | The stack pointer |
| C | The page table base address |
| D | The open file table |
| E | The signal mask |
| F | The program's code |

Which items must be saved and loaded differently for the new thread?

A. A, B and C
B. A, B and E
C. All six
D. A and B only

### 10. One crashing worker

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Isolation and memory trade-off

An e-commerce checkout server has eight workers, each handling 25 requests at the moment one worker dereferences a null pointer. In the process design each worker is a separate process with 40 MB of private memory. In the thread design, the workers share one 40 MB image and each has a 2 MB stack.

| Design | Memory before the crash | Effect of the crash |
|---|---|---|
| Eight processes | 8 × 40 MB | Only the crashing process ends |
| Eight threads | 40 MB + 8 × 2 MB | The whole process ends |

How many requests are lost and how much memory is used before the crash?

A. Processes: 25 lost and 56 MB; threads: 200 lost and 320 MB
B. Processes: 25 lost and 320 MB; threads: 25 lost and 56 MB
C. Processes: 25 lost and 320 MB; threads: 200 lost and 56 MB
D. Processes: 200 lost and 320 MB; threads: 25 lost and 56 MB

---

## Instructor Key

### 1. A

All six waits happen together, so the last page arrives at about 200 ms. The parsing cannot overlap, because there is only one core, so six 10 ms jobs add 60 ms: 200 + 60 = 260 ms. Option B assumes the parsing also overlaps, which needs six cores. Option D is the sequential time, which ignores the overlap that is the point of the threads. Option C is a half-way guess with no basis in either resource.

### 2. B

A global variable lives in memory every thread shares, so B sees 5. A local variable lives on each thread's own stack, so B's copy stays at 1. The descriptor table and the working directory belong to the process, so a close and a `chdir` by A apply to B too. Option C swaps shared and private in all four places. Option D makes the local shared and the working directory private. Option A treats the global and the descriptor table as private, and only gets the working directory right.

### 3. C

For X, 50 MB at 5 GB/s is 10 ms per copy, so 20 ms per round and 400 ms over 20 rounds. For Y, 1 KB twice at 5 GB/s is about 0.4 µs per round, so about 8 µs in total. The gap between threads and processes therefore depends on how much data crosses the boundary. Option A counts one copy and not two. Option B ignores the size of the message, and Option D swaps the two workloads.

### 4. A

In M1 the kernel sees one thread, so the first blocking call stops everything and the four waits happen one after another: 400 ms. In M2 each kernel thread blocks alone, so the waits overlap: 100 ms. In M3 two kernel threads can be blocked at a time, so the reads run in two rounds: 200 ms. Option C lets every model overlap fully, and Option D withholds the overlap from M2. Option B gives M3 the full overlap that a pool of two cannot provide.

### 5. D

When the disk read completes B's wait is over, so it becomes runnable. Both cores are busy with A and C, and no slice has ended, so B must wait for a core. There is no arrow from blocked to running. Option A uses that missing arrow. Option B leaves B blocked after its event has happened. Option C stops C running at t3, although nothing has taken it off its core.

### 6. A

All three threads receive the address of the same variable, so each reads whatever `i` holds at the moment it runs. If the loop has finished it reads 3, and if a worker runs early it may read 0, 1 or 2. Nothing fixes the order, and a separate argument per thread, such as a small array of values, removes the sharing. Option D assumes creation order is run order. Option B assumes the loop always wins, and Option C confuses passing a pointer with passing a copy.

### 7. C

The ratio of waiting to computing is 45 / 5 = 9, so the multiplier is 1 + 9 = 10. The cores that count are the 2 the container may actually use, which gives 2 × 10 = 20. Option B reads the host's 64 cores and builds a pool of 640 that would spend the small quota on switching. Option A multiplies the host's cores by 2, which has no basis. Option D is the CPU-bound answer, which ignores that these tasks mostly wait.

### 8. D

The lock makes the function correct for concurrent callers on different threads, so it is thread-safe. When the handler re-enters on the same thread, it waits for a lock that its own interrupted code holds, which is a failure of reentrancy. A reentrant function avoids shared state altogether and so needs no lock. Option B reads the hang backwards. Option C rejects locks as a technique, which the lesson lists as a standard one. Option A claims the lock covers a case where it is the cause of the failure.

### 9. B

The registers, the stack pointer and the signal mask belong to the thread and sit in its control block, so they change at a thread switch. The page table, the file table and the code belong to the process, and both threads use the same ones, so loading a new page table is not needed. That is the reason a thread switch is cheaper. Option A reloads the address space, which is the process-switch cost. Option D forgets that each thread has its own signal mask. Option C copies everything the threads share.

### 10. C

A segmentation fault in one process kills only that process, so 25 requests are lost, while the same fault in one thread ends the whole process and every thread in it, so 8 × 25 = 200 are lost. In exchange the thread design needs 40 + 16 = 56 MB against 8 × 40 = 320 MB. Sharing buys economy and communication speed, and it costs isolation. Option D swaps the failure effects. Option A swaps the memory figures. Option B assumes the threads fail separately, which ignores the shared address space.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Overlapped-wait computation | 1 |
| Shared-versus-private analysis | 2 |
| Communication-cost computation | 3 |
| Mapping-model timeline | 4 |
| Thread-state tracing | 5 |
| Argument-passing analysis | 6 |
| Pool-size computation | 7 |
| Thread-safety versus reentrancy | 8 |
| Thread-control-block analysis | 9 |
| Isolation and memory trade-off | 10 |

## Unit 4 Topic Coverage

| Unit 4 topic | Questions |
|---|---|
| 1 Why Threads Exist | 1, 10 |
| 2 Thread Ownership and Resource Sharing | 2 |
| 3 Processes vs Threads | 3, 9, 10 |
| 4 User-Level and Kernel-Level Threads | 4 |
| 5 Thread Lifecycle and the Thread Control Block | 5, 9 |
| 6 POSIX Threads | 6 |
| 7 Thread Pools | 7 |
| 8 Thread Safety, Reentrancy and Thread-Local Storage | 8 |

## Difficulty and Answer-Key Balance

- Foundational: 0 questions
- Intermediate: 6 questions
- Advanced: 4 questions
- Correct option A: 3 questions (1, 4, 6)
- Correct option B: 2 questions (2, 9)
- Correct option C: 3 questions (3, 7, 10)
- Correct option D: 2 questions (5, 8)
- Longest consecutive run of one correct letter: 1
