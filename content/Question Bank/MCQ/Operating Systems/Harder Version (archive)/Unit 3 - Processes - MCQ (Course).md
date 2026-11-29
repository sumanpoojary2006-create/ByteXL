# Operating Systems 3: Processes — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Processes
- **Chapter:** Unit 3
- **Scope:** All 10 Unit 3 topics (The Process Abstraction; Process States; The Process Control Block; Scheduling Queues; Context Switching; Schedulers and Dispatchers; fork; exec; Termination and wait; Orphans and Zombies)
- **Taxonomy:** Subject `tactical`, topic `processes-and-scheduling`, subtopics `process-concept`, `process-scheduling` and `operations-on-processes` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, address or counter represents. Tracing and computation questions give the starting state, the rule being applied and every step in time order.
- **Evidence rule:** Students never need to invent an unstated cost, latency, address range, table size, priority or starting state. Everything needed to answer is on the page.
- **Scope guard:** Unit 3 material only. Scheduling algorithms, threads, inter-process communication, synchronisation and deadlock are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 10 Unit 3 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Three windows, one program file

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Program-versus-process reasoning

A journalist opens the same notes application three times on a newsroom workstation. The kernel's table afterwards shows one file on disk and three entries.

| Item | Value |
|---|---|
| Program file | `/usr/bin/notes`, 1 file on disk |
| Process 410 | variable `count` = 3 |
| Process 411 | variable `count` = 7 |
| Process 412 | variable `count` = 0 |

Process 411 now executes `count = 99`.

After that assignment, how many programs and processes exist, and what do processes 410 and 412 hold?

A. There is one program and three processes; processes 410 and 412 still hold 3 and 0
B. There are three programs and three processes; 410 and 412 now hold 99 because they share the code
C. There is one program and three processes; `count` is 99 in all three because they loaded the same file
D. There is one program and one process; the other two entries are copies of the same record

### 2. The disk finished, but the CPU did not

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** State-transition timeline

On a stock-trading terminal, a process issues a disk read at t = 10 ms and blocks. The disk finishes at t = 40 ms. The machine has one core, and another process, P2, was dispatched at t = 30 ms with a time slice that ends at t = 55 ms. The scheduler picks the first process again at t = 55 ms.

| Time | Event |
|---:|---|
| 10 ms | Read issued; process blocks |
| 30 ms | P2 is dispatched on the only core |
| 40 ms | Disk read completes |
| 55 ms | P2's slice ends; the first process is dispatched |

At t = 50 ms, in what state is the first process, and how much of the 45 ms between issuing the read and running again did it spend in the ready state?

A. Ready, and 45 ms, because it was queued the whole time
B. Ready, and 15 ms of the 45 ms was spent waiting for a core
C. Blocked, and 30 ms of the 45 ms, because it is still waiting for the device
D. Running, and 0 ms, because the event it waited for has arrived

### 3. Which saved copy can be trusted?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Live versus saved register analysis

An engineer debugging an air-traffic display system dumps four control blocks at the same instant on a machine with two cores. For each it shows the state and the program counter stored in the block.

| Process | State | Program counter saved in its block |
|---|---|---|
| P1 | Running on core 0 | `0x400100` |
| P2 | Ready | `0x500200` |
| P3 | Blocked | `0x600330` |
| P4 | Running on core 1 | `0x700440` |

The block's saved registers are written when a process stops running and read when it starts again.

For which processes does the saved program counter show where the process will resume?

A. All four, because every block always holds the process's registers
B. P1 and P4 only, because running processes have the most recent values
C. P2 and P3, the two that are not on a core and so hold their only copy
D. P2 only, because a blocked process's registers are discarded

### 4. Nineteen processes woken for nothing

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Wake-up cost computation

On a ticket-booking site, twenty processes wait on one lock. When the lock is released, exactly one of them can take it. A woken process is moved to the ready queue and later dispatched. If it finds the lock already taken it blocks again immediately. Each futile wake costs one context switch of 5.2 µs plus two queue moves of 0.4 µs each. Moving the one process that gets the lock is useful work and is not counted as waste.

How much time is wasted per release if the kernel wakes all waiters, and if it wakes one?

A. 114 µs when it wakes all, and 0 µs when it wakes one
B. 19 µs when it wakes all, and 0 µs when it wakes one
C. 120 µs when it wakes all, and 0 µs when it wakes one
D. 114 µs when it wakes all, and 114 µs when it wakes one

### 5. Halving the slice

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Switch-overhead computation

A render-farm node has 400 ms of useful computation to run with several ready processes. Each context switch costs 1 µs of direct work plus 4 µs of indirect cost from cold caches and the TLB, which is 5 µs in all. With a 2 ms time slice there are 200 switches. The administrator changes the slice to 0.5 ms.

What share of the machine's time is lost to switching with the 0.5 ms slice?

A. About 0.2%
B. About 0.5%
C. About 2.0%
D. About 1.0%

### 6. The cheapest part of the delay

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Dispatch-latency analysis

The controller of a robotic surgery arm must keep its worst-case dispatch latency within 500 µs. The measured worst case of each component is below.

| Component | Worst case |
|---|---:|
| Interrupt delivered after masking | 120 µs |
| The interrupt handler runs | 30 µs |
| Kernel leaves a section it will not be preempted inside | 800 µs |
| Scheduler chooses the next process | 8 µs |
| Dispatcher performs the handover | 4 µs |
| New process warms its caches | 18 µs |

The total is 980 µs. Four changes are proposed, and only one can be applied.

Which single change brings the worst case within 500 µs?

A. Cut the non-preemptible section by 70%
B. Halve both the interrupt-masked time and the handler time
C. Make the dispatcher's handover instantaneous
D. Make the scheduler's choice instantaneous

### 7. Eight lines from four processes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork-tree counting

The program below, from a restaurant kitchen-display system, is run with output going to a terminal, so every line is flushed as soon as it is printed.

```c
printf("A\n");
if (fork() == 0) {
    fork();
    printf("B\n");
} else {
    printf("C\n");
    fork();
}
printf("D\n");
```

Each `fork` succeeds. How many lines are printed in total, and how many processes exist at the end?

A. 12 lines, from 4 processes
B. 6 lines, from 3 processes
C. 8 lines, from 4 processes
D. 9 lines, from 5 processes

### 8. Same process, different program

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exec behaviour analysis

A courier company's label-printing tool exists in two versions that differ only in the path passed to `exec`. Version 1 uses `/bin/echo`, which exists. Version 2 uses `/bin/ecoh`, a typing mistake, which does not exist.

```c
printf("start\n");
execl(PATH, "echo", "hi", NULL);
printf("after\n");
```

Each version prints its lines to a terminal. What does each print, and does the process identifier change in version 1?

A. Version 1 prints `start` and `hi` with the same PID; version 2 prints `start` only
B. Version 1 prints `start`, `hi` and `after` with a new PID; version 2 prints `start` and `after`
C. Version 1 prints `start` and `hi` with a new PID; version 2 prints `start` only
D. Version 1 prints `start` and `hi` with the same PID; version 2 prints `start` and `after`

### 9. Four endings, one parent

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Status decoding

A parent process in a genome-sequencing pipeline forks four children and collects each with `wait`, checking `WIFEXITED` and `WIFSIGNALED` before reading a value. On Linux the exit code occupies only the low eight bits.

| Child | What it did |
|---:|---|
| 1 | Called `exit(3)` |
| 2 | Wrote through a null pointer and was ended by signal 11 |
| 3 | Called `exit(256)` |
| 4 | Called `exit(300)` |

What does the parent print for each of the four children?

A. Exited 3; killed by signal 11; exited 256; exited 300
B. Exited 3; killed by signal 11; exited 0; exited 44
C. Exited 3; killed by signal 11; exited 0; exited 300
D. Exited 3; exited 11; exited 0; exited 44

### 10. A server that fills the table

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Zombie exhaustion estimate

A food-delivery web server forks one child per request and never calls `wait`, and it does not ignore `SIGCHLD`. Each child exits at once. The kernel's process table has 32,768 slots, of which 300 are used by the rest of the machine plus 1 by the server. The server handles 40 requests per second.

| Fact | Value |
|---|---:|
| Process table slots | 32,768 |
| Already in use | 301 |
| Requests per second | 40 |

When will `fork` start to fail, and what stops the problem?

A. Never, because zombies hold no memory and so cannot exhaust anything
B. After about 6.8 minutes; the parent must collect its children
C. After about 13.5 minutes; the parent must collect its children
D. After about 13.5 minutes; killing each zombie with `kill -9` clears its slot

---

## Instructor Key

### 1. A

A program is the passive file, and each launch builds a separate process with its own address space, so `count` lives in three different places. Setting it in process 411 cannot reach the others. Option C is the common confusion: loading from the same file does not make the variables shared. Option B counts the file once per launch and then lets processes share data because they share code, and the code is the only thing they share.

### 2. B

A blocked process whose event has happened does not run: it becomes ready, and there is no arrow from blocked to running. From 10 to 40 ms it was blocked, a total of 30 ms. From 40 to 55 ms it was ready, waiting for P2's slice to end, which is 15 ms. At 50 ms it is therefore ready. Option C keeps it blocked after the disk finished, and Option D is the arrow that does not exist. Option A charges the 30 ms of genuine device waiting to the ready queue.

### 3. C

The state field decides which copy is real. A running process keeps its registers in the processor, so the copy in its block is stale and ignored. A ready or blocked process is not on a core, so the block holds its only copy. That makes P2 and P3 the processes whose saved counter is valid. Option A assumes the copies always agree, and Option B has the rule backwards. Option D is wrong because blocked processes must be resumed too, and the block is how.

### 4. A

Waking all makes 19 processes run for nothing, and each wasted visit costs 5.2 + 0.4 + 0.4 = 6.0 µs, so 19 × 6.0 = 114 µs. The twentieth wakeup is the one that succeeds, so it is not waste, which rules out Option C. Waking one wakes only the process that can use the lock, so nothing is wasted. This is the thundering herd, and a wakeup should be as narrow as the event that caused it. Option D gets the cost of waking all right and then charges the same to a narrow wakeup.

### 5. D

A quarter of the slice means four times as many switches: 800, costing 800 × 5 µs = 4 ms. Against 400 ms of work, that is about 1.0% of the machine, up from about 0.25%. Option A counts only the 1 µs direct cost, which ignores the larger indirect part that the processor never reports. Option B doubles the cost rather than quadrupling it. Option C charges each switch twice. The shorter slice improves response and every figure moves with it.

### 6. A

Cutting 800 µs by 70% saves 560 µs and leaves 420 µs, which meets the limit. The scheduler's choice and the dispatcher's handover together are only 12 µs, so removing either changes almost nothing. Halving the masking and handler time saves 75 µs and leaves 905. The component that breaks the deadline is the one nobody is acting in. Option D and Option C optimise the code people argue about, and neither touches the dominant row.

### 7. C

The original process prints A and forks. The child takes the first branch, forks again, and both child processes print B, giving two B lines. The parent prints C, then forks, but its new child starts after the print, so C appears once. Four processes then reach the last line, so D appears four times. The total is 1 + 2 + 1 + 4 = 8 lines. Option B misses the second fork in one of the branches. Option A assumes every process prints all four letters, and Option D counts an extra process and an extra C line.

### 8. D

A successful `exec` replaces the address space and never returns, so `after` is gone along with the old program, and the process keeps its identifier because only the program changed. A failed `exec`, which fails because the file is missing, leaves the old program intact and returns -1, so the next line runs and prints `after`. Option B lets the old code continue after a success, and Option C makes a new process, which is what `fork` does and `exec` does not. Option A assumes a failure ends the program.

### 9. B

Child 1 passes 3 straight through. Child 2 never reached `exit`, so `WIFSIGNALED` is true and `WTERMSIG` gives 11. Children 3 and 4 hit the eight-bit limit: 256 keeps only its low eight bits, which is 0, and 300 becomes 300 − 256 = 44. Child 3's 0 reads as success without any warning. Option A skips the truncation, and Option D reads an exit value from a child that was killed, a number that was never filled in. Option C truncates one value and forgets the other.

### 10. C

Each uncollected child leaves a zombie that holds a table slot and a process id, though no memory. The free slots are 32,768 − 301 = 32,467, and at 40 per second they last 32,467 / 40, about 812 seconds, or 13.5 minutes. The fix lies in the parent: call `wait`, handle `SIGCHLD` with a collecting loop, or ignore `SIGCHLD`. Option D does not work, since a zombie is already dead and cannot be killed. Option A is the argument that makes the failure invisible for days, and Option B is a mis-counted rate.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Program-versus-process reasoning | 1 |
| State-transition timeline | 2 |
| Live versus saved register analysis | 3 |
| Wake-up cost computation | 4 |
| Switch-overhead computation | 5 |
| Dispatch-latency analysis | 6 |
| Fork-tree counting | 7 |
| Exec behaviour analysis | 8 |
| Status decoding | 9 |
| Zombie exhaustion estimate | 10 |

## Unit 3 Topic Coverage

| Unit 3 topic | Questions |
|---|---|
| 1 The Process Abstraction | 1 |
| 2 Process States and State Transitions | 2 |
| 3 The Process Control Block | 3 |
| 4 Scheduling Queues and Process Management | 2, 4 |
| 5 Context Switching | 4, 5 |
| 6 Schedulers, Dispatchers and Context Switching | 6 |
| 7 Process Creation with fork | 7, 8 |
| 8 Program Replacement with exec | 8 |
| 9 Process Termination and wait | 7, 9, 10 |
| 10 Orphan and Zombie Processes | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 2 questions
- Intermediate: 4 questions
- Advanced: 4 questions
- Correct option A: 3 questions (1, 4, 6)
- Correct option B: 2 questions (2, 9)
- Correct option C: 3 questions (3, 7, 10)
- Correct option D: 2 questions (5, 8)
- Longest consecutive run of one correct letter: 1
