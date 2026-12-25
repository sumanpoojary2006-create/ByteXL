# Operating Systems 2: System Calls, Interrupts & Traps — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 5 Unit 2 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. How an app asks the OS to save a file

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A photo-editing app has finished an edit and needs to save the picture to the disk. The app is running in user mode and is not allowed to talk to the disk hardware directly.

What does the app do to get the file saved?

A. It jumps to the kernel's code at an address it looks up itself
B. It sends commands straight to the disk controller from its own code
C. It makes a system call, asking the operating system to do the write for it
D. It switches the CPU to kernel mode with a special setting in the app

### 2. printf and write: who talks to the kernel?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Library versus system call

A C program calls `printf("Order placed\n")` to display a message. A learner is told that the C library function `printf` and the system call `write` are not the same thing.

How do `printf` and `write` relate, and which of them actually enters the kernel?

A. `printf` is a library function that uses the `write` system call to reach the kernel
B. `write` is only a library function, and `printf` is the system call underneath it
C. Neither of them ever reaches the kernel, because output is handled by the program
D. `printf` is itself a system call, so it enters the kernel every single time it is called

### 3. Reading a failed call

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Return-value reading

A billing program calls `open` on a file that does not exist. The C wrapper returns -1 to the program and stores the number 2 in `errno`.

What do the return value -1 and the value 2 in `errno` tell the programmer?

A. The call succeeded, and 2 is the file descriptor
B. The call failed, and `errno` says why it failed
C. The call is still waiting, and 2 is the time left in seconds
D. The call failed, and -1 says why it failed

### 4. Which service is the number asking for?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Table lookup

On a Linux machine, the kernel identifies each system call by a number placed in the register `rax`. A few of the numbers are shown below.

| Number | System call |
|---:|---|
| 0 | `read` |
| 1 | `write` |
| 2 | `open` |
| 3 | `close` |

A small program loads the number 2 into `rax` and then executes the `syscall` instruction.

Which service is the program asking for?

A. Opening a file
B. Reading from a file
C. Closing a file
D. Writing to a file

### 5. The key on the keyboard that interrupts

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A point-of-sale terminal is busy calculating a bill when the cashier presses a key on the keyboard. The CPU stops its calculation for a moment, handles the key press, and then carries on with the bill.

What caused the CPU to stop?

A. A fault caused by one of the billing program's own instructions
B. An interrupt, a signal from the keyboard asking for attention
C. A restart of the whole operating system
D. A system call that the billing program made to read the key

### 6. An interrupt that arrives at a bad moment

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Masking timeline

A kernel needs to update a shared list safely, so it turns interrupts off, or masks them, from t = 0 ms to t = 5 ms. A network packet arrives at t = 2 ms.

What happens to the packet's interrupt?

A. It is delivered at once at 2 ms, because packets are urgent
B. It is thrown away, because interrupts were off when it arrived
C. It makes the kernel stop and restart itself
D. It is held pending and delivered once interrupts are turned back on

### 7. Two programs, two different faults

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Fault outcome

A server runs two programs. Program 1 touches a part of its own memory that is valid but has not been loaded from disk yet, which causes a page fault. Program 2 divides a number by zero.

What does the kernel normally do in each case?

A. Program 1: ends the program. Program 2: loads the page and lets it continue
B. Program 1 and Program 2: both are repaired and continue
C. Program 1: loads the page and lets it continue. Program 2: ends the program
D. Program 1 and Program 2: both are ended at once

### 8. Who caused the event?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Event classification

An engineer is sorting four kernel events by their cause.

| Event | What happened |
|---|---|
| E1 | A key was pressed on the keyboard |
| E2 | The program divided by zero |
| E3 | The program made a `write` system call |
| E4 | The hardware timer fired |

Which events were caused by the running program's own instructions?

A. E1 and E4
B. E1 and E2
C. All four events
D. E2 and E3

### 9. The endless loop that cannot hog the CPU

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A program on a shared server enters an endless loop and never calls the kernel. Other users are waiting for the CPU. The operating system takes the CPU back from the looping program anyway.

What makes it possible for the OS to take the CPU back from a program stuck in an endless loop?

A. The waiting users press a key to stop the looping program
B. The kernel waits until the program finishes by itself, and then runs the others
C. A hardware timer interrupts the CPU at regular intervals, so the kernel takes control
D. The looping program politely hands the CPU back after a short while

### 10. The cost of the timer tick

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Overhead computation

A kernel on a ticket-booking server fires its timer every 10 ms. Each tick takes 0.1 ms of CPU time to handle.

What fraction of the CPU does the timer handling use?

A. 1%
B. 10%
C. 0.1%
D. 100%

---

## Instructor Key

### 1. C

A system call is the controlled doorway through which a program asks the kernel to do something it is not allowed to do itself. The kernel checks the request and then performs the write. Option B is not allowed in user mode. Option A would let any program run kernel code wherever it likes, and Option D would let a program give itself kernel privileges.

### 2. A

A library function such as `printf` runs inside the program, formats the text, and uses the `write` system call when it is time to hand the bytes to the kernel. Only the system call crosses into the kernel. Option D treats a library function as a system call. Option B reverses the roles of the two. Option C forgets that a program cannot print without the kernel's help.

### 3. B

A system call wrapper returns -1 to say that the call failed. The reason is in `errno`, and the number 2 stands for 'no such file or directory'. A successful `open` would return a file descriptor of 0 or more. Option A reads the failure as a success. Option D confuses the failure flag with the reason. Option C invents a waiting state that `open` does not report this way.

### 4. A

The kernel uses the number in `rax` as an index into its table of services, and number 2 in this table is `open`. The program picks from a menu that the kernel wrote and cannot name a service by any other means. Option D is number 1. Option B is number 0, and Option C is number 3.

### 5. B

An interrupt is how hardware gets the CPU's attention without the CPU having to keep checking every device. The CPU finishes its current instruction, runs the handler for the keyboard and then returns to the bill. Option D would need the program to ask for the key press. Option A would be caused by an instruction in the program, and Option C is not what happens.

### 6. D

Masking postpones interrupts and does not discard them. The request waits in the interrupt controller until the kernel unmasks, so the cost of masking is delay and not loss. Option B describes a loss that does not happen. Option A ignores the mask, and Option C is not what a pending interrupt does.

### 7. C

A page fault on a valid address is routine: the kernel brings the page in, and the instruction is simply tried again. A divide by zero has nothing that the kernel can supply, so the program is ended. Option A swaps the outcomes. Option D treats the harmless fault as fatal, and Option B assumes the kernel can fix a division by zero.

### 8. D

A divide by zero and a system call both happen because of an instruction the program executed. A key press and a timer tick come from hardware, and they can arrive between any two instructions. Option A lists the two hardware events. Option B mixes one hardware event with one program event. Option C forgets that hardware events come from outside the program.

### 9. C

The kernel sets up a hardware timer that fires every few milliseconds. Each tick forces the CPU into the kernel, whether or not the program cooperates. Option D relies on a program that never calls the kernel. Option B would wait forever for an endless loop. Option A depends on a person, which is not how the OS keeps control.

### 10. A

One tick of 0.1 ms in every 10 ms is 0.1 / 10 = 0.01, which is 1%. Option B treats each tick as taking 1 ms. Option C divides 0.1 by 100 instead of by 10. Option D says the CPU would do nothing but handle ticks.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 5, 9 |
| Library versus system call | 2 |
| Return-value reading | 3 |
| Table lookup | 4 |
| Masking timeline | 6 |
| Fault outcome | 7 |
| Event classification | 8 |
| Overhead computation | 10 |

## Unit 2 Topic Coverage

| Unit 2 topic | Questions |
|---|---|
| 1 System Calls: The Application's Interface to the Kernel | 1, 2 |
| 2 How a System Call Actually Executes | 3, 4 |
| 3 Interrupts: How Hardware Gets the CPU's Attention | 5, 6 |
| 4 Traps, Exceptions and Faults | 7, 8 |
| 5 Limited Direct Execution: How the OS Stays in Control | 9, 10 |

## Difficulty and Answer-Key Balance

- Foundational: 7 questions
- Intermediate: 3 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
