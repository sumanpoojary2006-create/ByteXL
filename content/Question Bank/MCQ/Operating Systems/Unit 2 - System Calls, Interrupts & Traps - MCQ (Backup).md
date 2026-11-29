# Operating Systems 2: System Calls, Interrupts & Traps — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** System Calls, Interrupts & Traps
- **Chapter:** Unit 2
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 5 Unit 2 topics (System Calls; How a System Call Actually Executes; Interrupts; Traps, Exceptions and Faults; Limited Direct Execution)
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`, subtopics `system-calls`, `types-of-system-calls` and `operating-systems-operations` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 2 material only. Scheduling policies, page replacement, address translation, synchronisation and deadlock are excluded.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 5 Unit 2 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Why the app cannot delete the file itself

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A document-sharing app wants to delete an old file from the disk. A new developer asks why the app cannot simply modify the disk directly instead of making a system call.

Why can the app not modify the disk directly?

A. The disk cannot be changed by any program, and not even by the kernel itself
B. System calls are always faster than direct disk access, so they are preferred
C. A program could damage other programs' files, so only the kernel may touch the disk
D. The kernel has no way of checking what a program asks it to do

### 2. Sorting calls into groups

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** types-of-system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Category matching

A systems engineer lists some Linux system calls and the group of services each belongs to.

Which service group does each of `fork`, `open` and `mmap` belong to?

A. `fork` is process control, `open` is file management, `mmap` is memory management
B. `fork` is communication, `open` is memory management, `mmap` is process control
C. `fork` is memory management, `open` is communication, `mmap` is file management
D. `fork` is file management, `open` is process control, `mmap` is communication

### 3. One big write or many tiny ones

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Cost reasoning

A logging program must save 4,096 bytes. Version A makes one `write` call of 4,096 bytes. Version B makes 4,096 separate `write` calls of 1 byte each.

How do version A and version B compare in speed, and why?

A. Version A is slower, because one big call blocks the whole kernel for a while
B. Version A is much faster, because every call has a fixed cost and it makes only one
C. Version B is faster, because very small writes are easier for the kernel to handle
D. They take the same time, because exactly the same number of bytes is written

### 4. Counting the real writes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Library buffering

A C program sends its output to a file, so the C library holds the output in a buffer. The program calls `printf` three times with short messages, and the library writes the buffer once when the program ends. The program also calls `write` directly one time.

How many `write` system calls reach the kernel?

A. 2
B. 4
C. 1
D. 3

### 5. Where the arguments go

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Register convention

On Linux x86-64 the system call number goes in `rax`. The first three arguments go in `rdi`, `rsi` and `rdx` in that order. A program calls `write(1, buffer, 20)`, which means file descriptor 1, a buffer address and a count of 20 bytes.

Which register holds the count of 20?

A. `rsi`
B. `rdi`
C. `rax`
D. `rdx`

### 6. The error number that stayed behind

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** errno reading

A program calls `open`, which fails and leaves `errno` set to 2. The next call, `read`, succeeds and returns 40 bytes. The program then prints `errno` and sees 2.

Why does `errno` still show 2 after the successful `read`?

A. A success does not reset `errno`, so the 2 is left over from the failed call
B. The `read` call failed with error 2, and it returned 40 by mistake
C. The kernel sets `errno` to 2 after every successful system call
D. The first `open` call is still running in the background and has not finished

### 7. A pointer that points into the kernel

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Argument validation

A program calls `read` and passes a buffer address that lies inside kernel memory. The kernel checks every address that arrives from user mode before using it.

How does the kernel respond to the pointer into its own memory?

A. The computer restarts
B. The kernel overwrites its own data with the file contents
C. The program is given permission to use kernel memory
D. The call fails with an error, and the kernel is not harmed

### 8. Calls that never enter the kernel

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Crossing count

A monitoring program makes 500 `clock_gettime` calls and 20 `write` calls. On this Linux system, `clock_gettime` is answered from a page that the kernel keeps updated, so it runs entirely in user mode.

How many times does the program enter the kernel for these calls?

A. 500
B. 0
C. 20
D. 520

### 9. Waiting by asking, or by being told

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Polling versus interrupts

A CPU in a thermostat controller can learn that a button was pressed in two ways. In the first, it checks the button every millisecond. In the second, the button sends an interrupt when it is pressed.

How do checking the button every millisecond and using an interrupt compare in CPU use?

A. The two ways use exactly the same amount of CPU time, so there is no difference
B. The first way is always better, because the CPU is never interrupted by anything
C. The interrupt way cannot work at all, because buttons are far too slow for it
D. Constant checking wastes CPU time, but an interrupt lets the CPU do other work meanwhile

### 10. The table that finds the right handler

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Vector table

When a hardware interrupt arrives, the CPU is told its number, for example 33 for the keyboard. The kernel keeps a table that maps each interrupt number to the code that should handle it.

What does the kernel use the table that maps interrupt numbers to handlers for?

A. To store the files that the keyboard has produced
B. To find the right handler for each interrupt number
C. To decide which program is allowed to use the keyboard
D. To count how many keys have been pressed

### 11. Why a handler must be quick

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Handler design

A network card raises an interrupt for every packet. The kernel splits the work: a short top half collects the packet and a longer bottom half does the processing later.

Why does the kernel split the network card's work into a short top half and a longer bottom half?

A. So that the handler is quick and nothing else waits
B. So that the card can switch itself off between packets
C. So that the packets are processed in a random order
D. So that the CPU never has to handle the packet at all

### 12. Counting the ticks

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Timer calculation

A kernel's hardware timer fires every 4 ms. The kernel uses each tick to update the clock and to decide whether to switch to another process.

How many timer ticks occur in 2 seconds?

A. 50
B. 500
C. 5,000
D. 8

### 13. Matching three kinds of events

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Classification

Three events happen on a machine.

| Event | What happened |
|---|---|
| E1 | The debugger planted a breakpoint, and the program reached it |
| E2 | The program touched a page that is valid but not loaded yet |
| E3 | The hardware detected a serious internal failure |

A trap is a deliberate event after which the program continues with the next instruction. A fault may be fixed so the instruction is retried. An abort has no way back.

How should E1, E2 and E3 each be classified?

A. E1 is an abort, E2 is a fault, E3 is a trap
B. E1 is a fault, E2 is a trap, E3 is an abort
C. E1 is a trap, E2 is a fault, E3 is an abort
D. E1 is a trap, E2 is an abort, E3 is a fault

### 14. What a segmentation fault really is

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A C program writes through a pointer that holds the address 0. The program is ended with the message 'Segmentation fault'.

What actually happened inside the system when the program wrote through address 0 and was ended with 'Segmentation fault'?

A. The kernel ran out of memory and chose this one program to end first
B. A page fault with nothing mapped at that address, so the kernel ended the program
C. The timer interrupt ended the program for taking far too long
D. The program made an illegal system call that the kernel refused to run

### 15. Retry or move on?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Saved program counter

A load instruction at address 0x100 causes a page fault. The kernel loads the missing page and returns to the program.

Which instruction does the program run next?

A. No more instructions, because the program is ended
B. The very first instruction of the whole program
C. The instruction after it, at the next address in memory
D. The same load instruction at 0x100, which now works

### 16. Same event, two different endings

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Fault outcome

A program causes two page faults.

| Fault | Address touched | What the kernel knows about the address |
|---|---|---|
| F1 | 0x601000 | Inside the program's heap, not yet allocated |
| F2 | 0x0 | Not mapped at all |

How does the kernel treat each fault?

A. F1 is repaired and the program continues; F2 ends the program
B. Both are repaired and the program carries on as if nothing happened
C. F1 ends the program; F2 is repaired and it continues
D. Both faults end the program at once, because both addresses are bad

### 17. Why the OS cannot just trust programs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A company runs many programs on one server. A designer proposes letting each program run on the CPU for as long as it likes, with no limits, to make everything faster.

What is the main problem with letting each program run on the CPU for as long as it likes?

A. The programs would not be able to use any memory at all
B. The programs would all run slower because of the extra freedom they get
C. The operating system would lose control of the machine and could not protect it
D. The CPU would refuse to run more than one program at any time

### 18. Who sets up the trap table?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Boot-time setup

When a kernel boots, it sets up a trap table that tells the hardware where to go for a system call, a timer interrupt or a page fault.

Why is setting up this table a privileged operation that only the kernel may do?

A. Because the table is stored on the disk of the computer
B. If programs could change it, they could take over the machine
C. Because the table is far too big for programs to understand
D. Because programs never trigger any events at all

### 19. Which needs a timer?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Cooperative versus preemptive

An operating system can share the CPU in two ways. In the first, a program keeps the CPU until it chooses to give it up. In the second, the kernel takes the CPU back when a time limit expires.

Which way needs a hardware timer?

A. Both ways need a timer in the same manner
B. Neither way needs a timer
C. The second way, where the kernel takes the CPU back
D. The first way, where programs give it up themselves

### 20. Four ticks, two switches

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Timeline reading

A timer ticks at 4, 8, 12 and 16 ms. Process A is running at the start. At each tick the kernel makes a decision.

| Tick at | Decision |
|---:|---|
| 4 ms | keep running A |
| 8 ms | switch to B |
| 12 ms | keep running B |
| 16 ms | switch to A |

Ignore the time taken by the kernel. Which process is running from 12 ms to 16 ms?

A. Both at the same time
B. Neither
C. A
D. B

---

## Instructor Key

### 1. C

The kernel owns the hardware and checks every request, so one buggy or hostile program cannot damage the files of another. A system call is the only door, and it is guarded. Option A is wrong, since the kernel does write to disks. Option B gets the reason wrong, because the point is protection and not speed. Option D is the opposite of what the kernel does.

### 2. A

`fork` creates a process, so it belongs to process control. `open` works with files, and `mmap` asks for memory. The other options rearrange the groups at random. Knowing the groups helps a programmer find the right call for a job.

### 3. B

Every system call pays for the switch into the kernel and back, no matter how small the request. Version B pays that price 4,096 times. This is why the C library buffers output before it calls `write`. Option C reverses the effect. Option D counts the bytes and forgets the crossings, and Option A has no basis.

### 4. A

The three `printf` calls only add text to the library's buffer. The buffer is sent to the kernel with a single `write` at the end, and the direct call adds one more, so there are two. Option B counts the three `printf` calls and the direct call separately. Option D counts only the three `printf` calls, and Option C counts only the direct call.

### 5. D

The arguments are placed in order: the descriptor 1 in `rdi`, the buffer address in `rsi` and the count 20 in `rdx`. `rax` holds the call number and later the result. Option B is the first argument and Option A the second. Option C is the call number.

### 6. A

The wrapper sets `errno` only when a call fails. A later success leaves the old value in place, so reading it at other times gives an old, meaningless number. Option B contradicts the return value of 40. Option C invents a rule, and Option D describes something that does not happen.

### 7. D

The kernel never trusts anything passed in from user mode, so it checks that the whole buffer lies inside the caller's own memory. A bad pointer produces an error such as `EFAULT`. Option B would be a security hole. Option C would let a program take over the kernel, and Option A is not how a bad pointer is handled.

### 8. C

Only the 20 `write` calls need the kernel to act. The 500 clock reads read data that is already in the program's memory, so they need no crossing. Option D counts every call. Option A counts only the clock reads. Option B forgets the writes.

### 9. D

With polling, the CPU spends time asking even when nothing has changed. With an interrupt the device speaks up only when it has something to report, and the CPU does useful work in between. Option B values being undisturbed over efficiency. Option A ignores the repeated checks, and Option C has no basis.

### 10. B

The interrupt vector table, called the IDT on x86, is a list of handler addresses indexed by the interrupt number. The CPU looks up the number and jumps to the matching handler. Option A describes a file system. Option D describes a counter, and Option C describes permissions.

### 11. A

A handler runs with other work held back, so a slow one delays everything behind it. The top half does the urgent minimum and the heavy work is done afterwards with interrupts enabled. Option C is not a goal. Option D would leave the packet unhandled, and Option B is not what the split does.

### 12. B

Two seconds is 2,000 ms, and 2,000 / 4 = 500 ticks. Option A divides by 40 instead of 4. Option C divides by 0.4. Option D multiplies the 2 seconds by 4.

### 13. C

A breakpoint is planted on purpose, so it is a trap. A page that is valid but not loaded is the classic fault, since the kernel can fix it and retry. A hardware failure leaves no way back, which makes it an abort. The other options mix the labels.

### 14. B

A segmentation fault is a page fault that the kernel could not repair, because address 0 is not mapped for the program. The kernel then sends the `SIGSEGV` signal, which ends the program. Option A describes a different situation. Option D and Option C do not involve the memory access.

### 15. D

A fault saves the address of the instruction that could not finish, so after the kernel fixes the cause, that same instruction runs again. A trap saves the address of the next instruction. Option C describes a trap. Option B restarts the program, and Option A describes an unrepairable fault.

### 16. A

The hardware event is identical, and the outcome depends on whether the kernel has something to supply. F1 is a valid address that has simply not been backed yet, and F2 is not valid at all. Option C swaps the outcomes. Option B repairs an address that is not valid, and Option D ends a program for a harmless fault.

### 17. C

Limited direct execution lets programs run at full speed, but the OS keeps two powers: restricting what programs may do, and taking the CPU back when it chooses. Without them one program could take over the whole machine. Option B gets the effect backwards. Option D and Option A describe restrictions that do not exist.

### 18. B

The trap table decides which code runs with full privileges when something happens. If a user program could rewrite it, it could make the hardware run its own code in kernel mode. Option C is not the reason. Option D is untrue, since programs cause many events, and Option A describes storage and not protection.

### 19. C

To take the CPU from a program that does not want to give it up, the kernel needs something that interrupts the program on a schedule, which is the timer. A program that gives up the CPU by itself needs no help. Option D reverses the two ways. Option A and Option B ignore the difference.

### 20. D

At 8 ms the kernel switched to B and at 12 ms it kept B, so B runs from 8 to 16 ms. A resumes only after the switch at 16 ms. Option C is the process before 8 ms. Option A cannot happen on one core, and Option B cannot happen while a process holds the CPU.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 14, 17 |
| Category matching | 2 |
| Cost reasoning | 3 |
| Library buffering | 4 |
| Register convention | 5 |
| errno reading | 6 |
| Argument validation | 7 |
| Crossing count | 8 |
| Polling versus interrupts | 9 |
| Vector table | 10 |
| Handler design | 11 |
| Timer calculation | 12 |
| Classification | 13 |
| Saved program counter | 15 |
| Fault outcome | 16 |
| Boot-time setup | 18 |
| Cooperative versus preemptive | 19 |
| Timeline reading | 20 |

## Unit 2 Topic Coverage

| Unit 2 topic | Questions |
|---|---|
| 1 System Calls: The Application's Interface to the Kernel | 1, 2, 3, 4 |
| 2 How a System Call Actually Executes | 5, 6, 7, 8 |
| 3 Interrupts: How Hardware Gets the CPU's Attention | 9, 10, 11, 12 |
| 4 Traps, Exceptions and Faults | 13, 14, 15, 16 |
| 5 Limited Direct Execution: How the OS Stays in Control | 12, 17, 18, 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 14 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
