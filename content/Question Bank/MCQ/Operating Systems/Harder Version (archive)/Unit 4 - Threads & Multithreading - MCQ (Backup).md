# Operating Systems 4: Threads & Multithreading — 20 Higher-Order MCQs (Backup)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 8 Unit 4 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Four cores and a serial setup

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Speed-up computation

A claims-processing batch job runs on a machine with four cores. It begins with 20 ms of setup that must run on one thread, then has 320 ms of independent computation that can be split evenly among threads. Ignore the cost of creating threads.

| Phase | Time on one thread | Can be split? |
|---|---:|---|
| Setup | 20 ms | No |
| Computation | 320 ms | Yes, evenly |

How long does the job take with four threads, and what is the speed-up over a single thread?

A. 80 ms, a speed-up of 4.25 times
B. 340 ms, a speed-up of 1 time
C. 100 ms, a speed-up of 3.4 times
D. 85 ms, a speed-up of 4 times

### 2. Eight threads on two cores

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Oversubscription analysis

A video-encoding program has eight independent CPU-bound tasks of 100 ms each. It runs on a machine with two cores and does no waiting. Ignore the cost of switching between threads.

| Run | Threads used |
|---|---:|
| R1 | 2 |
| R2 | 4 |
| R3 | 8 |

How long does each run take to finish all eight tasks?

A. 400 ms in all three runs; extra threads add no speed once the cores are busy
B. 400 ms, 200 ms and 200 ms, because eight threads are no better than four
C. 400 ms, 200 ms and 100 ms, because each doubling of threads halves the time
D. 800 ms, 400 ms and 200 ms, because only half the work can run at a time

### 3. Counting the copies of five variables

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Variable-scope classification

Several threads in a ride-pricing service run the same worker function. The program is below.

```c
int total = 0;                      /* V1 */

void *worker(void *arg) {
    static int calls = 0;           /* V2 */
    int i;                          /* V3 */
    __thread int id;                /* V4 */
    int *buf = arg;                 /* V5, pointing at one malloc'd block made by main */
    ...
}
```

Variable V5 is a local pointer whose value is the same block in every thread.

How many of the five variables exist as exactly one copy shared by all threads?

A. Four: everything except `i`
B. Two: `total` and `calls`
C. One: `total` only, because a static inside a function is per call
D. Three: `total`, `calls` and `buf`

### 4. The pointer to a finished frame

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Stack-ownership analysis

In a stock-ticker service, thread A runs a function that declares `int result = 42;` and stores `&result` in a global pointer `shared_ptr`. Thread A then returns from the function and carries on with other calls. Later, thread B reads `*shared_ptr`.

Stacks are private to each thread by convention and not by hardware protection, and a returned function's stack frame is reused by later calls.

What happens when thread B reads?

A. B reads 42 reliably, because a thread's stack is kept until the thread ends
B. B crashes at once with a protection fault, because one thread's stack is hidden from the others
C. B can read the address freely, but the value is no longer reliable once A's frame is reused
D. B reads 42 reliably, because the value was copied to the heap when the address was stored

### 5. Two failures, two error numbers

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Thread-local state tracing

At a stadium ticket-scanner gate, thread A calls `open` on a missing file and fails with error 2. At the same moment thread B calls `open` on a file it may not read and fails with error 13. Each thread prints `errno` immediately after its own call. On this system, `errno` is stored per thread.

What do A and B print?

A. Both print 2, because the first failure sets `errno` for the process
B. Both print 13, because the later failure overwrites the first
C. The output is unpredictable, because both threads write one shared `errno`
D. A prints 2 and B prints 13, because each thread has its own copy of errno

### 6. Two threads, two privilege levels

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Design feasibility

A developer at a payments company wants a server to read a root-owned certificate file once at start-up and then serve clients with no special rights. The proposal is to use two threads: thread 1 runs as root to read the certificate, and thread 2 runs as an ordinary user to serve clients.

Can the developer give the two threads different privileges inside one process, and what should be done instead?

A. It works, because the kernel lowers the privileges of every thread except the first
B. It works, because each thread carries its own user id and group id
C. Not with threads: credentials belong to the process, so use separate processes
D. It works only if the second thread is created as a detached thread

### 7. One process, three thread ids

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Process-listing interpretation

An SRE inspecting a game server sees a listing of threads on a Linux system.

| UID | PID | PPID | LWP | NLWP | CMD |
|---|---:|---:|---:|---:|---|
| alice | 5210 | 2210 | 5210 | 3 | `./server` |
| alice | 5210 | 2210 | 5211 | 3 | `./server` |
| alice | 5210 | 2210 | 5212 | 3 | `./server` |

What does `getpid` return in each thread, and how many processes are shown?

A. 5210 in all three threads; one process with three threads
B. 5210, 5211 and 5212 in the three threads; three processes
C. 5210 in the first thread only; one process, and the others are not counted
D. 5210 in all three threads; three processes, because there are three rows

### 8. Four clone calls

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Sharing-flag analysis

A systems programmer building a container runtime notes that on Linux, `clone` takes flags that choose what the new task shares with its creator. `CLONE_THREAD` requires `CLONE_SIGHAND`, and `CLONE_SIGHAND` requires `CLONE_VM`. Four calls are made.

| Call | Flags passed |
|---|---|
| 1 | None |
| 2 | `CLONE_VM`, `CLONE_FILES`, `CLONE_FS`, `CLONE_SIGHAND`, `CLONE_THREAD` |
| 3 | `CLONE_FILES` only |
| 4 | `CLONE_THREAD` only |

What does each of the four `clone` calls create?

A. 1 makes a process, 2 makes a thread, 3 is rejected, and 4 makes a task with shared memory
B. 1 makes a process, 2 makes a thread, 3 makes a thread, and 4 makes a thread
C. 1 makes a thread, 2 makes a process, 3 makes a thread, and 4 makes a thread
D. 1 is a process, 2 is a thread, 3 has own memory with shared files, and 4 is rejected

### 9. A blocking read in a one-kernel-thread library

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Blocking-call timeline

A photo-sharing app has three user threads on a device with four cores. Thread X makes a blocking `read` that takes 80 ms and then computes for 10 ms. Threads Y and Z each compute for 40 ms. In the many-to-one model X runs first. In the one-to-one model all three start at once.

| Thread | Work |
|---|---|
| X | 80 ms blocking read, then 10 ms compute |
| Y | 40 ms compute |
| Z | 40 ms compute |

How long does the program take under many-to-one and under one-to-one?

A. Many-to-one 170 ms; one-to-one 90 ms
B. Many-to-one 130 ms; one-to-one 90 ms
C. Many-to-one 90 ms; one-to-one 90 ms
D. Many-to-one 170 ms; one-to-one 170 ms

### 10. Eight user threads on three kernel threads

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Many-to-many analysis

A mobile-game runtime maps eight user threads onto a pool of three kernel threads on a four-core device. Two of the user threads make blocking disk reads at the same moment, and each blocked read holds its kernel thread until it finishes. The other six user threads are ready to compute.

What can the program do while the two reads are pending?

A. Run four kernel threads on four cores, one for each core
B. Run nothing, because a blocked read stops the whole pool
C. Run only one kernel thread, on one core, which shares its time among the six ready threads
D. Run three kernel threads on three cores, because the blocked ones do not count

### 11. A stack for every task

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Stack-reservation computation

A chat-messaging server handles 10,000 concurrent tasks. In design P each task is a kernel thread with an 8 MB stack reservation. In design Q the runtime uses a lightweight task with a 4 KB stack, multiplexed onto 8 kernel threads that each have an 8 MB reservation.

| Design | Stack space reserved |
|---|---|
| P | 10,000 × 8 MB |
| Q | 8 × 8 MB + 10,000 × 4 KB |

Roughly how much stack space does each design reserve?

A. P about 80 MB; Q about 103 MB
B. P about 103 MB; Q about 80,000 MB
C. P about 80,000 MB; Q about 64 MB
D. P about 80,000 MB; Q about 103 MB

### 12. Which of eight items go in the process block?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Record classification

The kernel of an automotive control unit keeps one process control block per process and one thread control block per thread. Eight items need a home.

| # | Item |
|---:|---|
| 1 | The address space description |
| 2 | The program counter |
| 3 | The open file table |
| 4 | The stack pointer |
| 5 | The table of signal handlers |
| 6 | The signal mask |
| 7 | The thread id |
| 8 | The scheduling priority |

How many of the eight belong in the process control block?

A. Two: items 1 and 3
B. Three: items 1, 3 and 5
C. Four: items 1, 3, 5 and 6
D. Five: items 1, 3, 5, 6 and 8

### 13. Who cleans up after three finished threads

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Termination analysis

In a wind-turbine telemetry collector, three threads have finished. Joinable threads keep their resources until another thread joins them, and a detached thread frees them itself when it ends.

| Thread | Kind | Joined by another thread? |
|---|---|---|
| T1 | Joinable | Yes |
| T2 | Joinable | No |
| T3 | Detached | Not applicable |

Which threads still hold resources?

A. T2 only
B. T2 and T3
C. T1 and T2
D. All three

### 14. Ten thousand small records

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Bookkeeping computation

In an IoT gateway's kernel, a process control block takes 4,096 bytes and holds the shared resources. A thread control block takes 400 bytes. A process needs one process block and one thread block for its first thread. Compare two ways to run 10,000 workers.

| Design | Records |
|---|---|
| Threads | 1 process block + 10,000 thread blocks |
| Processes | 10,000 × (1 process block + 1 thread block) |

Roughly how many times more bookkeeping memory do the processes need?

A. About 1 time
B. About 100 times
C. About 2 times
D. About 11 times

### 15. The failure that errno does not report

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Error-handling analysis

A weather-alert program tries to create a thread and the call fails because the system is out of resources. The call returns 11, which means `EAGAIN`, and `errno` still holds its earlier value of 0.

```c
int rc = pthread_create(&t, NULL, worker, NULL);
```

How should the program test for this failure and report it?

A. `if (rc < 0) perror("pthread_create");`
B. `if (rc != 0) fprintf(stderr, "%s\n", strerror(rc));`
C. `if (errno != 0) fprintf(stderr, "%s\n", strerror(rc));`
D. `if (rc == -1) fprintf(stderr, "%s\n", strerror(errno));`

### 16. Three workers and a main that returns

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Termination-behaviour tracing

A stadium-scoreboard program creates three worker threads that each sleep for two seconds and then print one line. The main thread then does one of three things.

| Version | What `main` does after creating the workers |
|---|---|
| V1 | Returns at once |
| V2 | Calls `pthread_exit(NULL)` |
| V3 | Joins all three workers, then returns |

How many lines does each version print?

A. V1 prints 0 lines, V2 prints 0 and V3 prints 3
B. V1 prints 3 lines, V2 prints 3 and V3 prints 3
C. V1 prints 0 lines, V2 prints 3 and V3 prints 0
D. V1 prints 0 lines, V2 prints 3 and V3 prints 3

### 17. The database got slower

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Pool-size recomputation

A pool serves tasks on an 8-core fraud-detection server using this rule:

```text
threads = cores x (1 + wait time / compute time)
```

Each task computes for 20 ms and waits 60 ms for a database, so the pool is sized at 32. The database then slows down and each wait becomes 120 ms, while the compute time stays at 20 ms.

What pool size does the rule now give?

A. 48 threads
B. 56 threads
C. 32 threads
D. 64 threads

### 18. A pool that waits on itself

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Starvation-deadlock analysis

A document-conversion service's pool has four workers. Each outer task submits one subtask to the same pool and then blocks until the subtask returns. Queued tasks are served in the order they arrived.

| Situation | Outer tasks submitted |
|---|---:|
| S1 | 3 |
| S2 | 4 |
| S3 | 5 |

Which situations freeze?

A. S3 only
B. S1 and S2 only
C. S2 and S3 only
D. All three

### 19. Six increments, one wrong total

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Race-condition tracing

Two threads in a seat-reservation service each increment a shared counter three times, without a lock. An increment is two steps: read the counter into a private register, then write back the register plus one. The counter starts at 0, and the steps run in this order.

| Step | Thread | Action |
|---:|---|---|
| 1 | T1 | read (gets 0) |
| 2 | T2 | read (gets 0) |
| 3 | T1 | write 1 |
| 4 | T1 | read (gets 1) |
| 5 | T1 | write 2 |
| 6 | T1 | read (gets 2) |
| 7 | T1 | write 3 |
| 8 | T2 | write 1 |
| 9 | T2 | read (gets 1) |
| 10 | T2 | write 2 |
| 11 | T2 | read (gets 2) |
| 12 | T2 | write 3 |

What is the final value of the counter?

A. 6
B. 3
C. 1
D. 4

### 20. A buffer that outlives its caller

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Reentrancy remedy analysis

In a shipping-label service, a function `label()` formats its result into a static buffer and returns a pointer to it. Thread 1 calls `label(5)` and gets the pointer. Before thread 1 prints it, thread 2 calls `label(9)` and overwrites the same buffer, and thread 1 then prints the wrong text. Four remedies are proposed.

| Option | Remedy |
|---|---|
| A | Make the buffer thread-local with `__thread` |
| B | Wrap the function body in a mutex |
| C | Rely on each thread having its own stack |
| D | Replace threads with a single thread |

Which of the four remedies works, and where does each of the others fall short?

A. Thread-local storage fixes the threads case, not a re-entering signal handler; a caller-supplied buffer fixes both
B. It is already thread-safe, because every thread has its own private stack, which holds the buffer
C. A mutex around the function body fixes it, because the returned pointer stays valid after the unlock
D. Nothing short of replacing the threads with separate processes can fix this problem

---

## Instructor Key

### 1. C

With one thread the job takes 20 + 320 = 340 ms. With four threads the setup stays at 20 ms and the computation falls to 320 / 4 = 80 ms, for 100 ms, which is 340 / 100 = 3.4 times faster. Option D spreads the setup over four threads as well, which a serial phase cannot do. Option B is the unsplit time. Option A drops the setup from the parallel time. Four cores give less than four times because part of the job stays serial.

### 2. A

Eight tasks of 100 ms are 800 ms of work, and two cores can do 200 ms of it per 100 ms of real time, so the minimum is 400 ms whatever the thread count. A thread only helps when there is a core free to run it, and extra threads on busy cores only add switching. Option C imagines cores that do not exist. Option D doubles the time as if one core did the work, and Option B stops the gain at four threads, but the limit is the two cores.

### 3. B

A global and a function-level static each have one location for the whole process, so V1 and V2 are shared. `i` lives on each thread's own stack, and `id` is thread-local, so every thread has its own. `buf` is a local variable, so each thread has its own pointer, even though they all point to one shared block on the heap. Option D counts the block as if it were the variable. Option C takes a static to be per call, and Option A counts the thread-local variable as shared.

### 4. C

All threads share one address space, so B can follow the pointer without any fault. That makes the bug quiet. The frame that held `result` ended when A's function returned, and later calls by A reuse that space, so B may read 42 or something else. Option B assumes hardware isolation that does not exist between threads. Option A confuses a thread's lifetime with a function's. Option D invents a copy that nothing made.

### 5. D

A per-thread `errno` gives each thread its own copy, so a failure in one cannot overwrite what the other is about to read. A sees 2 and B sees 13, whatever the timing. Option C describes what would happen with one shared variable, which is exactly the problem that per-thread storage was introduced to avoid. Option B and Option A each pick a winner, but there is nothing to win.

### 6. C

The user id, group id and permissions are among the things all threads of a process share, so one thread cannot run with fewer rights than another. A design that needs different privileges must put the parts in different processes. Option B assumes credentials belong to a thread, and Option A invents a rule the kernel does not have. Option D brings in joinable and detached threads, which are about cleaning up, not about identity.

### 7. A

The kernel tracks tasks, and threads of one process share the same process id and differ in thread id, shown here as LWP. `getpid` gives the shared 5210 everywhere, and `gettid` would give 5210, 5211 and 5212. NLWP confirms three threads in the one process. Option B reads thread ids as process ids. Option C treats only the first thread as part of the process, and Option D counts rows rather than distinct PIDs.

### 8. D

With no sharing flags the child is a copy, which is a process. With all five the child is a thread. A call that shares only the descriptor table gives separate address spaces and shared open files, which is neither, and `CLONE_THREAD` without the flags it depends on is refused, since a signal handler pointer means nothing in another address space. Option C labels processes and threads the wrong way round. Option B calls the partial combinations threads, and Option A rejects the legal one and accepts the illegal one.

### 9. A

In many-to-one X's blocking call stops the one kernel thread, so Y and Z cannot run during the 80 ms wait. The work then runs one after another: 80 + 10 + 40 + 40 = 170 ms. In one-to-one X blocks alone, and Y and Z compute on other cores, so the program ends when X does, at 80 + 10 = 90 ms. Option C lets the one kernel thread do useful work during the wait. Option D withholds the parallelism from one-to-one. Option B assumes only one of Y and Z is stalled.

### 10. C

A blocked read occupies the kernel thread that issued it, so two of the three are stuck. Only one remains, so one core serves all six ready user threads in turn. The pool size, not the core count, limits the parallelism. Option D forgets that two kernel threads are held. Option A ignores the pool size of three, and Option B treats the pool as a many-to-one model, which one blocked kernel thread does not cause here.

### 11. D

Design P reserves 10,000 × 8 MB = 80,000 MB. Design Q reserves 8 × 8 = 64 MB for the kernel threads plus 10,000 × 4 KB, which is about 39 MB, for about 103 MB. That difference is why lightweight tasks allow far more concurrency. Option B swaps the designs. Option C forgets the lightweight tasks' own stacks, and Option A makes a slip of a thousand in the first figure. Only the part of a stack that is touched uses real memory, but the reservation still limits the count.

### 12. B

What all the threads use together goes in the process block: the memory map, the open files and the signal handlers. What defines one thread's own position goes in its block: the program counter, the stack pointer, the signal mask, the thread id and the priority. Option C puts the signal mask with the handlers, but handlers are shared and the mask is private. Option D moves the mask and the priority to the shared side. Option A leaves the handlers in the thread's block, where they would be shared in name only.

### 13. A

A joinable thread that was joined has been collected, so T1 is gone. A detached thread cleans up on its own when it returns, so T3 is gone too. T2 has finished but nobody has asked for its result, so its stack and record remain, which is the thread version of a zombie. Option C forgets that joining collects the thread. Option D assumes nothing is ever freed, and Option B wrongly keeps the detached thread.

### 14. D

The threads need 4,096 + 10,000 × 400 = 4,004,096 bytes. The processes need 10,000 × 4,496 = 44,960,000 bytes. The ratio is about 11. Options C, B and A each mis-scale the comparison: the ratio comes from 4,496 bytes per process against 400 per thread plus one shared block. A thread block is small because it points to the shared record instead of copying it.

### 15. B

The pthread functions return the error number as their result and leave `errno` alone, so the check has to test the return value and translate it. Option D expects the -1 and `errno` convention of system calls, and 11 is not -1. Option C tests `errno`, which is still 0 and so reports nothing. Option A tests the return value for a negative number, which never occurs here, and `perror` would print the stale `errno`.

### 16. D

When `main` returns, the process ends and every thread with it, before the sleeps are over, so V1 prints nothing. `pthread_exit` ends only the calling thread, so the process stays alive until the workers finish, and V2 prints three lines. V3 waits for the workers, so it prints three as well. Option B lets the workers outlive a returning `main`. Option A ends the process at `pthread_exit`, and Option C makes joining silent.

### 17. B

The ratio of waiting to computing is now 120 / 20 = 6, so the multiplier is 7 and 8 × 7 = 56. A slower database doubles the waiting, and the ideal pool grows with it, which is why a fixed pool sized on a healthy day misbehaves on a bad one. Option C keeps the old size. Option D doubles the pool, which would hold only if the whole multiplier doubled. Option A adds 16 with no basis in the rule.

### 18. C

In S1 three workers hold outer tasks and one stays free to take a subtask, so everything finishes. In S2 all four workers hold outer tasks, and every subtask waits behind a worker that is waiting for it, so nothing can move. In S3 the fifth outer task is queued as well, and the same freeze occurs. Option A assumes a fifth task is needed before the freeze can occur. Option D counts S1, which has a free worker, and Option B counts S1 and also misses S3.

### 19. B

T1 finishes its three increments and the counter reads 3. Then T2's first write uses the 0 it read back at step 2, so it stores 1 and overwrites T1's work. T2 then counts up from 1 and ends at 3. Three increments were lost, though the program did six. Option A is the answer if no updates were lost. Option C stops at T2's first write, and Option D has no support in the trace. A lock around the two steps would make the result 6 whatever the order.

### 20. A

The shared static buffer is the fault, because the returned pointer outlives the call. A thread-local buffer gives each thread its own, which cures the threads case, but a signal handler on the same thread would still overwrite it. Passing in a buffer removes shared state completely, which is why that remedy is the reentrant one. Option C forgets that the lock is released before the pointer is used. Option B confuses a stack with a static buffer, which sits in global data. Option D claims far more than the problem needs.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Speed-up computation | 1 |
| Oversubscription analysis | 2 |
| Variable-scope classification | 3 |
| Stack-ownership analysis | 4 |
| Thread-local state tracing | 5 |
| Design feasibility | 6 |
| Process-listing interpretation | 7 |
| Sharing-flag analysis | 8 |
| Blocking-call timeline | 9 |
| Many-to-many analysis | 10 |
| Stack-reservation computation | 11 |
| Record classification | 12 |
| Termination analysis | 13 |
| Bookkeeping computation | 14 |
| Error-handling analysis | 15 |
| Termination-behaviour tracing | 16 |
| Pool-size recomputation | 17 |
| Starvation-deadlock analysis | 18 |
| Race-condition tracing | 19 |
| Reentrancy remedy analysis | 20 |

## Unit 4 Topic Coverage

| Unit 4 topic | Questions |
|---|---|
| 1 Why Threads Exist | 1, 2 |
| 2 Thread Ownership and Resource Sharing | 3, 4, 5 |
| 3 Processes vs Threads | 2, 6, 7, 8, 12, 14 |
| 4 User-Level and Kernel-Level Threads | 9, 10, 11 |
| 5 Thread Lifecycle and the Thread Control Block | 12, 13, 14 |
| 6 POSIX Threads | 13, 15, 16 |
| 7 Thread Pools | 17, 18 |
| 8 Thread Safety, Reentrancy and Thread-Local Storage | 5, 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 4 questions
- Intermediate: 9 questions
- Advanced: 7 questions
- Correct option A: 5 questions (2, 7, 9, 13, 20)
- Correct option B: 5 questions (3, 12, 15, 17, 19)
- Correct option C: 5 questions (1, 4, 6, 10, 18)
- Correct option D: 5 questions (5, 8, 11, 14, 16)
- Longest consecutive run of one correct letter: 1
