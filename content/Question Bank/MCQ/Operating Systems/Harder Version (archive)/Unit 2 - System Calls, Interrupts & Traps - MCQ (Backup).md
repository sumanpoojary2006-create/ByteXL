# Operating Systems 2: System Calls, Interrupts & Traps — 20 Higher-Order MCQs (Backup)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 5 Unit 2 topics, with four or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Five prints and two writes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Library-versus-kernel counting

A C program on a warehouse-robot controller has its standard output redirected to a file, so the C library buffers it fully in a 4,096-byte buffer that is flushed when it fills or at exit. The program does the following, and every message is shorter than 20 bytes.

```c
printf("order 1\n");
printf("order 2\n");
printf("order 3\n");
printf("order 4\n");
printf("order 5\n");
write(1, "done\n", 5);
write(1, "bye\n", 4);
```

How many `write` system calls does `strace` show for descriptor 1?

A. 2
B. 5
C. 3
D. 7

### 2. Seven results, four errors

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Raw register interpretation

A telecom operator's tracing tool records the raw value in `rax` after each of seven system calls. Linux treats a value from -4095 to -1 as a negative error number; any other value is a successful result. The wrapper sets `errno` and returns -1 only for an error.

| Call | Value in `rax` |
|---:|---:|
| 1 | -2 |
| 2 | 0 |
| 3 | 57 |
| 4 | -4095 |
| 5 | -4096 |
| 6 | -13 |
| 7 | -1 |

How many calls does the wrapper turn into an error, and what happens to call 5?

A. Four calls (1, 4, 6 and 7); call 5's value is a valid result passed back unchanged
B. Four calls (1, 4, 6 and 7); call 5 returns -1 as well, but with `errno` set to 0
C. Five calls (1, 4, 5, 6 and 7); -4096 is simply a larger error number, so it is an error too
D. Three calls (1, 6 and 7); -4095 is reserved, so it is treated as an ordinary result

### 3. Six calls, how many reach the kernel?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Crossing classification

A security reviewer at a payments company is checking a program for kernel crossings. A call enters the kernel only when the kernel has to act: to arbitrate a shared resource, to enforce permissions, or to change state that it owns. Pure computation on the program's own memory stays in user mode, and so does a read of data the kernel keeps in a user-visible page, such as through the vDSO.

| # | Call |
|---:|---|
| 1 | `strlen(name)` |
| 2 | `write(fd, buf, n)` to a disk file |
| 3 | `qsort(array, n, 4, cmp)` |
| 4 | `kill(pid, SIGTERM)` |
| 5 | `clock_gettime(CLOCK_REALTIME, &ts)` through the vDSO |
| 6 | `memcpy(dst, src, 64)` |

Which calls require a kernel crossing?

A. Calls 2, 3 and 4
B. Calls 2 and 4
C. Calls 1, 3 and 6
D. Calls 2, 4 and 5

### 4. Descriptor 3 belongs to whoever holds it

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Descriptor-table reasoning

Two processes, P and Q, on an ATM switch each have their own descriptor table. The calls below happen in the order shown.

| Step | Process | Call | Result |
|---:|---|---|---|
| 1 | P | `open("a.txt")` | descriptor 3 |
| 2 | Q | `open("c.txt")` | descriptor 3 |
| 3 | P | `close(3)` | 0 |
| 4 | P | `write(3, "x", 1)` | ? |
| 5 | Q | `write(3, "y", 1)` | ? |
| 6 | Q | `write(99, "z", 1)` | ? |

Q has descriptors 0, 1, 2 and 3 open. What happens at steps 4, 5 and 6?

A. Step 4 writes `x` to `c.txt`, because descriptor 3 now refers to the other file
B. Step 4 fails, and step 5 fails too, because descriptor 3 was closed system-wide
C. Step 4 fails with `EBADF`, step 5 writes `y` to `c.txt`, and step 6 fails with `EBADF`
D. Step 4 fails, step 5 writes `y`, and step 6 writes `z` to the nearest open file

### 5. The buffer that ends one byte too far

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Range validation

A video-transcoding service reads frames with raw `read` calls. User addresses run from `0x0` to `0x7fffffffffff`. The kernel checks that the whole range from the first byte to the last byte of a buffer lies inside that space, and rejects the call with `EFAULT` otherwise. Four `read` calls name these buffers.

| Call | Buffer address | Count |
|---|---|---:|
| A | `0x7ffffffff000` | 4096 |
| B | `0x7ffffffff800` | 4096 |
| C | `0x7fffffffff00` | 257 |
| D | `0x7fffffffe000` | 8192 |

Which calls does the kernel reject?

A. A and B
B. B only
C. B, C and D
D. B and C

### 6. Seven steps out of order

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Sequence reconstruction

A firmware engineer at an elevator manufacturer labels the steps of one `write` call but lists them in random order.

| Label | Step |
|---|---|
| P | The kernel checks that the call number is inside the table and that the pointers lie in the caller's space |
| Q | The C wrapper loads the call number into `rax` and the arguments into `rdi`, `rsi` and `rdx` |
| R | The wrapper executes the `syscall` instruction |
| S | The CPU switches to kernel mode and jumps to the kernel's fixed entry point |
| T | The kernel function runs and leaves its result in `rax` |
| U | The CPU returns to user mode just after the `syscall` instruction |
| V | The wrapper converts a negative result into -1 plus `errno` |

In what order do the seven steps of one `write` call actually happen?

A. Q, R, P, S, T, U, V
B. Q, S, R, P, T, U, V
C. Q, R, S, P, T, U, V
D. Q, R, S, T, P, U, V

### 7. A number the table cannot hold

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Dispatch-table bounds

A car-infotainment kernel's system call table has 450 entries, numbered 0 to 449. On entry the kernel compares the number in `rax` with the table size as an unsigned value, and calls the table entry only if the number is smaller. Otherwise it returns `ENOSYS` and calls nothing. Five requests arrive.

| Request | `rax` |
|---:|---|
| 1 | 0 |
| 2 | 39 |
| 3 | 449 |
| 4 | 450 |
| 5 | -1 (all 64 bits set) |

How many requests reach a kernel function?

A. 3
B. 4
C. 2
D. 5

### 8. A megabyte, one byte at a time

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** system-calls
**Is Curriculum Based:** Yes
**Assessment type:** Crossing-cost computation

A photo-storage company's backup job copies a 1 MiB file (1,048,576 bytes) with `dd`. With `bs=1`, `dd` issues one `read` and one `write` for every byte. With `bs=4096`, it issues one `read` and one `write` per 4,096-byte block. Each crossing costs 200 ns; ignore the time to move the data itself.

How much time do the crossings cost with `bs=1`?

A. About 838.9 ms
B. About 0.1 ms
C. About 209.7 ms
D. About 419.4 ms

### 9. The card with one slot

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Handler-split analysis

The network card of a cloud-gaming server has a single receive slot. It raises an interrupt for each packet and can accept another packet only after the handler re-arms it. A packet that arrives while the card is not armed is dropped. Two designs handle the interrupt.

| Design | What the code does |
|---|---|
| X | One handler does all 68 µs of work with interrupts masked, and re-arms the card at the end |
| Y | A top half of 8 µs re-arms the card at its end; a bottom half of 60 µs then runs with interrupts enabled |

Packets arrive at 0 µs, 50 µs and 100 µs. How many packets does each design accept?

A. X accepts 2, losing the packet at 50 µs; Y accepts all 3
B. Both accept 2, because the bottom half blocks the card
C. X accepts all 3, because the controller queues masked requests; Y accepts 3
D. X accepts 1; Y accepts 2

### 10. Reading the interrupt counters

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Evidence interpretation

A site-reliability engineer at a stock exchange reads `/proc/interrupts` twice, ten seconds apart. Each number counts the interrupts that core has handled for that line.

| Line | Time | CPU0 | CPU1 | CPU2 | CPU3 |
|---|---:|---:|---:|---:|---:|
| `eth0` | t = 0 s | 0 | 85120 | 0 | 0 |
| `eth0` | t = 10 s | 0 | 105120 | 0 | 0 |
| `i8042` (keyboard) | t = 0 s | 0 | 0 | 3421 | 0 |
| `i8042` (keyboard) | t = 10 s | 0 | 0 | 3441 | 0 |

What do the two readings show about which cores handled the `eth0` and keyboard interrupts, and at what rate?

A. The `eth0` interrupts arrived at about 20,000 per second, since the counter rose by 20,000
B. The keyboard was handled by CPU2 at about 20 interrupts per second
C. All `eth0` interrupts were handled by CPU1, at about 2,000 per second
D. The `eth0` interrupts were spread evenly, at about 500 per second on each core

### 11. The tick that cannot see inside itself

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Accounting computation

A cloud provider's kernel bills tenants by CPU time. Its timer ticks every 4 ms, first at t = 4 ms. At each tick the kernel adds 4 ms to the CPU time of whichever process is running at that moment. Process A runs from t = 0 until it blocks at 9.3 ms, and process B runs from 9.3 ms until 17.0 ms. Ignore the time spent in handlers.

How much CPU time has the kernel charged to A and to B by t = 17 ms?

A. A is charged 12 ms and B is charged 4 ms
B. A is charged 9.3 ms and B is charged 7.7 ms
C. A is charged 8 ms and B is charged 12 ms
D. A is charged 8 ms and B is charged 8 ms

### 12. A masked window and a crowded queue

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Latency computation

In a weather-radar signal processor, a critical section masks interrupts from t = 0 to t = 300 µs. A keyboard request arrives at 50 µs and a disk request at 100 µs. After unmasking, the controller delivers the highest priority first, and handlers run to completion one after another. The disk has higher priority than the keyboard. The disk handler takes 30 µs and the keyboard handler takes 15 µs.

How long is it from the keyboard request arriving to the end of its handler?

A. 250 µs
B. 295 µs
C. 265 µs
D. 15 µs

### 13. What the saved address says

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Saved program counter derivation

A crash-dump tool at a railway-signalling vendor records three kernel entries. The rule is that a fault saves the address of the instruction that could not complete, and a trap saves the address of the next instruction.

| # | Instruction | Address | Length | Kind |
|---:|---|---|---:|---|
| 1 | `int3` | `0x4010` | 1 | Trap (breakpoint) |
| 2 | load | `0x4020` | 3 | Fault (page not loaded, but legitimate) |
| 3 | `syscall` | `0x4030` | 2 | Trap (system call) |

What program counter is saved for entries 1, 2 and 3, in that order?

A. `0x4011`, `0x4020`, `0x4032`
B. `0x4010`, `0x4020`, `0x4030`
C. `0x4010`, `0x4023`, `0x4030`
D. `0x4011`, `0x4023`, `0x4032`

### 14. Four faults, two survivors

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Fault classification

A process inside a music-streaming app's player has two regions mapped. Everything else is unmapped.

| Region | Range | Permission | State |
|---|---|---|---|
| Code | `0x400000` to `0x40ffff` | Read-only | Only `0x400000` to `0x400fff` is loaded |
| Heap | `0x600000` to `0x60ffff` | Read-write | No pages allocated yet |

Four accesses cause page faults (vector 14).

| Fault | Access | Address |
|---|---|---|
| F1 | read | `0x403200` |
| F2 | write | `0x600800` |
| F3 | write | `0x400100` |
| F4 | read | `0x0` |

How many of the four can the kernel resolve so that the program continues without noticing?

A. Four, because a page fault is always repaired
B. One: F2 only, because the code region never loads on demand
C. Three: F1, F2 and F3, because all three addresses belong to mapped regions
D. Two: F1, the code-page load, and F2, the first heap write

### 15. Which line did the division fail on?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Crash-report interpretation

A crash report from an insurance-claims system reads: `SIGFPE, divide error (vector 0), saved PC = 0x401137`. The program's disassembly is below. A fault saves the address of the instruction that could not complete, whereas a trap saves the address of the next one.

| Address | Instruction | Length |
|---|---|---:|
| `0x401130` | `mov eax, [rbp-8]` | 3 |
| `0x401133` | `mov ecx, [rbp-12]` | 3 |
| `0x401136` | `cdq` | 1 |
| `0x401137` | `idiv ecx` | 2 |
| `0x401139` | `mov [rbp-16], eax` | 3 |

Which instruction raised the divide error?

A. It cannot be told, because a divide error is an abort and leaves no usable saved address
B. The `idiv` at `0x401137`, because a fault leaves the saved address on the instruction that could not finish
C. The `mov` at `0x401139`, because the division completed and the error was noticed on the next instruction
D. The `cdq` at `0x401136`, because the saved address always names the instruction after the cause

### 16. Which events would repeat on every run?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Evidence classification

A QA engineer at a mobile-banking company runs the same program twice with the same input and records the program counter at which each kernel entry occurred.

| Event | Run 1 PC | Run 2 PC |
|---|---|---|
| Divide error | `0x401137` | `0x401137` |
| Timer tick | `0x401220` | `0x4010a8` |
| Page fault | `0x401300` | `0x401300` |
| Keyboard interrupt | `0x401050` | `0x401414` |
| Breakpoint (`int3`) | `0x4010f0` | `0x4010f0` |

Which events does the table show behave as exceptions or traps, caused by the instruction stream, rather than as interrupts?

A. The divide error, the timer tick and the page fault
B. The timer tick and the keyboard interrupt
C. The page fault only
D. The divide error, the page fault and the breakpoint

### 17. The timer started before it had anywhere to go

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Boot-order diagnosis

A hobbyist building a greenhouse-irrigation controller writes a kernel whose start-up code runs these steps in this order.

| Step | Action |
|---:|---|
| 1 | Program the timer to fire every 4 ms |
| 2 | Enable interrupts |
| 3 | Install the trap table |
| 4 | Return from trap into the first process |

What is wrong with this start-up order, and why does it matter?

A. The timer should be programmed after the process starts, so that the process can measure its own slice
B. Interrupts are enabled with the timer running before the trap table exists, so an early tick has no handler to reach
C. The return into the first process should be step 1, so that setup runs while the process executes
D. The trap table should be installed by the first process, so that it knows where to jump

### 18. One hundred milliseconds of waiting

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Cooperative versus preemptive count

A factory-floor controller on a packaging line runs three programs. A calls `yield` after 2 ms of work, B loops forever and never yields, and C would call `yield` after 5 ms. In the cooperative version, the kernel regains the CPU only when the running program yields, and it runs them in the order A, B, C. In the timer version, the hardware ticks every 4 ms, first at 4 ms.

In the first 100 ms, how many times does the kernel get control back in each version, and does C run?

A. Cooperative: 3 times, once per program as each yields; timer: 25 times, once per tick
B. Both: 25 times, because the kernel always checks the programs every 4 ms
C. Cooperative: once, at 2 ms, and C never runs; timer: 25 times, so every program gets a chance
D. Cooperative: once, at 2 ms; timer: 100 times, once per millisecond

### 19. Four hundred thousand cycles of housekeeping

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Cycle computation

A telecom base-station kernel's timer handler costs 300 cycles. The hardware's save of user state on entry and restore on exit together cost 80 cycles. When the scheduler also switches process, the kernel's save and restore of its own registers add 240 cycles. Over 1,000 timer interrupts, 100 of them switch process.

| Interrupt kind | Cycles each |
|---|---:|
| No switch | 80 + 300 = 380 |
| With switch | 80 + 300 + 240 = 620 |

How many cycles are spent in total?

A. 620,000
B. 404,000
C. 380,000
D. 428,000

### 20. Choosing the tick

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** System Calls, Interrupts & Traps
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Constraint satisfaction

A kernel designer at a smart-TV maker is choosing a timer period. Each tick costs 30 µs of CPU time. The timer overhead must be at most 2% of the CPU. An interactive program must never wait longer than 5 ms, which is one full period, before the kernel can act.

Which period satisfies both requirements?

A. 2 ms, which gives 1.5% overhead and a 2 ms wait
B. 8 ms, which gives 0.375% overhead and an 8 ms wait
C. 1 ms, which gives 3% overhead and a 1 ms wait
D. 16 ms, which gives 0.19% overhead and a 16 ms wait

---

## Instructor Key

### 1. C

The five `printf` calls only append to the library's buffer. The buffer is flushed once, at exit, which is one `write`. The two direct `write` calls each cross into the kernel immediately, so the total is 3. Option D counts every `printf` as its own crossing, which is the usual belief that a library call is a system call. Option B counts only the `printf` calls and Option A only the direct writes. A side effect worth noticing is that the buffered text appears in the file after `done` and `bye`.

### 2. A

The error range is -4095 to -1 inclusive, so calls 1, 4, 6 and 7 are errors: -2, -4095, -13 and -1. -4096 sits one step outside the range, so it is a successful result. Such a value can be a real result, for example an address returned by a call that maps memory. Option C stretches the range one step too far, and Option D shrinks it by one at the other end. The boundary is part of the interface, and the wrapper applies it without exception.

### 3. B

Writing to a file needs the kernel to arbitrate the disk and check the descriptor, and signalling another process needs the kernel to check permissions and change that process's state. Those are calls 2 and 4. Option D adds the clock read, which the vDSO answers from a page the kernel keeps updated, with no crossing. Option C is the set of pure user-space computations. Option A includes `qsort`, which does call back into the program's `cmp`, but all of that happens in user mode.

### 4. C

A descriptor is a small integer that indexes the table the kernel keeps for one process. P's table no longer has an entry 3 after step 3, so step 4 fails with `EBADF`. Q's table is separate, so descriptor 3 still names `c.txt` and step 5 succeeds. Index 99 is not in Q's table either, so step 6 is refused. Option B treats descriptors as global, and Option A treats them as pointers that can be redirected to whatever was opened last.

### 5. D

The last byte of a buffer is its address plus the count minus one. Call A ends at `0x7fffffffffff`, exactly the top of user space, so it is allowed. Call D ends at `0x7fffffffe000 + 0x1fff = 0x7fffffffffff`, also allowed. Call B ends at `0x8000000007ff`, past the limit, and call C needs 257 bytes from `0x7fffffffff00`, so its last byte is `0x800000000000`. One byte past the edge is enough. Option B sees the obvious overrun in B and misses C, whose overrun is a single byte. Option A is an off-by-one error that rejects A, which ends exactly at the limit, and misses C.

### 6. C

The wrapper prepares the registers, executes the instruction, and only then does the CPU change mode and jump to the fixed entry. Inside the kernel, checking comes before acting, so P precedes T. Control returns to user mode and the wrapper finishes by translating the result. Option B puts the mode switch before the instruction that causes it. Option A has the kernel validate before it has entered, which is impossible because the checking is kernel code. Option D runs the service before checking its arguments, which is exactly what the kernel never does.

### 7. A

Requests 1, 2 and 3 are inside the table. Request 4 is the first number outside it. Request 5 is -1 to a signed reader, but the kernel reads it as an unsigned 64-bit value, which is far larger than 450, so it is rejected. Option B is what a signed comparison would give, and it would be a serious bug, because -1 would then index in front of the table. The kernel's menu stays closed for any number it did not write.

### 8. D

There are 1,048,576 bytes and two crossings per byte, which is 2,097,152 crossings, and 2,097,152 × 200 ns is about 419.4 ms. Option C counts only the reads and forgets that every byte is also written. Option B is the figure for `bs=4096`, which needs only 512 crossings, about 0.1 ms. The data moved is identical in both runs. Only the number of times the program asked has changed, which is why batching is the standard advice.

### 9. A

Design X is busy and the card is un-armed until 68 µs, so the packet at 50 µs is dropped, but the packet at 100 µs finds the card armed again. In design Y the card is re-armed at 8 µs, so the packet at 50 µs interrupts the running bottom half, is received, and is re-armed again by its own top half. All three arrive. Option C reasons that masking queues the packet, but the limit here is the card's single slot and not the controller. The point is that a short top half keeps the device ready.

### 10. C

The `eth0` counter rose by 20,000 on CPU1 over ten seconds and by nothing elsewhere, which is 2,000 per second all on one core. That concentration is a real tuning problem on a busy server. Option D would need the other cores' counters to move. Option A forgets to divide by the ten seconds. Option B is the same slip for the keyboard: 20 over ten seconds is 2 per second, which is a human typing.

### 11. D

Ticks fall at 4, 8, 12 and 16 ms. The first two land while A is running and the last two while B is running, so each is charged 8 ms. Option B is what each process actually used, but the kernel only sees the instants when the clock ticks and has no finer measurement. A and B are therefore billed by sampling, and the error for a short run can be a whole tick either way.

### 12. B

Nothing runs until 300 µs. The disk handler is served first, from 300 to 330 µs. The keyboard handler then runs from 330 to 345 µs. Measured from the keyboard's arrival at 50 µs, that is 295 µs. Option C forgets that the disk request outranks the keyboard and waits ahead of it. Option A is only the wait for the masking to end. Masking does not lose the event, but it adds latency to every request it covers.

### 13. A

The two traps save the next instruction: `0x4010 + 1 = 0x4011` and `0x4030 + 2 = 0x4032`. The fault saves its own address, `0x4020`, so the load is run again after the kernel loads the page. Option C reverses the rule, giving the fault the next instruction and the traps their own. Option D applies the trap rule to the fault, which would skip the load entirely, and Option B applies the fault rule everywhere.

### 14. D

F1 is a read of a page inside the code region that has not been loaded, so the kernel loads it and the instruction is retried. F2 is the first write to an unallocated heap page, so the kernel allocates one. F3 writes to a page that is loaded but read-only, so no repair can make that legal and the process gets `SIGSEGV`. F4 touches an address with no mapping at all, which is the segmentation fault everyone knows. Option C stops at the region without checking permission, and Option A treats every vector-14 event as harmless.

### 15. B

Vector 0 is a fault. The processor stops before completing the instruction and saves its address, so the report points directly at `idiv ecx`, the line a debugger would show. Option D applies the trap rule, which would be right for a breakpoint but not for a fault. Option C imagines the hardware finishing the division first, which a fault never does. Option A misclassifies the event: aborts are for machine failures, and a divide error is routine.

### 16. D

An event caused by an instruction lands on the same instruction every run. The divide error, the page fault and the breakpoint did exactly that. An interrupt comes from outside and lands wherever the program happens to be, so the timer tick and the keyboard moved between runs. Option B names the two interrupts. Option A includes the timer, which the table shows moving. The page fault alone, Option C, ignores that the other two are also caused by the instruction itself.

### 17. B

Limited direct execution depends on the kernel preparing everything before handing over. Here a tick could arrive between steps 2 and 3, when the CPU would look up a handler in a table that has not been installed, and the machine would fault in kernel mode with nowhere to go. The safe order installs the table first. Option C runs the process before the kernel is ready to regain control. Options D and A also give a user program a job that is privileged and belongs to the kernel.

### 18. C

In the cooperative version A yields at 2 ms, then B starts and never gives the CPU back, so the kernel regains control once and C is starved. In the timer version there are ticks at 4, 8, up to 100 ms, which is 25. Each one gives the kernel a chance to switch, whatever B does. Option A assumes B yields, and Option D confuses the 4 ms period with a 1 ms one. Option B gives the cooperative kernel a clock it does not have.

### 19. B

There are 900 interrupts that do not switch, costing 900 × 380 = 342,000 cycles, and 100 that do, costing 100 × 620 = 62,000. The total is 404,000. Option A assumes every tick switches, and Option C ignores the switch cost entirely. Option D counts the 240 switching cycles twice. Most timer interrupts return to the same process, and that is why the cost per tick is much lower than the cost per switch.

### 20. A

The overhead is 30 µs divided by the period. At 2 ms that is 1.5%, which is under 2%, and the wait of 2 ms is under 5 ms, so both requirements hold. At 1 ms the overhead is 3%, over the limit. At 8 ms and 16 ms the overhead is lower, but the wait is longer than 5 ms. Option C meets the wait requirement but breaks the overhead limit, and Options B and D do the opposite. A faster timer buys responsiveness and costs CPU time, and a design has to find the period in between.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Library-versus-kernel counting | 1 |
| Raw register interpretation | 2 |
| Crossing classification | 3 |
| Descriptor-table reasoning | 4 |
| Range validation | 5 |
| Sequence reconstruction | 6 |
| Dispatch-table bounds | 7 |
| Crossing-cost computation | 8 |
| Handler-split analysis | 9 |
| Evidence interpretation | 10 |
| Accounting computation | 11 |
| Latency computation | 12 |
| Saved program counter derivation | 13 |
| Fault classification | 14 |
| Crash-report interpretation | 15 |
| Evidence classification | 16 |
| Boot-order diagnosis | 17 |
| Cooperative versus preemptive count | 18 |
| Cycle computation | 19 |
| Constraint satisfaction | 20 |

## Unit 2 Topic Coverage

| Unit 2 topic | Questions |
|---|---|
| 1 System Calls: The Application's Interface to the Kernel | 1, 3, 4, 8 |
| 2 How a System Call Actually Executes | 2, 3, 5, 6, 7, 8 |
| 3 Interrupts: How Hardware Gets the CPU's Attention | 9, 10, 11, 12, 16, 20 |
| 4 Traps, Exceptions and Faults | 13, 14, 15, 16 |
| 5 Limited Direct Execution: How the OS Stays in Control | 11, 17, 18, 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 2 questions
- Intermediate: 10 questions
- Advanced: 8 questions
- Correct option A: 5 questions (2, 7, 9, 13, 20)
- Correct option B: 5 questions (3, 12, 15, 17, 19)
- Correct option C: 5 questions (1, 4, 6, 10, 18)
- Correct option D: 5 questions (5, 8, 11, 14, 16)
- Longest consecutive run of one correct letter: 1
