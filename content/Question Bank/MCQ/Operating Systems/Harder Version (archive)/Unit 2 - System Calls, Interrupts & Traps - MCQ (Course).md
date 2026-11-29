# Operating Systems 2: System Calls, Interrupts & Traps — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** System Calls, Interrupts & Traps
- **Chapter:** Unit 2
- **Scope:** All 5 Unit 2 topics (System Calls; How a System Call Actually Executes; Interrupts; Traps, Exceptions and Faults; Limited Direct Execution)
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`, subtopics from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, address or counter represents. Tracing and computation questions give the starting state, the rule being applied and every step in time order.
- **Evidence rule:** Students never need to invent an unstated cost, latency, address range, table size, priority or starting state. Everything needed to answer is on the page.
- **Scope guard:** Unit 2 material only. Scheduling policies, page replacement, address translation, synchronisation and deadlock are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 5 Unit 2 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The error that outlived its call

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Return-value tracing

A pharmacy chain's stock-sync service calls `open` twice in a row while loading its configuration. The table shows the value the kernel left in `rax` after each call. `errno` was 0 before the first call.

| Call | Path | Value in `rax` |
|---:|---|---:|
| 1 | `/etc/billing.conf` | -2 |
| 2 | `/etc/billing.default` | 5 |

The C wrapper follows the Linux rule: a value from -4095 to -1 becomes `errno` set to the positive number, and the wrapper returns -1. Any other value is returned unchanged and `errno` is left alone. Error number 2 means the file does not exist.

What does the program hold immediately after call 2 returns?

A. `fd` is 5 and `errno` is still 2, left over from the failed first call
B. `fd` is 5 and `errno` is back to 0, because a successful call resets it
C. `fd` is 5 and `errno` is -2, because the kernel's raw value stays in `errno`
D. `fd` is -1 and `errno` is 5, because the wrapper copies the kernel's value

### 2. Four writes, two of them refused

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Register-state validation

A flight-booking system's audit logger issues four raw `write` calls with the `syscall` instruction. At each instruction `rax` is 1, and the other registers hold the values below. Registers `rdi`, `rsi` and `rdx` carry the descriptor, the buffer address and the byte count.

| Call | `rdi` (fd) | `rsi` (buffer) | `rdx` (count) |
|---|---:|---|---:|
| a | 1 | `0x7ffc1000` | 32 |
| b | 1 | `0xffff880000001000` | 16 |
| c | 99 | `0x7ffc2000` | 20 |
| d | 1 | `0x7ffc3000` | 8 |

The process has descriptors 0, 1, 2 and 3 open. User addresses run from `0x0` to `0x7fffffffffff`, and the kernel checks the whole buffer. A call with a bad pointer or an unopened descriptor returns an error and writes nothing.

How many bytes are written in total by the four calls?

A. 56
B. 40
C. 76
D. 60

### 3. The interrupts that waited for the door to open

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Masking timeline

The kernel of an airport check-in kiosk masks interrupts from t = 10 ms to t = 18 ms while it edits a shared structure. Requests that arrive while masked are latched in the interrupt controller, and a second request on a line that is already pending merges into the first. At t = 18 ms the controller delivers the highest-priority pending request, and each handler runs to completion (1 ms each) before the next is delivered. Priority, highest first, is timer, then disk, then keyboard.

| Time | Request |
|---:|---|
| 12 ms | keyboard |
| 15 ms | disk |
| 16 ms | keyboard (the same device, before it was serviced) |
| 17 ms | timer |

In what order do the handlers run after unmasking, and when does the last one finish?

A. Keyboard, disk, keyboard, then timer in arrival order; the last finishes at 22 ms
B. Timer, disk, keyboard, then keyboard again; the last finishes at 22 ms
C. Timer, disk, then keyboard once; the last finishes at 21 ms
D. Nothing runs, because requests that arrive while masked are discarded

### 4. Which instruction does the kernel come back to?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Saved program counter classification

A game studio debugging a console build sees four kernel entries. For each one the table shows the address of the instruction responsible and its length in bytes.

| # | Instruction | Address | Length | What happened |
|---:|---|---|---:|---|
| 1 | `int3` | `0x2000` | 1 | A breakpoint planted by the debugger |
| 2 | load | `0x2100` | 3 | The page is legitimately part of the program but is not loaded yet |
| 3 | `idiv` | `0x2200` | 2 | The divisor was 0 |
| 4 | `syscall` | `0x2300` | 2 | A write request |

The rule for the saved program counter is that a fault saves the address of the instruction that could not complete, while a trap saves the address of the next instruction.

For which entries does the saved program counter equal the address shown in the table?

A. Entries 2 and 3, the two faults
B. All four entries, because the saved program counter is always the culprit
C. Entries 1 and 4, the two traps
D. Entry 2 only, because it is the only one the kernel can repair

### 5. The cost of being watched

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Overhead computation

A kernel on a video-streaming edge server fires its timer every 10 ms. Every timer interrupt costs 20 µs in the handler. On every fourth interrupt the scheduler also switches to another process, which adds 150 µs for saving and restoring state.

What fraction of the CPU does the kernel use for timer handling and switching over one second?

A. 0.375%
B. 0.2%
C. 1.7%
D. 0.575%

### 6. Sixteen milliseconds with an unwilling program

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Timeline computation

On a traffic-camera controller, process A has been running an endless loop since t = 0 and never calls the kernel. Process B is ready. The hardware timer fires at the wall-clock times 4, 8, 12 and 16 ms. Each timer interrupt costs 0.2 ms of kernel time, and an interrupt that switches processes costs a further 0.3 ms. The kernel's decisions are:

| Tick at | Decision |
|---:|---|
| 4 ms | keep running A |
| 8 ms | switch to B |
| 12 ms | keep running B |
| 16 ms | switch to A |

How much user-mode CPU time has A received by t = 16 ms, before the handler at 16 ms starts?

A. 7.8 ms
B. 7.3 ms
C. 7.5 ms
D. 8.0 ms

### 7. Five entries and one process still standing

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Kernel-entry classification

A bank's card-authorisation daemon is being observed. The kernel logs every entry made while this one process runs, in time order.

| # | Entry | Detail |
|---:|---|---|
| 1 | `syscall`, `rax` = 1 | A `write` to descriptor 1 |
| 2 | vector 14 | Address `0x601000`, inside the heap the kernel promised; no page yet, so the kernel supplies one |
| 3 | vector 32 | The timer; the kernel decides to keep the process |
| 4 | vector 33 | The keyboard, belonging to another user's session |
| 5 | vector 14 | Address `0x0`; nothing is mapped, so the kernel sends `SIGSEGV` |

Which entries were caused by the process's own instructions, and which entry ended the process?

A. Entries 2 and 5 are interrupts, because both reach the kernel through the shared vector table
B. Entries 1 and 5 came from the process's own instructions, while entry 2 is an interrupt because the kernel repaired it
C. Entries 1, 2 and 5 were caused by the process's own instructions, and only entry 5 ended it
D. Entries 3 and 4 came from the process's own instructions, because they happened while it was running

### 8. Four thousand and ninety-six ways to write one block

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Crossing-cost computation

A smart-meter gateway must write 4,096 bytes of readings to a file. A kernel crossing costs 200 ns, plus 0.5 ns for every byte copied by the kernel. Appending one byte to a user-space buffer costs 3 ns. The two designs are:

| Design | How it works |
|---|---|
| X | 4,096 separate `write` calls of 1 byte each |
| Y | 4,096 appends to a 1,024-byte buffer, which is flushed by one `write` of 1,024 bytes every time it fills |

Roughly how many times slower is design X than design Y?

A. About 4,096 times
B. About 288 times
C. About 1,024 times
D. About 54 times

### 9. Two thousand calls, ten kernel entries and a thousand more

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Crossing count and cost

A ride-hailing company's monitoring tool is traced with `strace`. During one run it makes three groups of calls. A kernel crossing costs 150 ns. A call answered through the vDSO runs entirely in user mode and costs 5 ns. Ignore any per-byte cost.

| Group | Calls | How it is made |
|---|---:|---|
| `clock_gettime` | 1,000 | Through the vDSO |
| `getpid` | 1,000 | Through `syscall(SYS_getpid)` |
| `write` | 10 | Through the C library |

What is the total time spent in these calls?

A. 301.5 µs
B. 156.5 µs
C. 6.5 µs
D. 151.5 µs

### 10. Three machines, one program that will not stop

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Hardware-feature analysis

A drone manufacturer evaluates three flight-controller boards. All three are given the same program P, which writes 0 to the timer's control register to switch the timer off and then loops forever without calling the kernel.

| Machine | Mode bit and privileged instructions | Trap table in kernel memory | Programmable timer |
|---|---|---|---|
| A | Yes | Yes | Yes |
| B | Yes | Yes | No |
| C | No | Yes | Yes |

Writing the timer's control register is a privileged operation wherever a mode bit exists.

What happens on each machine when program P switches the timer off and then loops for ever?

A. A and C keep control, because both have a timer running; only B loses the CPU
B. A and B keep control, because both have a mode bit that protects the kernel
C. Only A keeps control: P is ended, B never regains the CPU, and C lets P silence the timer
D. All three keep control, because the kernel itself sets up the timer at boot time

---

## Instructor Key

### 1. A

Call 1 returned -2, which is in the error range, so the wrapper set `errno` to 2 and returned -1. Call 2 returned 5, which is outside the error range, so the wrapper handed 5 back and did not touch `errno`. The 2 is simply a leftover. Option B is the common belief, and it is the reason `errno` must be read only straight after a call that returned -1. Option C confuses the kernel's negative convention with what the wrapper stores: `errno` always holds the positive number.

### 2. B

Call a is a valid descriptor with a valid user buffer, so 32 bytes go out. Call d is the same, so 8 more. Call b names an address in kernel space, which the kernel refuses with `EFAULT`, and call c names descriptor 99, which is not in the process's table, so it fails with `EBADF`. That is 32 + 8 = 40. Option C assumes every call succeeds, Option D forgets that c fails, and Option A forgets that b fails. The kernel validates both the pointer and the handle before it touches anything.

### 3. C

Masking postpones requests; it does not discard them, so Option D is wrong. The controller delivers by priority and not by arrival, so the order is timer, disk, keyboard, which rules out Option A. The two keyboard requests merged into one pending bit, so the keyboard handler runs once: three handlers of 1 ms from 18 ms end at 21 ms. Option B gets the order right but counts the merged request twice.

### 4. A

A page fault and a divide error are both faults, so each saves the address of its own instruction: `0x2100` and `0x2200`. The breakpoint and the system call are traps, and they save `0x2001` and `0x2302`, the instructions after them. Option D confuses 'the kernel can repair it' with 'the PC points at it'. The divide error saves the same kind of address even though returning there would only fault again, which is why the kernel ends the program instead of returning.

### 5. D

One second holds 100 timer interrupts, so the handler costs 100 × 20 µs = 2,000 µs. A quarter of them switch, which is 25 × 150 µs = 3,750 µs. The total is 5,750 µs, or 0.575% of 1,000,000 µs. Option A leaves out the handler cost on every tick, and Option B leaves out the switches. Option C assumes that every interrupt causes a switch, which is the common mistake: most timer interrupts only update accounting and return.

### 6. A

A runs from 0 to 4 ms, loses 0.2 ms to the handler at 4 ms, and runs again from 4.2 to 8 ms, which is 3.8 ms. Then the tick at 8 ms switches to B and A stops. A's total is 4 + 3.8 = 7.8 ms. Option D is a fair-share answer that forgets the handler cost, and Option B is B's total, 3.5 + 3.8 = 7.3 ms. A never had to cooperate: the timer took the CPU away from an endless loop, which is the point of the design.

### 7. C

A system call, a legitimate page fault and an illegal page fault are all caused by an instruction the process executed, so entries 1, 2 and 5 are synchronous. What differs is the outcome: the kernel repaired entry 2 invisibly and killed the process at entry 5, with the same hardware event both times. Entries 3 and 4 were raised by hardware and could have landed on any instruction. Option B decides by outcome rather than by cause, and Option A confuses having a vector in the table with being an interrupt: exceptions use the same table.

### 8. D

Design X costs 4,096 × (200 + 0.5) = 821,248 ns. Design Y costs 4,096 × 3 = 12,288 ns of appends plus four flushes of 200 + 512 = 712 ns each, which is 2,848 ns, for a total of 15,136 ns. The ratio is about 54. Option B ignores the cost of the appends, which are not free, and divides by the flushes alone. Option C is the ratio of call counts, 4,096 to 4, which treats every crossing as equal. The crossing dominates, but buffering also adds work of its own.

### 9. B

Only 1,010 of the 2,010 calls reach the kernel: the 1,000 `getpid` calls, because `syscall()` forces a real crossing, and the 10 writes. That costs 1,010 × 150 = 151,500 ns. The 1,000 vDSO calls add 1,000 × 5 = 5,000 ns, for 156,500 ns. Option A charges every call a crossing. Option D forgets the vDSO calls still take time, and Option C treats `getpid` as if it were as cheap as the clock read, when `syscall()` bypasses any shortcut.

### 10. C

Limited direct execution needs three things working together: the mode bit to forbid the write, the trap table to reach the kernel, and the timer to force a return. On A the write traps and P is ended. B has no timer, so a program that never calls the kernel keeps the CPU forever. C has a timer but no protection, so P simply turns it off. Option D treats the boot-time setup as enough, and Option A forgets that on C the timer can be disabled by the program it was meant to limit.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Return-value tracing | 1 |
| Register-state validation | 2 |
| Masking timeline | 3 |
| Saved program counter classification | 4 |
| Overhead computation | 5 |
| Timeline computation | 6 |
| Kernel-entry classification | 7 |
| Crossing-cost computation | 8 |
| Crossing count and cost | 9 |
| Hardware-feature analysis | 10 |

## Unit 2 Topic Coverage

| Unit 2 topic | Questions |
|---|---|
| 1 System Calls: The Application's Interface to the Kernel | 1, 7, 8, 9 |
| 2 How a System Call Actually Executes | 1, 2, 8, 9 |
| 3 Interrupts: How Hardware Gets the CPU's Attention | 3, 6, 7, 10 |
| 4 Traps, Exceptions and Faults | 4, 7 |
| 5 Limited Direct Execution: How the OS Stays in Control | 5, 6, 10 |

## Difficulty and Answer-Key Balance

- Foundational: 1 questions
- Intermediate: 5 questions
- Advanced: 4 questions
- Correct option A: 3 questions (1, 4, 6)
- Correct option B: 2 questions (2, 9)
- Correct option C: 3 questions (3, 7, 10)
- Correct option D: 2 questions (5, 8)
- Longest consecutive run of one correct letter: 1
