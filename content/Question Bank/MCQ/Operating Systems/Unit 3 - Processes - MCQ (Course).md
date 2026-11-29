# Operating Systems 3: Processes — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 10 Unit 3 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. One app, two windows

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Program versus process

A video-calling app is installed on a laptop as a single file on the disk. The user opens it twice to join two different meetings at the same time.

How many programs and how many processes are there?

A. One program and one process
B. Two programs and two processes
C. One program and two processes
D. Two programs and one process

### 2. The download that is waiting

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** State identification

A file-sync process asks the disk to read a large file and cannot continue until the data arrives. Meanwhile the CPU is running other processes.

In which state is the file-sync process?

A. Blocked, because it is waiting for an event
B. Ready, because it is able to use the CPU right now
C. Terminated, because it has stopped for now
D. Running, because it asked for the disk

### 3. The record the OS keeps

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-concept
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

The operating system keeps a small record for every process, called the process control block, or PCB. A new engineer asks what is stored in it.

Which items does the process control block hold?

A. The full text of every file the process opened
B. The process ID, its state and its saved registers
C. The price list of the programs that are installed
D. The user's passwords and email messages

### 4. Which line is the process standing in?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Queue identification

A kiosk process is waiting for the printer to finish. Another process is ready and only needs a turn on the CPU.

Where does each process wait?

A. The kiosk process is in the printer's wait queue, and the other is in the ready queue
B. The kiosk process is in the ready queue, and the other is in the printer's wait queue
C. Both processes are in the printer's wait queue
D. Both processes are in the ready queue

### 5. What a context switch saves

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A server is running process A when the kernel decides to run process B. Before B starts, the kernel must make sure A can later carry on exactly where it stopped.

What does the kernel save for A?

A. A picture of the screen as the user last saw it
B. A's registers and program counter, kept in A's PCB
C. A note to delete A so that B gets more space
D. A's whole program file, copied to another folder first

### 6. The chooser and the mover

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** process-scheduling
**Is Curriculum Based:** Yes
**Assessment type:** Role identification

In an operating system, one part decides which ready process should run next, and another part actually hands the CPU to that process by loading its saved state.

Which name belongs to the part that chooses the next process, and which to the part that hands over the CPU?

A. The scheduler does both jobs, and the dispatcher only measures time
B. The dispatcher chooses, and the scheduler carries out the handover
C. The dispatcher does both jobs, and the scheduler only measures time
D. The scheduler chooses, and the dispatcher carries out the handover

### 7. Who gets which number from fork?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Fork return values

A web server calls `fork()` once to create a helper process. The call returns in both the original process and the new one.

What does `fork()` return in each?

A. 0 in the parent, and the new process's ID in the child
B. -1 in the parent, and 0 in the child
C. The new process's ID in the parent, and 0 in the child
D. The new process's ID in both

### 8. A new program in the same process

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exec behaviour

A program prints `start`, then calls `execl("/bin/ls", "ls", NULL)`, and has a line `printf("done\n");` after it. The `exec` call succeeds.

What happens to the line that prints `done` after the `exec` call succeeds, and why?

A. It runs after `ls` finishes, because `exec` returns to the old program
B. It runs first, before `ls` is started
C. It runs at the same time as `ls`, in the same process
D. It never runs, because a successful `exec` replaces the program

### 9. Reading how a child ended

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Exit status

A parent process starts a child. The child ends by calling `exit(3)`. The parent calls `wait` and then uses `WIFEXITED` and `WEXITSTATUS` to read the result.

What does the parent learn?

A. The child failed, and 3 is a count of its errors
B. The child is still running, and 3 is its process ID
C. The child ended normally, and its exit code was 3
D. The child was killed by a signal numbered 3

### 10. Dead but still on the list

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Processes
**Subtopic:** operations-on-processes
**Is Curriculum Based:** Yes
**Assessment type:** Zombie identification

A server starts a child to handle a job. The child finishes and exits, but the parent never calls `wait`. A process listing shows the child with the state letter `Z`.

What state is the child process in, and how can its entry be removed from the process list?

A. A zombie, and the parent must call `wait` to collect its exit status
B. An orphan, and it must be killed with `kill -9`
C. A running process, and it will finish by itself
D. A zombie, and it is removed by restarting the child's program

---

## Instructor Key

### 1. C

A program is the passive file on the disk, and each time it is launched the operating system creates a separate process. One file launched twice gives one program and two processes. Option B counts the file once per launch. Option A counts one process for two launches, and Option D combines both mistakes.

### 2. A

A process that cannot continue until an event happens, such as a disk read finishing, is blocked, also called waiting. It is not offered to the scheduler until the event occurs. Option D would mean it is on a core. Option B would mean it only needs a turn, and Option C would mean it has finished.

### 3. B

The PCB holds what the kernel needs to manage the process: who it is, what state it is in, and the registers to restore when it runs again. File contents and personal data are not stored in it. Option A confuses a file with the record of an open file. Option D and Option C have nothing to do with process management.

### 4. A

A process waiting for an event joins the wait queue for that event, and a process that needs only the CPU waits in the ready queue. Option D puts the blocked process where it could be scheduled. Option B swaps the two queues, and Option C puts a ready process in a queue where nothing would wake it.

### 5. B

To resume A later, the kernel must store the CPU state it was using, which is the registers and the program counter. They go into A's control block, and B's saved state is loaded in their place. Option D describes copying a file. Option A concerns the display, and Option C would end A.

### 6. D

The scheduler applies the policy and names the next process. The dispatcher is the code that performs the switch, so policy and mechanism are separate pieces. Option B swaps the two names. Option A and Option C give one part both jobs, which hides the difference between choosing and doing.

### 7. C

After a successful `fork` there are two processes running the same code, and the return value tells them apart. The parent gets the child's ID so it can refer to it, and the child gets 0. Option A swaps the values. Option D gives both the same number, which would not tell them apart, and Option B uses -1, which is the value for failure.

### 8. D

A successful `exec` throws away the old program's memory, including the line that would print `done`. The process carries on, but as `ls`. The `printf` line runs only if `exec` fails. Option A imagines a return that does not happen. Option B runs it before the call, and Option C treats `exec` like starting a second process.

### 9. C

`WIFEXITED` is true when the child ended by itself, and `WEXITSTATUS` returns the code it passed to `exit`, which is 3. A signal death would be reported by `WIFSIGNALED`. Option D reads the code as a signal number. Option B confuses it with the process ID, and Option A invents a meaning for the code.

### 10. A

A zombie has finished but its record stays until the parent reads the exit status. Only the parent's `wait` clears it, since `kill -9` cannot affect a process that is already dead. Option B confuses it with an orphan, which is still running. Option C says it is still running, and Option D proposes a restart that does not clear the record.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Program versus process | 1 |
| State identification | 2 |
| Concept recognition | 3, 5 |
| Queue identification | 4 |
| Role identification | 6 |
| Fork return values | 7 |
| Exec behaviour | 8 |
| Exit status | 9 |
| Zombie identification | 10 |

## Unit 3 Topic Coverage

| Unit 3 topic | Questions |
|---|---|
| 1 The Process Abstraction | 1 |
| 2 Process States and State Transitions | 2 |
| 3 The Process Control Block | 3 |
| 4 Scheduling Queues and Process Management | 4 |
| 5 Context Switching | 5 |
| 6 Schedulers, Dispatchers and Context Switching | 6 |
| 7 Process Creation with fork | 7 |
| 8 Program Replacement with exec | 8 |
| 9 Process Termination and wait | 9 |
| 10 Orphan and Zombie Processes | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 8 questions
- Intermediate: 2 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
