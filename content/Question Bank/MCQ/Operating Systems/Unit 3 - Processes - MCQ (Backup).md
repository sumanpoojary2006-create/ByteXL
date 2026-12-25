# Operating Systems 3: Processes — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Processes
- **Chapter:** Unit 3
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 10 Unit 3 topics (The Process Abstraction; Process States; The Process Control Block; Scheduling Queues; Context Switching; Schedulers and Dispatchers; fork; exec; Termination and wait; Orphans and Zombies)
- **Taxonomy:** Subject `tactical`, topic `processes-and-scheduling`, subtopics `process-concept`, `process-scheduling` and `operations-on-processes` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 3 material only. Scheduling algorithms, threads, inter-process communication, synchronisation and deadlock are excluded.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 10 Unit 3 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Three tabs, one browser

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Program versus process

A browser program is installed once on a laptop. The user opens three separate browser windows, and each window runs as its own process.

How many programs and how many processes are running?

A. Three programs and three processes
B. One program and one process
C. One program and three processes
D. Three programs and one process

### 2. Two copies, two separate numbers

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Process isolation

Two processes run the same inventory program. In process P the variable `stock` is 10. In process Q the variable `stock` is 40. Process P now sets `stock` to 99.

What is `stock` in process Q?

A. Still 40, because every process has its own memory
B. 0, because the value is cleared when sharing ends
C. 10, because it is reset to its first value
D. 99, because both processes run the same code

### 3. After the disk finishes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** State transitions

A process has been blocked while waiting for a disk read. The disk now finishes and the data is ready. The CPU is busy running another process.

What state does the waiting process move to?

A. New, because the data has just arrived from the disk
B. Ready, because it must wait for a turn on the CPU
C. Running, because the event it was waiting for has happened
D. Terminated, because the read is now complete

### 4. Which move is impossible?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Transition validation

A process moves between states as shown below.

| Change | From | To |
|---:|---|---|
| 1 | New | Ready |
| 2 | Ready | Running |
| 3 | Running | Blocked |
| 4 | Blocked | Running |

Which change cannot happen in the standard five-state model?

A. Change 4, because a blocked process must become ready first
B. Change 1, because a new process must start running at once
C. Change 3, because a running process can never wait
D. Change 2, because the scheduler never picks ready processes

### 5. What the OS writes in the PCB

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** PCB contents

A kernel keeps a process control block (PCB) for every process. A support engineer lists four things and asks which one the PCB does NOT hold.

Which one is not stored in the PCB?

A. The saved registers of the process
B. The process ID that identifies the process
C. The state of the process, such as ready
D. The text of the document the user is typing

### 6. Why the registers go in the PCB

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Saved state

When a process is not running, the kernel must remember where it stopped. A senior engineer says the saved registers in the PCB are what make resuming possible.

What would go wrong if the saved registers were lost?

A. The process could not be resumed correctly and would have to be ended
B. The process would run faster afterwards
C. The process would restart from the beginning with all its data
D. Nothing, because the registers can be rebuilt from the disk

### 7. Who is first in line?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Ready-queue order

A kernel keeps ready processes in first-in first-out order. The ready queue holds A, B and C, with A at the front. Process A is chosen to run, and then its time runs out so it goes back to the ready queue.

What is the ready queue now, from front to back?

A. B, A, C
B. A, B, C
C. C, B, A
D. B, C, A

### 8. The keyboard wait

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Queue identification

A text-editor process asks to read from the keyboard and no key has been pressed yet. A background backup process is ready to run.

In which queue does each of the two processes wait?

A. The editor is in the ready queue, and the backup is in the keyboard's wait queue
B. Both processes are in the keyboard's wait queue
C. The editor is in the keyboard's wait queue, and the backup is in the ready queue
D. Both processes are in the ready queue

### 9. Too many switches

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Overhead reasoning

A system administrator notices that a server spends a lot of its time switching between processes and little time doing useful work.

What is the most likely reason the server spends most of its time switching and little on useful work?

A. The processes are using too little memory overall
B. The CPU is too fast to run the programs properly at all
C. Context switching always makes programs finish sooner
D. Switches take time and do no useful work, and there are many

### 10. How much time goes on switching?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Overhead calculation

A kernel performs 1,000 context switches per second, and each switch takes 5 µs (5 millionths of a second).

What share of every second is spent on switching?

A. 5%
B. 0.5%
C. 50%
D. 0.05%

### 11. Which scheduler admits jobs?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Scheduler roles

An operating system has three kinds of scheduler. The long-term scheduler decides which jobs are allowed into the system. The medium-term scheduler swaps whole processes out of memory. The short-term scheduler picks which ready process gets the CPU now.

A batch system refuses to admit a new job because it already has too many. Which scheduler decided to refuse admission to the new job?

A. The long-term scheduler
B. The dispatcher
C. The short-term scheduler
D. The medium-term scheduler

### 12. The gap before the first instruction

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Dispatch latency

A process is woken by an event, and the kernel decides it should run. There is a short delay before its first instruction executes. A engineer calls this the dispatch latency.

What is the dispatch latency?

A. The total time the process needs to finish its work
B. The time from the decision to run it to its first instruction
C. The time a process spends blocked waiting on a slow device
D. The time taken to start the whole computer

### 13. Two forks in a row

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork counting

A program calls `fork()` and then calls `fork()` again, with no checks. After both calls, every process continues to the end of the program.

How many processes are running in total, counting the original?

A. 3
B. 2
C. 4
D. 6

### 14. Telling parent and child apart

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork return values

A program writes: `pid = fork(); if (pid == 0) { print "child" } else { print "parent" }`. The call succeeds.

Which process prints `child`?

A. The original process, because it called `fork`
B. The new process, because `fork` returns 0 there
C. Neither process, because `fork` returns -1
D. Both processes, because they run the same code

### 15. Same process number, new program

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exec behaviour

A process with ID 800 successfully calls `exec` to run a different program.

What is its process ID afterwards?

A. The ID of the parent process that called `exec`
B. 0, because `exec` resets the process ID to zero
C. A new number, because a new program needs a new process ID
D. Still 800, because `exec` changes the program, not the process

### 16. Why a shell uses fork and then exec

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork and exec design

When you type a command such as `ls`, the shell creates a new process with `fork`, and in that new process it calls `exec` to load `ls`.

Why does the shell not simply call `exec` itself?

A. Because `exec` would replace the shell itself, and the shell would be gone
B. Because `fork` is faster than `exec` at running most programs
C. Because `exec` can only run commands that are built into the shell itself
D. Because the shell can only ever run one program in its whole life

### 17. What does exit code 0 mean?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exit status

A nightly backup program finishes and returns 0 to the operating system. Another program in the same job returns 1.

By convention, what do exit codes 0 and 1 mean?

A. Both codes mean that the process was killed by something
B. 0 means failure, and any non-zero code means success of some kind
C. 0 means success, and a non-zero code means failure
D. 0 means the process is still running at the moment

### 18. Collecting a finished child

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Wait behaviour

A parent process starts a child that takes about 5 seconds. The parent then calls `wait()` straight away.

What does `wait()` do to the parent while the child runs, and what does it return afterwards?

A. It starts another child process for the parent to run
B. It pauses the parent until the child ends, then returns the status
C. It returns at once, and the child's status is lost for good
D. It ends the child process immediately, without waiting

### 19. The child whose parent left

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Orphan identification

A parent process exits while its child is still running and doing useful work. The child is now an orphan.

What does the kernel do with the orphan?

A. It leaves the child with no parent at all, for ever
B. It turns the running child into a zombie straight away
C. It gives the child a new parent, such as process 1
D. It ends the child at once, because its parent has gone

### 20. Zombie or orphan?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Zombie and orphan comparison

A process listing shows two child processes.

| PID | State | Parent |
|---:|---|---|
| 501 | Z (defunct) | A server that is still running |
| 502 | S (sleeping) | Process 1, after the original parent exited |

How should processes 501 and 502 each be described?

A. Both of them are zombies, as shown
B. Both of them are orphans, as shown
C. 501 is an orphan, and 502 is a zombie too
D. 501 is a zombie; 502 is a running orphan

---

## Instructor Key

### 1. C

The program is the single file on disk. Each launch gives its own process, so three windows mean three processes. Option A counts a program for each launch, and Option B counts one process for all of them. Option D makes both mistakes.

### 2. A

Each process has its own address space, so changing a variable in one cannot change the other, even if both run the same program. Option D wrongly shares the data because the code is shared. Option C and Option B invent resets that the kernel does not do.

### 3. B

When the event happens, a blocked process becomes ready, and it still has to be chosen by the scheduler. There is no direct move from blocked to running. Option C uses that missing arrow. Option D ends the process, and Option A describes a state that only applies at creation.

### 4. A

Blocked to running does not exist. After the event, the process joins the ready queue and is chosen like any other. The other three moves are normal. Option B and Option D describe moves that do happen, and Option C wrongly denies that a running process can ask for something that is unavailable.

### 5. D

The PCB holds management information about the process: its identity, state, saved registers, memory details and open files. The content a user is typing lives in the process's memory and files, and not in the control block. The other three are all PCB fields.

### 6. A

The registers and program counter record exactly where the process was. Without them the kernel has no way to continue it from the right place, so the process cannot be resumed. Option B has no basis. Option C would need the data to be saved elsewhere, and Option D is not possible, since the disk holds no copy of live register values.

### 7. D

A left the front when it was chosen, which leaves B, C. When its turn ends, A joins the back of the queue, so the order is B, C, A. Option B puts A back at the front. Option C reverses the queue, and Option A puts A in the middle.

### 8. C

A process waiting for an event is in that event's wait queue, which here is the keyboard. A process that only needs the CPU is in the ready queue. Option D would let the scheduler run an editor with nothing to read. Option A swaps them, and Option B puts the backup where no keystroke would wake it.

### 9. D

A context switch is pure overhead, since the CPU is saving and loading state and not running a program. Doing it too often wastes time. Option B is not a cause. Option A is unrelated, and Option C gets the effect backwards.

### 10. B

1,000 switches × 5 µs = 5,000 µs, which is 5 ms. Five milliseconds out of 1,000 ms is 0.5%. Option A reads 5 ms as 50 ms. Option D divides by 10,000 and not by 1,000, and Option C treats 5,000 µs as half a second.

### 11. A

Deciding how many processes are allowed to exist is the long-term scheduler's job, and it controls the degree of multiprogramming. Option C picks among processes that are already ready. Option D swaps processes out of memory, and Option B only carries out the handover.

### 12. B

Dispatch latency is the delay between the moment a process becomes the one that should run and the moment it actually starts executing. It matters for responsiveness. Option A describes a burst or turnaround time. Option C describes waiting for a device, and Option D describes booting.

### 13. C

The first `fork` makes 2 processes. Both of them then reach the second `fork`, and each makes a copy, so there are 4. Each plain `fork` doubles the number of processes. Option B counts only one `fork`. Option A adds one for the second call and forgets the copies made by the child, and Option D has no basis.

### 14. B

In the new process `fork` returns 0, so the test `pid == 0` is true. The original process receives a positive number, so it prints `parent`. Option A gets the roles reversed. Option D ignores the different return values, and Option C describes a failed `fork`.

### 15. D

`exec` replaces the code and memory of the running process, but it is still the same process, so it keeps its ID and its parent. A new ID would come from `fork`. Option C describes what `fork` does. Option B and Option A invent changes that do not occur.

### 16. A

`exec` replaces the calling process's program. If the shell called it directly, the shell would be gone as soon as the command started. Using `fork` first lets the shell stay alive while the child becomes the command. Option C reverses what `exec` can run. Option B compares speeds, which is not the reason, and Option D is untrue.

### 17. C

By convention an exit code of 0 means the program succeeded, and other values report different kinds of failure. Option B reverses the convention. Option D confuses the exit code with the process state, and Option A describes a signal and not an exit code.

### 18. B

`wait` blocks the parent until a child finishes and then hands back how that child ended. This also lets the kernel drop the child's record. Option C describes a call that does not block. Option D would be a kill, and Option A would be `fork`.

### 19. C

Every process needs a parent that can collect its status later, so the kernel re-parents orphans, traditionally to process 1. The orphan keeps running normally. Option D is not what happens. Option A would leave it with nobody to collect its status, and Option B describes a finished process and not a running one.

### 20. D

State Z means a process has finished and is waiting for its parent to read its status, which is a zombie. A process that is still alive but has lost its original parent is an orphan, and 502 now has process 1 as its parent. Option C swaps the labels. Option A and Option B apply one label to both.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Program versus process | 1 |
| Process isolation | 2 |
| State transitions | 3 |
| Transition validation | 4 |
| PCB contents | 5 |
| Saved state | 6 |
| Ready-queue order | 7 |
| Queue identification | 8 |
| Overhead reasoning | 9 |
| Overhead calculation | 10 |
| Scheduler roles | 11 |
| Dispatch latency | 12 |
| Fork counting | 13 |
| Fork return values | 14 |
| Exec behaviour | 15 |
| Fork and exec design | 16 |
| Exit status | 17 |
| Wait behaviour | 18 |
| Orphan identification | 19 |
| Zombie and orphan comparison | 20 |

## Unit 3 Topic Coverage

| Unit 3 topic | Questions |
|---|---|
| 1 The Process Abstraction | 1, 2 |
| 2 Process States and State Transitions | 3, 4 |
| 3 The Process Control Block | 5, 6 |
| 4 Scheduling Queues and Process Management | 7, 8 |
| 5 Context Switching | 9, 10 |
| 6 Schedulers, Dispatchers and Context Switching | 11, 12 |
| 7 Process Creation with fork | 13, 14, 16 |
| 8 Program Replacement with exec | 15, 16 |
| 9 Process Termination and wait | 17, 18 |
| 10 Orphan and Zombie Processes | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 15 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
