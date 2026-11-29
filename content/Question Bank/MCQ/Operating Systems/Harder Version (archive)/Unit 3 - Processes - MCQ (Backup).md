# Operating Systems 3: Processes — 20 Higher-Order MCQs (Backup)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 10 Unit 3 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Three programs, four processes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Program-versus-process counting

An operations engineer at a logistics firm types these commands at a shell. The shell itself is not counted, and each command starts its own processes.

```
grep alpha notes.txt &
grep beta notes.txt &
cat notes.txt | wc -l
```

The third command is a pipeline, so `cat` and `wc` are two separate processes. How many distinct programs run, and how many processes are created?

A. Three programs and five processes
B. Four programs and four processes
C. Three programs and four processes
D. Three programs and three processes

### 2. From a typed command to a first instruction

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Sequence reconstruction

A systems engineer at a telecom vendor labels the steps the kernel takes when a shell runs `wc words.txt`, but lists them in no particular order.

| Label | Step |
|---|---|
| P | The old address space is discarded and the new program is mapped |
| Q | The kernel gives the new record a process id and a parent |
| R | The shell asks the kernel for a second process |
| S | The record is marked runnable and the scheduler picks it |
| T | The child asks the kernel to run `/usr/bin/wc` |
| U | The program counter is set to the start of `wc` |

In what order does the kernel take these steps when the shell runs `wc words.txt`?

A. R, Q, T, P, U, S
B. R, Q, T, U, P, S
C. Q, R, T, P, U, S
D. R, Q, P, T, U, S

### 3. The log with two impossible arrows

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Transition validation

A tracing tool in a payment gateway records six state changes for one process, in this order.

| # | Change |
|---:|---|
| 1 | New to Ready |
| 2 | Ready to Running |
| 3 | Running to Blocked |
| 4 | Blocked to Running |
| 5 | Running to Ready |
| 6 | Ready to Blocked |

How many of these changes are impossible in the five-state model, and which?

A. Three: changes 4, 5 and 6
B. Two: changes 4 and 6
C. Two: changes 4 and 5
D. One: change 4 only

### 4. Six processes marked R on four cores

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** State-letter interpretation

An SRE at an e-commerce company runs `ps` on a machine with four cores and sees this.

| PID | STAT |
|---:|---|
| 710 | R |
| 711 | R |
| 712 | R |
| 713 | R |
| 714 | R |
| 715 | R |

On Linux the letter `R` covers both a process on a core and a process queued for a core.

What can be said about these six processes at the instant of the snapshot?

A. Exactly four are running, and the other two would have shown as `S`
B. All six are running at once, because the letter `R` means running
C. At most four are on a core; the letter does not say which
D. None of them is running, because the letter `R` means ready only

### 5. Counting the bytes of bookkeeping

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Structure-size computation

A telecom switch's kernel uses a control block with the layout below. The switch holds 25,000 processes.

| Group | Field | Size in bytes |
|---|---|---:|
| Identity | `pid`, `ppid` | 8 |
| State | `state` | 4 |
| Scheduling | `priority` | 4 |
| Identity | `name` | 16 |
| Saved registers | `saved` | 76 |
| Open files | `files` | 64 |

How many bytes do the control blocks occupy in total, and how many of those are saved registers?

A. 1,900,000 bytes in total, of which 4,300,000 are saved registers
B. 4,300,000 bytes in total, of which 1,600,000 are saved registers
C. 3,300,000 bytes in total, of which 1,900,000 are saved registers
D. 4,300,000 bytes in total, of which 1,900,000 are saved registers

### 6. What one preemption writes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Field-update analysis

The kernel of a smart-grid substation controller keeps these groups in every control block, with the moments they are written.

| Group | Written when |
|---|---|
| Identity | Once, at creation |
| State and queue links | At every transition |
| Saved registers | Every time the process stops running |
| Memory management | At creation and when the memory map changes |
| Open files | On every `open` and `close` |
| Accounting | On every timer tick |

A running process P is preempted by a timer tick and moved to the ready queue. Which groups in P's block are written during this single event?

A. Open files, memory management and accounting
B. Identity, saved registers and state and queue links
C. Saved registers, state and queue links, and accounting
D. Saved registers only

### 7. A disk block arrives

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Queue-movement tracing

A machine in an online-banking data centre has one disk wait queue and one ready queue. A disk completion wakes the processes waiting for that particular block.

| Queue | Contents |
|---|---|
| Ready queue | R1, R2 |
| Disk wait queue | P1 (waiting for block 7), P2 (waiting for block 7), P3 (waiting for block 9) |

Block 7 arrives. What is the state of the queues afterwards?

A. P1 and P2 join the ready queue, which is now 4 long; P3 stays on the disk queue
B. All of P1, P2 and P3 join the ready queue, which is now 5 long
C. Only P1 joins the ready queue, which is now 3 long
D. P1 and P2 are dispatched immediately, and the ready queue is unchanged

### 8. Which machine is waiting on its disk?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Queue-length diagnosis

A capacity planner at a streaming company collects figures from three machines, which report their queue lengths and CPU use over the same minute.

| Machine | Ready queue length | Disk wait queue length | CPU utilisation |
|---|---:|---:|---:|
| M1 | 14 | 0 | 99% |
| M2 | 0 | 30 | 8% |
| M3 | 2 | 1 | 40% |

Which diagnosis fits the figures?

A. All three are short of processor time, because every queue has a process in it
B. M2 is short of processor time, and M3 is waiting on storage
C. M1 is waiting on storage, and M2 is short of processor time
D. M1 is short of processor time, and M2 is waiting on storage

### 9. Where the first microsecond goes

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Switch-cost computation

A high-frequency trading firm measures one process switch on its machine and finds the following times.

| Stage | Kind | Time |
|---|---|---:|
| Enter the kernel | Direct | 0.1 µs |
| Save outgoing registers | Direct | 0.2 µs |
| Pick the next process | Direct | 0.3 µs |
| Load the new page table base | Direct | 0.1 µs |
| Restore registers | Direct | 0.2 µs |
| Return to user mode | Direct | 0.1 µs |
| Refill the TLB | Indirect | 2 µs |
| Refill the caches | Indirect | 5 µs |

The machine performs 5,000 process switches per second. What share of its time goes to switching?

A. 4.0%
B. 8.0%
C. 0.5%
D. 3.5%

### 10. Switches between threads and between processes

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Mixed-switch computation

The kernel of a multiplayer-game server performs 10,000 switches per second. Of these, 60% are between threads of the same process and 40% are between different processes. A thread switch skips changing the address space.

| Kind of switch | Direct cost | Indirect cost |
|---|---:|---:|
| Between processes | 1 µs | 7 µs |
| Between threads of one process | 1 µs | 1 µs |

What share of the machine's time is spent switching?

A. 5.6%
B. 1.0%
C. 4.4%
D. 8.0%

### 11. Chooser, mover and gatekeeper

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Role classification

Four things happen on different machines in a mixed data centre.

| # | What happens |
|---:|---|
| 1 | A cluster admits only eight jobs at a time and queues the rest |
| 2 | A phone writes a background app's memory out to flash to free RAM |
| 3 | The kernel chooses which of six ready processes gets the next 4 ms |
| 4 | Kernel code loads the chosen process's page table base and registers |

Which scheduler, or the dispatcher, does each of the four situations describe?

A. 1 long-term scheduler, 2 dispatcher, 3 medium-term scheduler, 4 short-term scheduler
B. 1 short-term scheduler, 2 long-term scheduler, 3 dispatcher, 4 medium-term scheduler
C. 1 medium-term scheduler, 2 long-term scheduler, 3 short-term scheduler, 4 dispatcher
D. 1 long-term scheduler, 2 medium-term scheduler, 3 short-term scheduler, 4 dispatcher

### 12. The part of the delay nobody is working on

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Dispatch-latency comparison

A vendor of industrial-robot controllers compares two kernels. Their worst-case dispatch latencies are broken down below.

| Component | Kernel 1 | Kernel 2 |
|---|---:|---:|
| Interrupt delivered after masking | 100 µs | 100 µs |
| Interrupt handler runs | 30 µs | 30 µs |
| Non-preemptible kernel section | 900 µs | 60 µs |
| Scheduler chooses | 6 µs | 6 µs |
| Dispatcher hands over | 3 µs | 3 µs |
| Cache warm-up | 20 µs | 20 µs |

What share of Kernel 1's worst case is the scheduler plus the dispatcher, and by what factor is Kernel 2's worst case shorter?

A. About 9%, and about 1.2 times
B. Under 1%, and about 4.8 times
C. About 15%, and about 4.8 times
D. Under 1%, and about 15 times

### 13. One file position, two readers

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Inheritance reasoning

An invoice-processing parent opens a 100-byte file, then calls `fork`. The child and parent then read in this order, each asking for 40 bytes.

| Order | Process | Request |
|---:|---|---|
| 1 | Child | read 40 bytes |
| 2 | Parent | read 40 bytes |
| 3 | Child | read 40 bytes |
| 4 | Parent | read 40 bytes |

The descriptor numbers are separate in the two processes, but they point at the same open file record.

How many bytes does each of the four reads return, in order?

A. 40, 40, 20, 0
B. 40, 40, 20, 20
C. 40, 40, 40, 40
D. 40, 40, 40, 20

### 14. Four processes, one variable called i

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork-in-a-loop analysis

The loop below runs in the parent process of a chat server. Every `fork` succeeds.

```c
int i;
for (i = 0; i < 3; i++) {
    if (fork() == 0)
        break;
}
printf("i = %d\n", i);
```

How many lines are printed, and what values of `i` appear?

A. Four lines, all showing `i = 3`, because `i` is shared
B. Three lines, because only the children print
C. Eight lines, because every process forks on every iteration
D. Four lines: `i = 0`, `i = 1`, `i = 2` and `i = 3`, once each

### 15. What survives the replacement

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exec inheritance analysis

A process in a CCTV recording service calls `exec` successfully. Before the call it had these eight properties.

| # | Property before `exec` |
|---:|---|
| 1 | Its process id |
| 2 | Its parent's id |
| 3 | The contents of its heap |
| 4 | An open file descriptor not marked close-on-exec |
| 5 | A custom handler function for `SIGINT` |
| 6 | `SIGPIPE` set to be ignored |
| 7 | Its current working directory |
| 8 | A global variable holding 42 |

Which properties survive unchanged?

A. 1, 2, 6, 7 and 8
B. 1, 2, 4, 6 and 7
C. 1, 2, 3, 4 and 8
D. 1, 2, 4, 5 and 7

### 16. Redirection in the gap

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork-and-exec design

On a log-analysis server, a shell runs `wc words.txt > out`. It must make `wc` write to `out` without changing the `wc` program. The kernel keeps each process's descriptor table, and `exec` leaves descriptors that are not marked close-on-exec untouched.

Where can the shell attach `out` to descriptor 1 so that `wc` writes there?

A. Only in the parent, after the child has started, because a process cannot change its own descriptors
B. Inside `wc`, after `exec`, because `exec` closes descriptors 0 to 2
C. Nowhere, because `exec` throws away the descriptor table
D. In the child, after `fork` and before `exec`

### 17. Twelve bytes and four endings

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Termination analysis

A program on a point-of-sale terminal calls `printf("hello world!")` with no newline, so the 12 bytes sit in the C library's buffer because standard output goes to a file. It then ends in one of four ways.

| Ending | How |
|---|---|
| E1 | `main` returns normally |
| E2 | The program calls `exit(1)` |
| E3 | The program calls `_exit(0)` |
| E4 | Another process sends `SIGKILL` |

How many endings leave the 12 bytes in the file?

A. All four
B. Two: E1 and E2
C. Three: E1, E2 and E3
D. One: E1 only

### 18. Collecting three children in the order they finish

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Wait ordering

A batch-job parent in a payroll system forks three children and then calls `wait` three times. Each child sleeps and then exits.

| Child | Sleeps for | Exit code |
|---|---:|---:|
| A | 3 s | 5 |
| B | 1 s | 7 |
| C | 2 s | 9 |

In what order does the parent receive the exit codes, and when does the third `wait` return?

A. 5, 7, 9, at about 3 s
B. 5, 7, 9, at about 6 s
C. 7, 9, 5, at about 3 s
D. 7, 9, 5, at about 6 s

### 19. Two rows in a process listing

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Zombie and orphan classification

A server process 800 in a ticketing backend is blocked waiting for requests. A process listing shows three processes related to it.

| PID | PPID | STAT | Notes |
|---:|---:|---|---|
| 801 | 800 | Z | Shown as `<defunct>` |
| 802 | 1 | S | Created by 800, which then exited |
| 803 | 800 | S | Waiting for input |

How should processes 801, 802 and 803 each be described?

A. 801 is an orphan; 802 is a zombie; 803 is a zombie, because all three are children of 800
B. 801 is a zombie that its parent must collect; 802 is a running orphan adopted by process 1; 803 is neither
C. 801 is a zombie that `kill -9` will remove; 802 is an orphan that must be restarted; 803 is neither
D. 801 is a running orphan; 802 is a zombie waiting for process 1; 803 is neither

### 20. The container that slowly fills

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Zombie-exhaustion estimate

A container hosting a photo-printing service runs, as its first program, an application written to run alone; it is process 1 inside the container. It never calls `wait` and does not adopt children on purpose. Each hour, 120 orphaned helper processes are re-parented to it and then exit. The container's process limit is 4,096 and 96 are already in use.

| Fact | Value |
|---|---:|
| Process limit | 4,096 |
| Already used | 96 |
| Orphans exiting each hour | 120 |

When does the container run out of process slots, and what is the standard remedy?

A. After about 33 hours; make process 1 a small init that adopts orphans and calls `wait`
B. Never, because the host's process 1 collects the container's zombies
C. After about 33 hours; give the container more memory, since zombies consume it
D. After about 3.3 hours; make process 1 a small init that adopts orphans and calls `wait`

---

## Instructor Key

### 1. C

The programs are the files on disk: `grep`, `cat` and `wc`, which is three. The processes are the running instances. `grep` is run twice, giving two processes from one program, and the pipeline adds `cat` and `wc`, so there are four. Option D counts one process per program, which merges the two `grep` runs. Option B counts `grep` as two programs, which confuses the file with each launch of it. Option A counts the shell, which the question excludes.

### 2. A

Making a process and loading a program are two separate requests, so the shell's request R comes first, then the kernel numbers the new record (Q). The child then asks for the program (T), and only then is the old image replaced (P) and the program counter set (U), before the process is made runnable (S). Option C numbers a process before anyone asked for one. Option D throws memory away before the program was requested, and Option B sets a start address in an address space that has not been built yet.

### 3. B

A blocked process whose event has happened becomes ready and must be scheduled again, so blocked to running does not exist. Ready to blocked is also impossible, because blocking means executing an instruction that cannot finish, and a ready process is not executing at all. Change 5, running to ready, is an ordinary preemption. Option D spots the famous missing arrow and misses the second. Option C wrongly rejects a preemption, and Option A makes the same mistake about change 5.

### 4. C

A core can run only one process at a time, so at most four of the six are executing, and the rest are queued. The single letter `R` merges running and ready, so the listing cannot tell them apart. Option B reads the letter literally, which no machine with four cores can satisfy. Option A treats waiting for a core as sleeping, but sleeping is a blocked condition and these processes could run if given a core. Option D ignores that someone must be on the cores.

### 5. D

The record is 8 + 4 + 4 + 16 + 76 + 64 = 172 bytes. For 25,000 processes that is 25,000 × 172 = 4,300,000 bytes. The saved registers account for 25,000 × 76 = 1,900,000 of them, about 44%, which is why a switch is dominated by moving register state. Option B uses the file table's 64 bytes, the next biggest group, instead of the registers. Option A swaps the two answers. Option C drops 40 bytes from every record.

### 6. C

The tick updates accounting. The preemption stops P, so its registers are saved, and moves it from running to ready, so its state and queue links change. Identity was written once at creation, the open file table changes only on `open` and `close`, and the memory map is unchanged by a preemption, so those groups are not touched. Option B rewrites identity. Option A lists groups that this event does not change, apart from accounting. Option D sees the registers and forgets that the transition itself is a write.

### 7. A

A wait queue is tied to an event, so only the waiters for block 7 are woken, and P3 is waiting for something that has not happened. A woken process joins the ready queue and does not run at once, so the ready queue grows from 2 to 4. Option B wakes a process whose block has not arrived. Option C wakes only one waiter although the event satisfies two. Option D skips the ready queue, the same absent blocked-to-running arrow.

### 8. D

A long ready queue with the processor nearly saturated means there is more runnable work than cores, which is M1. A long wait queue with the processor almost idle means processes are asleep on a device, which is M2. M3 is a lightly loaded machine. Option C reverses the two. Option B gives M2 a processor shortage although its ready queue is empty. Option A treats any non-empty queue as saturation, but a short queue is normal.

### 9. A

The direct stages add up to 1.0 µs and the indirect ones to 7 µs, so each switch costs 8 µs, and 5,000 × 8 µs = 40 ms per second, which is 4.0%. Option C counts only the direct stages, which are the only ones the processor can count. Option D counts only the indirect ones. Option B doubles the cost of each switch. The larger cost is the one nothing reports, which is why the counted switches understate the true loss.

### 10. C

There are 6,000 thread switches at 2 µs, which is 12 ms, and 4,000 process switches at 8 µs, which is 32 ms. The total is 44 ms per second, or 4.4%. Option D treats every switch as a process switch and ignores the saving. Option A swaps the proportions, charging 60% of the switches at the process rate. Option B counts direct costs only.

### 11. D

Admission is the long-term scheduler's job, which sets the degree of multiprogramming. Moving a whole process out of memory under pressure is the medium-term scheduler. Choosing among ready processes is the short-term scheduler, and the code that actually carries out the handover is the dispatcher. Policy names the winner and mechanism moves it. Option A confuses the chooser with the mover, and Option B swaps the three schedulers' time scales.

### 12. B

Kernel 1's worst case is 100 + 30 + 900 + 6 + 3 + 20 = 1,059 µs and Kernel 2's is 219 µs. The scheduler and dispatcher contribute 9 µs, which is 0.85% of the first total, so improving them is nearly worthless. The ratio is 1,059 / 219, about 4.8. Option C puts a large share on the scheduling code. Option D and Option A each mis-state one of the two figures. The deadline is lost in the section the kernel will not leave.

### 13. A

The read position lives in the kernel's open file record, not in the descriptor, so the two processes share it. The reads consume bytes 0 to 39, 40 to 79, then only 80 to 99, and the fourth finds the end of the file. Option C assumes each process has its own position, which would let every read succeed. Option D and Option B miscount the end of file. The copying of descriptors is a copy of the number, not of the file's position.

### 14. D

A child leaves the loop at the iteration that created it, so the three children hold 0, 1 and 2, while the parent runs the loop to completion and holds 3. The variable is copied at the fork, not shared, so each process keeps its own. The `break` is what stops the doubling that an unconditional `fork` would cause. Option C forgets the `break`. Option B leaves out the parent, which also reaches the print. Option A treats the variable as shared.

### 15. B

The process keeps its identity, its descriptors that are not marked close-on-exec, and decisions such as ignoring a signal or its working directory. Everything that described the old program is replaced: the heap, the globals, and a handler, which is an address in code that no longer exists, so it reverts to the default action. Option D lets the handler survive. Option C keeps memory that was thrown away. Option A also keeps memory and drops the open file.

### 16. D

The gap between `fork` and `exec` lets the child change its own descriptor table, and the table survives `exec`, so `wc` starts with descriptor 1 already pointing at `out`. This is why making a process and loading a program are separate calls. Option B makes the unchanged program do the work. Option A would let the parent edit the child's table, which it does not own. Option C confuses the program's memory, which is replaced, with the kernel's descriptors, which are not.

### 17. B

Returning from `main` and calling `exit` both run the library's cleanup, which flushes the buffer. `_exit` goes straight to the kernel and skips it, and a signal that cannot be caught gives the program no chance to run anything. So only E1 and E2 deliver the text. Option C lets `_exit` flush. Option D credits only the plain return, and Option A forgets that a killed process loses its buffer. The kernel closes the file either way, but it cannot write what is still in user memory.

### 18. C

`wait` returns for whichever child finishes first, so the codes arrive in the order the children end: B at 1 s, C at 2 s and A at 3 s. The sleeps overlap rather than add, so everything is finished at about 3 seconds. Option A reports fork order. Option D gets the order right but adds the sleeps one after another, and Option B makes both errors.

### 19. B

A zombie has finished and is shown as `Z`, awaiting its parent's `wait`. An orphan is still running, and the kernel has already given it a new parent, so its PPID is now 1. Process 803 is an ordinary child of a living parent. Option A calls two of the processes zombies and ignores the state letters. Option C offers `kill -9` for a process that is already dead and cannot be killed. Option D swaps the definitions.

### 20. A

There are 4,096 − 96 = 4,000 free slots, and at 120 per hour they last about 33 hours. The remedy is a tiny init as process 1 whose only job is to adopt orphans and `wait` for them, which is why container tools can insert one. Option C fixes the wrong resource, because a zombie holds a slot and an id, not memory. Option B assumes the host collects what belongs to a separate process tree. Option D has the right remedy and the wrong time.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Program-versus-process counting | 1 |
| Sequence reconstruction | 2 |
| Transition validation | 3 |
| State-letter interpretation | 4 |
| Structure-size computation | 5 |
| Field-update analysis | 6 |
| Queue-movement tracing | 7 |
| Queue-length diagnosis | 8 |
| Switch-cost computation | 9 |
| Mixed-switch computation | 10 |
| Role classification | 11 |
| Dispatch-latency comparison | 12 |
| Inheritance reasoning | 13 |
| Fork-in-a-loop analysis | 14 |
| Exec inheritance analysis | 15 |
| Fork-and-exec design | 16 |
| Termination analysis | 17 |
| Wait ordering | 18 |
| Zombie and orphan classification | 19 |
| Zombie-exhaustion estimate | 20 |

## Unit 3 Topic Coverage

| Unit 3 topic | Questions |
|---|---|
| 1 The Process Abstraction | 1, 2 |
| 2 Process States and State Transitions | 3, 4 |
| 3 The Process Control Block | 5, 6 |
| 4 Scheduling Queues and Process Management | 7, 8 |
| 5 Context Switching | 6, 9, 10 |
| 6 Schedulers, Dispatchers and Context Switching | 10, 11, 12 |
| 7 Process Creation with fork | 13, 14, 16 |
| 8 Program Replacement with exec | 2, 15, 16 |
| 9 Process Termination and wait | 17, 18 |
| 10 Orphan and Zombie Processes | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 2 questions
- Intermediate: 14 questions
- Advanced: 4 questions
- Correct option A: 5 questions (2, 7, 9, 13, 20)
- Correct option B: 5 questions (3, 12, 15, 17, 19)
- Correct option C: 5 questions (1, 4, 6, 10, 18)
- Correct option D: 5 questions (5, 8, 11, 14, 16)
- Longest consecutive run of one correct letter: 1
