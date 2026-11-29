# Operating Systems 1: Foundations & OS Architecture — 20 Higher-Order MCQs (Backup)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Foundations & OS Architecture
- **Chapter:** Unit 1
- **Scope:** All 15 Unit 1 topics. Every scenario, trace and table here is distinct from the 10 course questions.
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`, subtopics from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** No
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, segment or stage represents. Tracing questions show the starting state, the mode or trust level where it matters, and every step in time order.
- **Evidence rule:** Students never need to invent an unstated cycle count, hit rate, privilege level, trust level, symbol table entry or starting mode.
- **Scope guard:** Unit 1 material only. Scheduling algorithms, page replacement, address translation, file system layout, synchronisation and deadlock are excluded.
- **Answer-quality controls:** A/B/C/D each correct exactly 5 times; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** All 15 Unit 1 topics appear; the heavier topics appear twice.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Three components, one privilege boundary between them

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** No
**Assessment type:** Privilege-boundary classification

A content delivery operator's monitoring tool lists the components involved in serving one HTTP request.

| Component | What it is |
|---|---|
| `nginx` | The web server process |
| `libssl` | A shared library `nginx` links against |
| TCP/IP stack | Networking code inside the kernel |
| `e1000e` | The network card's device driver |

Which components run with the processor in user mode?

A. `nginx` only, because a linked library always executes with kernel privilege
B. `nginx`, `libssl` and the TCP/IP stack; only the device driver is privileged
C. `nginx` and `libssl`, because a library runs inside the calling process
D. None of them, because serving a network request is wholly a kernel activity

### 2. Where a pointer came from

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** No
**Assessment type:** Address-to-region mapping

A games publisher's crash-triage engineer prints the memory map of a stopped process. Each region runs from its start address up to but not including its end address.

| Region | Start | End | Permissions |
|---|---|---|---|
| text | `0x400000` | `0x401000` | r-x |
| data | `0x600000` | `0x601000` | rw- |
| heap | `0x601000` | `0x622000` | rw- |
| stack | `0x7ffd0000` | `0x7fff0000` | rw- |

A local variable holds the pointer value `0x610a40`. Where does it point, and what does that say about its origin?

A. The heap; it was handed out by an allocator while the program was running
B. The data segment; it is a global that carried an initialiser in the source
C. The text segment; the address falls inside the loaded executable image
D. The stack; the address belongs to the frame of the running function

### 3. Why there are four levels and not one

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** No
**Assessment type:** Hierarchy property statement

A procurement team is ordering workstations in bulk and compares the datasheet, which lists four storage levels, fastest first.

| Level | Typical capacity | Typical access time |
|---|---:|---:|
| P | 64 B | 0.3 ns |
| Q | 32 KB | 1 ns |
| R | 16 GB | 80 ns |
| S | 1 TB | 100,000 ns |

What happens to capacity and to speed as you go down the four levels, and why?

A. Both capacity and speed rise together, limited only by space on the board
B. Each level holds a copy of everything in the level above it, and nothing else
C. Speed falls by a constant factor per level, which is why exactly four are used
D. Capacity rises as speed falls, because faster storage costs more per byte

### 4. Reading a controller without reading the device

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** No
**Assessment type:** Status-register decoding

A storage appliance stalls intermittently, and the driver author reads the controller's 8-bit status register at the moment it happens, getting the value 5. The controller documents its bits as follows, with bit 0 the least significant.

| Bit | Meaning when set |
|---:|---|
| 0 | Ready to transfer |
| 1 | Error on last operation |
| 2 | Interrupt pending |
| 3 | Busy |

Which conditions does the controller currently report?

A. Error and busy, so the driver must reset the controller before retrying
B. Ready and interrupt pending, with no error reported and not busy
C. Ready only, because bit 2 is reserved and always reads back as set
D. Busy and error, so the last transfer has to be issued a second time

### 5. Switching for a person rather than for a queue

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** No
**Assessment type:** System-class identification

A tender response describes three systems without naming their class, and the evaluation panel has to classify each one before scoring.

| System | Response requirement | Jobs in memory | Switches away from a job when |
|---|---|---:|---|
| K | A guaranteed 2 ms, every time | 1 | An external event arrives |
| L | Fast enough that a user feels no wait | many | A timer fires, or the job blocks |
| M | None stated; throughput is what matters | many | The job blocks on I/O |

Which system is time-sharing, and what identifies it?

A. L, because it also switches on a timer, which is what keeps users interactive
B. K, because a guaranteed response time is what an interactive user needs
C. M, because keeping many jobs resident is the definition of time-sharing
D. All three, since each one keeps at least one job resident in memory

### 6. Gigahertz is not the answer on its own

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** No
**Assessment type:** Execution-time computation

A telecom vendor quotes a 2 GHz processor for a packet-inspection appliance. The customer's acceptance benchmark has the instruction mix below.

| Instruction class | Count | Cycles each |
|---|---:|---:|
| ALU | 2,000,000,000 | 1 |
| Load | 1,000,000,000 | 4 |
| Branch | 1,000,000,000 | 2 |

How long does the program take, and what is its effective cycles per instruction?

A. 2.0 seconds, at an effective 2.00 cycles per instruction
B. 4.0 seconds, at an effective 1.00 cycle per instruction
C. 4.0 seconds, at an effective 2.00 cycles per instruction
D. 8.0 seconds, at an effective 2.00 cycles per instruction

### 7. The stage that notices a missing body

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-design-and-implementation
**Is Curriculum Based:** No
**Assessment type:** Build-stage attribution

An automotive supplier's build pipeline runs through four stages in order.

| Stage | What it reads | What it produces |
|---|---|---|
| Preprocess | `main.c` and its headers | Expanded source |
| Compile | Expanded source, one file at a time | `main.o` |
| Link | All `.o` files together | `app` |
| Load | `app` | A running process |

A programmer declares `int checksum(char *);` in a header, calls it from `main.c`, and never writes its body anywhere. At which stage does this first become an error, and why there?

A. Compile, because the compiler checks that each function it calls has a body
B. Link, because only the linker sees all object files and finds no definition
C. Preprocess, because the header is expanded before any code is generated
D. Load, because `checksum` has no address until the program is actually run

### 8. Two programs, one printer, one overlap

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** introduction
**Is Curriculum Based:** No
**Assessment type:** Exclusive-claim conflict detection

A photo lab produced a batch of prints with images from different orders interleaved. The audit tool logs exclusive device claims made on the machine, which has no arbitration layer. A claim runs from its start time up to but not including its end time.

| Program | Device | From | To |
|---|---|---:|---:|
| `render` | printer | 0 | 100 |
| `report` | printer | 90 | 150 |
| `backup` | tape | 0 | 50 |
| `audit` | tape | 50 | 90 |

How many conflicts does the log contain, and where?

A. Two conflicts, one on each device, arising at times 90 and 50 respectively
B. None, because each device is claimed by two programs at separate times
C. One, on the tape, because `backup` and `audit` both include the instant 50
D. One, on the printer; the two tape claims touch at 50 but do not overlap

### 9. The number the kernel hands back

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-services
**Is Curriculum Based:** No
**Assessment type:** Descriptor-table tracing

A bank's log-shipping daemon writes to the wrong file after a reconnect, and the vendor blames the operating system. A freshly started Unix process already holds descriptors 0, 1 and 2 for standard input, output and error. It then performs the operations below in order. Each `open` is granted the lowest-numbered free descriptor.

| Step | Operation | Descriptor returned |
|---:|---|---|
| 1 | `open("a.txt")` | 3 |
| 2 | `open("b.txt")` | 4 |
| 3 | `close(3)` | — |
| 4 | `open("c.txt")` | ? |

What does step 4 return, and what rule decides it?

A. 3, because the table always hands out the lowest-numbered free descriptor
B. 5, because a descriptor number is never reused for the life of the process
C. 4, because the most recently freed slot is the last one handed out again
D. 6, because closing a descriptor leaves a gap the allocator always skips

### 10. One bill, two kinds of workload

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** No
**Assessment type:** Resource-accounting computation

A research institute's shared cluster charges ₹0.50 per CPU-second, ₹0.01 per MB-second of resident memory, and ₹0.002 per I/O operation. A batch job holds its memory only while it is running; a time-sharing session holds memory for the whole wall-clock session and is charged for I/O separately.

| User | Type | CPU seconds | Memory | Wall-clock | I/O ops |
|---:|---|---:|---:|---:|---:|
| 1 | batch | 20 | 512 MB | 60 s | 100 |
| 1 | timeshare | 10 | 256 MB | 120 s | 400 |

What is user 1 charged in total?

A. ₹117.40
B. ₹313.00
C. ₹425.40
D. ₹620.80

### 11. Where the time actually went

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** No
**Assessment type:** Mode-time accounting

A trading firm is hunting a latency spike, and a tracer records every mode transition of the affected thread during a 1000 ms run. The thread starts in user mode at time 0 and the run ends at 1000 ms.

| Time | Transition |
|---:|---|
| 100 ms | `SYSCALL` — enters kernel mode |
| 110 ms | `RETURN` — back to user mode |
| 200 ms | `SYSCALL` — enters kernel mode |
| 800 ms | `RETURN` — back to user mode |
| 900 ms | `SYSCALL` — enters kernel mode |
| 950 ms | `RETURN` — back to user mode |

What percentage of the run was spent in kernel mode?

A. 34.0%
B. 50.0%
C. 60.0%
D. 66.0%

### 12. The one operation nobody has to ask permission for

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** No
**Assessment type:** Privilege requirement discrimination

A sandbox vendor is documenting what its guest code can do unaided. A program running in user mode attempts each of the operations below. Exactly one completes without the kernel being involved at all. Which one?

A. Masking the timer interrupt so that its own loop will not be preempted
B. Computing a SHA-256 digest over a buffer the program already allocated
C. Writing a sector number into the disk controller's command register
D. Adding one new mapping to the page table belonging to this process

### 13. The same bug, two very different Tuesdays

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** No
**Assessment type:** Architecture inference from failure

The same faulty graphics driver, dereferencing the same null pointer, is run on two machines.

| Machine | Where the driver runs | What happened when it faulted |
|---|---|---|
| A | Inside the kernel's address space | The entire system froze and needed a reset |
| B | As an ordinary user-mode server | The display stopped; the shell kept running |

What does this difference most directly demonstrate?

A. A puts the driver inside the protection boundary and B outside it, and that boundary contained the fault
B. B is the monolithic design, and monolithic kernels isolate faulty drivers better than microkernels do
C. A has no memory protection of any kind, which is the only reason the whole machine stopped
D. B's driver was built with different compiler flags, so the null dereference was caught before it ran

### 14. Calls that point the wrong way

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** No
**Assessment type:** Layering-rule violation counting

A kernel supplier's documentation claims a strictly layered design, in which a component may call only components at a strictly lower layer number. An integrator is checking a captured call trace against that claim.

| Component | Layer |
|---|---:|
| `app` | 3 |
| `fs` | 2 |
| `disk` | 1 |

| Step | Caller | Callee |
|---:|---|---|
| 1 | `app` | `fs` |
| 2 | `fs` | `disk` |
| 3 | `disk` | `fs` |
| 4 | `fs` | `app` |
| 5 | `fs` | `fs` |

How many steps violate the stated layering rule?

A. None; every step stays within the three documented layers
B. One; only step 3 calls from a lower layer up to a higher one
C. Two; steps 3 and 4 both call upward through the layering
D. Three; steps 3, 4 and 5 all fail the strictly-lower requirement

### 15. Everything at once, except what has to wait

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** No
**Assessment type:** Parallel-boot critical path

A kiosk manufacturer needs its terminals usable sooner after a power cut. The service manager starts each boot unit the moment all of its dependencies have finished, with no limit on how many may run at once.

| Unit | Duration | Waits for |
|---|---:|---|
| `fw` | 10 ms | — |
| `bl` | 20 ms | `fw` |
| `kern` | 100 ms | `bl` |
| `udev` | 30 ms | `kern` |
| `netd` | 30 ms | `kern` |

How long before every unit has finished?

A. 190 ms
B. 130 ms
C. 160 ms
D. 100 ms

### 16. The same bytes, in the wrong order

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** No
**Assessment type:** Locality analysis

A numerical library ships two implementations of the same routine and one is several times slower. Both read eight integers from the same array on a machine whose memory moves data in 64-byte blocks. Both execute the same number of instructions, but the second runs several times slower.

| Loop | Addresses touched, in order |
|---|---|
| P | 0, 8, 16, 24, 32, 40, 48, 56 |
| Q | 0, 512, 64, 576, 128, 640, 192, 704 |

How many distinct 64-byte blocks does each loop touch, and what does that explain?

A. 1 and 4; loop Q spans four blocks, so it pays four times the transfer cost
B. 1 and 8; loop Q needs a fresh block for every access, so nothing is reused
C. 8 and 8; both touch the same count, so block count cannot be the cause
D. 4 and 8; loop P reuses blocks in pairs while loop Q reuses none at all

### 17. As deep as it ever got

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** No
**Assessment type:** Stack-frame layout computation

A satellite payload's flight software must declare a worst-case stack figure before launch. On this machine every stack frame is a fixed 64-byte saved-register area plus the function's locals rounded up to a multiple of 32 bytes.

| Step | Event | Locals |
|---:|---|---:|
| 1 | enter `main` | 100 B |
| 2 | enter `read` | 33 B |
| 3 | leave `read` | — |
| 4 | enter `write` | 64 B |
| 5 | enter `flush` | 1 B |
| 6 | leave `flush` | — |
| 7 | leave `write` | — |
| 8 | leave `main` | — |

What is the largest the stack ever gets, and how many frames are on it then?

A. 298 bytes, with 3 frames on the stack
B. 352 bytes, with 2 frames on the stack
C. 416 bytes, with 3 frames on the stack
D. 448 bytes, with 3 frames on the stack

### 18. A million doors, or one

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** No
**Assessment type:** System-call overhead computation

A log-ingestion service was rewritten to buffer its writes and got far faster than the team expected. It writes one million bytes to a file two different ways. Entering and leaving the kernel costs a fixed 1000 cycles per system call, and moving data costs 2 cycles per byte under either approach.

| Approach | System calls | Bytes per call |
|---|---:|---:|
| Unbuffered | 1,000,000 | 1 |
| Buffered | 1 | 1,000,000 |

What does each approach cost, and what is the ratio between them?

A. 1,002,000,000 against 2,001,000 cycles, a ratio of about 500 to 1
B. 1,002,000,000 against 1,000,000 cycles, a ratio of about 1000 to 1
C. 2,000,000 against 2,001,000 cycles, which is essentially no difference
D. 1,000,000,000 against 2,000,000 cycles, a ratio of about 500 to 1

### 19. A load order that cannot exist

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** No
**Assessment type:** Dependency-cycle detection

A router vendor's image stopped booting after one module was added to the manifest. The modular kernel loads each module only after every module it depends on is already loaded.

| Module | Must be loaded after |
|---|---|
| `a` | — |
| `b` | `a`, `d` |
| `c` | `b` |
| `d` | `c` |

Can the loader find a valid order?

A. Yes; loading `a`, `b`, `c`, `d` in that order meets every stated dependency
B. No; `b`, `c` and `d` wait on each other in a cycle, though `a` could load
C. No; `a` lists no dependencies, which leaves the loader with no place to start
D. Yes, if the order is reversed to `d`, `c`, `b`, `a` so each waits on the next

### 20. Wrong once, wrong for ever

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** No
**Assessment type:** Measurement-chain divergence

A payment terminal fleet is being checked against its sealed reference. The secure-boot register starts at 0 and is extended once per stage as `r ← (31 × r + v) mod 1000003`, where `v` is the value measured at that stage. The vendor's reference list records what the register should read after each stage. The replay always runs all three stages.

| Stage | Value measured | Reference expects |
|---:|---:|---:|
| 1 | 17 | 17 |
| 2 | 43 | 569 |
| 3 | 99 | 17,738 |

Where does the boot first diverge from the reference, and what does the register finally read?

A. Stage 1; the register never matched the reference at any point in the chain
B. Stage 3; the first two stages agree and only the last measurement fails
C. No stage diverges; the register tracks the reference and ends at 17,738
D. Stage 2; every later value is wrong too, and the register ends at 17,769

---

## Instructor Key

### 1. C

A shared library is not a privileged component — it is ordinary code linked into the process and executing with exactly the process's privileges, which is why `libssl` sits in user mode alongside `nginx`. The TCP/IP stack and the driver both live in the kernel. Option B is the tempting one, because the networking stack genuinely is part of the request's path, but "on the path" and "in the process" are different claims: `nginx` reaches the stack only by trapping into the kernel.

### 2. A

`0x610a40` falls between `0x601000` and `0x622000`, which is the heap, so the value came from an allocator call made while the program ran. The data answer is tempting because data and heap are adjacent and carry identical `rw-` permissions — the permissions column deliberately cannot separate them, and only the address range can. That is exactly the discrimination a debugging session demands: knowing a pointer is writable says nothing about whether it must be freed.

### 3. D

Cost per byte drives the whole arrangement. Each level down is cheaper per byte and therefore affordable in greater quantity, and slower as a direct consequence of the technology that makes it cheap. Option B describes strict inclusion, which some cache hierarchies do enforce between adjacent levels but which is nowhere near true across this table — 1 TB of disk plainly is not a copy of 16 GB of RAM. Option A inverts the relationship the table itself shows, and the factors between levels here are roughly 3, 80 and 1250, nothing like constant.

### 4. B

Five is `0101` in binary, so bits 0 and 2 are set and bits 1 and 3 are clear: ready to transfer and an interrupt pending, with no error and not busy. The value has to be taken apart bit by bit, which is the point — a controller register is a packed set of independent flags, not a number with one meaning. Option C is the trap for anyone who reads the 5 as "five" and looks for a single condition rather than masking each bit in turn.

### 5. A

Both L and M keep several jobs resident and both switch away from a blocked job, so residency and blocking cannot tell them apart — which is what makes option C wrong despite sounding like a definition. The separator is the timer: L switches even when the running job has not blocked, which bounds how long any user waits and is what makes the system feel interactive. K is hard real-time, offering a guarantee rather than responsiveness, and M is multiprogrammed batch.

### 6. C

Total cycles are 2 × 10⁹ × 1 + 1 × 10⁹ × 4 + 1 × 10⁹ × 2 = 8 × 10⁹, which at 2 × 10⁹ cycles per second is 4.0 seconds. There are 4 × 10⁹ instructions, so the effective CPI is 2.00. Option A is the slip almost everyone makes first: dividing 4 × 10⁹ instructions by 2 GHz gives 2.0 seconds, which silently assumes one cycle per instruction — and the option quotes the correct CPI beside the wrong time, which is the contradiction the student has to catch.

### 7. B

The compiler works on one translation unit at a time. A declaration is a promise about the call's shape, and the compiler has no way to check whether a body exists in some other file, so it emits a reference and moves on. Only the linker sees every object file at once, and only it can conclude that nothing defines `checksum`. Option A is tempting because this is a programmer's mistake at compile time in the everyday sense, but attributing it to the compile stage misreads what separate compilation means.

### 8. D

The printer claims overlap: `render` holds it until 100 and `report` starts at 90, so between 90 and 100 both believe they own it. The tape claims are the near-miss — `backup` runs up to but not including 50, and `audit` starts at 50, so they touch without ever coinciding. Option C is the trap, and it catches anyone who tests for overlap with a non-strict comparison; the half-open convention is stated in the stem precisely because that boundary is where the bug lives in real code.

### 9. A

Descriptor 3 was freed at step 3 and is the lowest free number when step 4 runs, so step 4 returns 3. This is not an implementation detail but a guarantee of the standard, and a great deal of Unix plumbing depends on it — closing descriptor 1 and immediately opening a file is how output redirection works. Option B is tempting because monotonically increasing handles are how many other systems behave, but a descriptor is an index into a table, not a serial number.

### 10. C

The batch job holds 512 MB for its 20 CPU-seconds: 20 × 0.50 + 512 × 20 × 0.01 = 10 + 102.40 = ₹112.40, with no I/O charge. The time-sharing session holds 256 MB for the full 120-second wall-clock: 10 × 0.50 + 256 × 120 × 0.01 + 400 × 0.002 = 5 + 307.20 + 0.80 = ₹313.00. Together that is ₹425.40. Option A is what you get by billing the time-sharing memory against CPU seconds instead of wall-clock, which is exactly the distinction between the two system types.

### 11. D

Kernel intervals are 100 to 110, 200 to 800, and 900 to 950: 10 + 600 + 50 = 660 ms of 1000, or 66.0%. The tempting error is counting transitions rather than durations — there are three excursions into the kernel and three back, which invites a guess near half, and option B sits there for exactly that guess. What matters is how long each excursion lasted, not how many there were; one of the three accounts for more time than the whole rest of the run.

### 12. B

Hashing a buffer the program already owns uses unprivileged instructions on already-mapped memory, so the kernel never learns it happened. Every other option touches state shared across the machine: the timer decides when this program loses the CPU, the controller register drives hardware other processes depend on, and the page table defines what this process may address. Option D is the most tempting, because the page table genuinely does belong to this process — but a process allowed to edit its own mappings could map anybody's memory, which would end protection altogether.

### 13. A

The privilege boundary is the whole explanation. On machine A the driver shares the kernel's address space, so a bad pointer can corrupt the scheduler or the memory manager and there is nothing intact left to recover with. On machine B the driver is a process: the fault kills it, the kernel notices, and everything outside it carries on. Option B has the right mechanism attached to the wrong label — it is the microkernel that pushes drivers into user space. Both machines protect processes from each other; the point is that a kernel-mode driver is not on the protected side of that line.

### 14. D

Step 3 calls from layer 1 up to layer 2, step 4 from layer 2 up to layer 3, and step 5 from layer 2 to layer 2 — and "strictly lower" excludes equal, so a call to a peer breaks the rule as surely as a call upward. Three violations. Option C is the trap and catches most students: the two upward calls are obvious, while the same-layer call at step 5 looks harmless. It is not, and this is precisely why strict layering is hard to hold to in practice — peer calls within a layer are the first compromise real kernels make.

### 15. C

With unlimited parallelism the answer is the longest dependency chain, not the sum of the durations. `fw` → `bl` → `kern` is 130 ms, and then `udev` and `netd` both start at 130 and both take 30, finishing together at 160 ms. Option A, 190 ms, is the sum of every duration, which is what a student computes by assuming everything runs one after another — exactly the assumption a parallel service manager was built to break. `udev` and `netd` do not queue behind each other; nothing connects them.

### 16. B

Loop P's addresses 0 through 56 all divide into block 0, so one block is fetched and seven of the eight accesses are already paid for. Loop Q's addresses land in blocks 0, 8, 1, 9, 2, 10, 3 and 11 — eight distinct blocks for eight accesses, so nothing fetched is ever reused. That is the entire cost difference, and neither the instruction count nor the total memory touched differs at all. Option C is the tempting one for a student who counts addresses rather than dividing them by the block size.

### 17. C

Frames round up to a multiple of 32 and then add the fixed 64. `main` needs 64 + 128 = 192; `read` needs 64 + 64 = 128, giving 320; `read` leaves; `write` needs 64 + 64 = 128, giving 320 again; `flush` needs 64 + 32 = 96, giving 416 with `main`, `write` and `flush` all resident. The maximum is 416 bytes across 3 frames. Option A is what you get by summing the raw locals and forgetting both the rounding and the saved-register area, which together account for most of the real footprint.

### 18. A

The unbuffered approach pays 1000 cycles of overhead plus 2 cycles of transfer a million times over: 1,002,000,000 cycles. The buffered approach pays the overhead once and the same 2,000,000 cycles of transfer: 2,001,000. The ratio is roughly 500 to 1, and the transfer work is identical in both — every cycle of the difference is the fixed cost of crossing the boundary. Option D is the near-miss that drops the per-byte cost from the unbuffered figure; it lands on the same approximate ratio by coincidence, which is why the exact numbers have to be checked and not just the ratio.

### 19. B

Read the dependencies as a chain: `b` waits on `d`, `d` waits on `c`, and `c` waits on `b`. None of the three can ever be first, so no order exists and the load must be abandoned rather than half-attempted. `a` has no dependencies and could load, which is what makes option B precise rather than merely negative. Option A is the trap — the order `a`, `b`, `c`, `d` looks alphabetically natural and satisfies the `a` requirement, but it loads `b` before `d`, which `b` explicitly waits on.

### 20. D

Stage 1 gives 17, matching. Stage 2 gives 31 × 17 + 43 = 570, where the reference expects 569 — the first divergence. Because each extension folds in the previous register value, stage 3 then computes 31 × 570 + 99 = 17,769 rather than the expected 17,738, so it is wrong too. That irreversibility is the entire point of an extend-only register: one altered stage poisons every measurement after it and cannot be quietly put back. Option B is the trap for a student who checks only the final value and assumes a mismatch there means the fault was there.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Trace-and-diagnose (descriptor, mode, layering, measurement) | 9, 11, 14, 20 |
| Quantitative cost and time computation | 6, 10, 17, 18 |
| Classification against a stated rule | 1, 2, 4, 12 |
| Property and system-class identification | 3, 5, 13 |
| Conflict, cycle and critical-path detection | 8, 15, 19 |
| Attribution of a failure to the right build stage | 7 |
| Locality analysis | 16 |

## Unit 1 Topic Coverage

| Unit 1 topic | Question numbers |
|---|---|
| 1 The Layers Between Your Code and the Hardware | 1 |
| 2 The CPU and the Instruction Execution Cycle | 6 |
| 3 The Memory Hierarchy | 3, 16 |
| 4 From Source Code to a Running Program | 7 |
| 5 The Memory Layout of a Running Program | 2, 17 |
| 6 Buses, Devices and Device Controllers | 4 |
| 7 Why Operating Systems Exist | 8 |
| 8 The OS as Resource Manager and Abstraction Layer | 9 |
| 9 OS Resource Allocation and Accounting | 10 |
| 10 User Mode and Kernel Mode | 11 |
| 11 Dual-Mode Operation and Privileged Instructions | 12, 18 |
| 12 Types of Operating Systems | 5 |
| 13 Monolithic Kernels and Microkernels | 13, 19 |
| 14 Layered, Modular and Hybrid Kernel Designs | 14, 19 |
| 15 Booting: From Power-On to the First Process | 15, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions (1–5)
- Intermediate: 10 questions (6–15)
- Advanced: 5 questions (16–20)
- Correct option A: 5 questions (2, 5, 9, 13, 18)
- Correct option B: 5 questions (4, 7, 12, 16, 19)
- Correct option C: 5 questions (1, 6, 10, 15, 17)
- Correct option D: 5 questions (3, 8, 11, 14, 20)
- Longest consecutive run of one correct letter: 1
