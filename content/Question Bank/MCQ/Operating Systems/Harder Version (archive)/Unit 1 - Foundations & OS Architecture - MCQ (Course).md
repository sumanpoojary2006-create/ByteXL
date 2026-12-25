# Operating Systems 1: Foundations & OS Architecture — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Foundations & OS Architecture
- **Chapter:** Unit 1
- **Scope:** All 15 Unit 1 topics (Layers; Instruction Cycle; Memory Hierarchy; Source to Running Program; Memory Layout; Buses and Controllers; Why Operating Systems Exist; OS as Resource Manager; Allocation and Accounting; User and Kernel Mode; Dual-Mode Operation; Types of Operating Systems; Monolithic and Microkernels; Layered and Hybrid Designs; Booting)
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`, subtopics from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, segment or stage represents. Tracing questions show the starting state, the mode or trust level where it matters, and every step in time order.
- **Evidence rule:** Students never need to invent an unstated cycle count, hit rate, privilege level, trust level, symbol table entry or starting mode. Everything needed to answer is on the page.
- **Scope guard:** Unit 1 material only. Scheduling algorithms, page replacement, address translation, file system layout, synchronisation and deadlock are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 15 Unit 1 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The instruction that changes everything

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Layer-path tracing

A photo-processing service in Pune traces a single `fopen` call through its software stack. Each row is one step, in time order.

| Step | Component | Action |
|---:|---|---|
| 1 | `photo_tool` | Calls `fopen("/var/img/0417.jpg", "r")` |
| 2 | C library | Builds a `FILE` structure and marshals the arguments |
| 3 | C library | Executes the trap instruction |
| 4 | Kernel VFS | Resolves the path to an inode |
| 5 | ext4 driver | Requests logical block 90112 from the device |
| 6 | SATA controller | Returns the block contents |

At which step does the processor first leave user mode?

A. Step 2, because building a `FILE` structure allocates kernel memory
B. Step 3, because the trap is the instruction that raises the privilege level
C. Step 4, because path resolution is the first action requiring kernel data
D. Step 5, because only a driver is permitted to address the storage device

### 2. The cache that is searched even when it fails

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Hierarchy cost computation

A trading platform is choosing the server its matching engine will run on, and the candidate's memory hierarchy is measured. Each level is searched only after the level above it has missed, and main memory always hits.

| Level | Access time | Hit rate |
|---|---:|---:|
| L1 | 1 ns | 0.90 |
| L2 | 10 ns | 0.80 |
| Main memory | 100 ns | 1.00 |

What is the average time for one memory access?

A. 3.70 ns
B. 3.90 ns
C. 4.00 ns
D. 30.00 ns

### 3. Sized before the program ever runs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Segment classification

A medical device team is auditing a firmware image against a strict memory budget. The binary on disk is far smaller than the declarations below suggest, and somebody has to explain why before it is signed off.

```c
int counter = 7;                    /* W */
static char buf[4096];              /* X */

int main(void) {
    int i = 0;                      /* Y */
    char *p = malloc(1024);         /* Z */
    return 0;
}
```

Which pair occupies regions whose size is fixed when the binary is built, rather than while it runs?

A. W and X, because both are laid out by the compiler and linker
B. W and Y, because both are initialised to a value the compiler can see
C. X and Z, because both name a fixed byte count in the source
D. Y and Z, because both come into existence inside `main`

### 4. A handover that points the wrong way

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** Boot-chain tracing

A board vendor tests a firmware image. A stage runs for its full duration, then verifies the stage it hands to. Trust may only be handed downward: a stage may never hand control to a stage with a higher trust level than its own. A stage that fails still consumes its duration.

| Order | Stage | Duration | Hands to | Trust level | Signature |
|---:|---|---:|---|---:|---|
| 1 | firmware | 120 ms | bootloader | 3 | valid |
| 2 | bootloader | 400 ms | kernel | 2 | valid |
| 3 | kernel | 1500 ms | initrd | 1 | valid |
| 4 | initrd | 450 ms | none | 2 | valid |

What is the outcome of this boot?

A. It succeeds after 2470 ms; every signature is valid
B. It fails at stage 2 after 520 ms, because the bootloader is less trusted than the firmware
C. It fails at stage 4 after 2470 ms, because the final stage hands to nothing
D. It fails at stage 3 after 2020 ms, because the kernel hands upward in trust

### 5. Seven instructions, two refusals

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Mode and trap tracing

A verification team replays an instruction trace on a prototype board. The machine starts in user mode. `SYSCALL` enters kernel mode and `IRET` returns to user mode; both always execute. Any other privileged instruction executes normally in kernel mode, but in user mode the hardware raises a trap and the instruction does not execute.

| Step | Instruction | Privileged |
|---:|---|---|
| 1 | `ADD` | no |
| 2 | `CLI` | yes |
| 3 | `SYSCALL` | no |
| 4 | `CLI` | yes |
| 5 | `LOADPT` | yes |
| 6 | `IRET` | no |
| 7 | `SETTIMER` | yes |

How many traps are raised, and how many instructions actually execute?

A. 1 trap and 6 instructions executed
B. 3 traps and 4 instructions executed
C. 2 traps and 5 instructions executed
D. 2 traps and 7 instructions executed

### 6. Asking a question whose answer is always "not yet"

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Transfer-cost comparison

A monsoon sensor gateway in Kerala moves 512 bytes from a controller that delivers data in 128-byte blocks. The controller needs 1000 cycles to fill each block.

| Quantity | Value |
|---|---:|
| Bytes to transfer | 512 |
| Block size | 128 bytes |
| Controller fill time per block | 1000 cycles |
| Cycles between successive polls | 50 |
| Cost of one poll | 4 cycles |
| Cost per byte transferred | 2 cycles |
| Interrupt overhead per block | 300 cycles |

Under polling the CPU polls throughout each fill; under interrupts it pays the overhead once per block and nothing while waiting. Which scheme is cheaper here, and by how much?

A. Polling, by 880 cycles
B. Interrupts, by 880 cycles
C. Polling, by 1344 cycles
D. Interrupts, by 2224 cycles

### 7. Every reference matched, and it still will not link

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-design-and-implementation
**Is Curriculum Based:** Yes
**Assessment type:** Link-failure diagnosis

A Hyderabad firmware team's build fails at the link step. Each source file compiled cleanly on its own. The symbol tables of the three object files are below.

| Object file | Defines | References |
|---|---|---|
| `parse.o` | `parse_line` | `trim`, `log_error` |
| `util.o` | `trim`, `log_error` | — |
| `main.o` | `main`, `trim` | `parse_line` |

What does the linker report?

A. Undefined reference to `log_error`, which no object file defines
B. Undefined reference to `parse_line`, referenced before it is defined
C. Nothing; every reference is matched, so the link succeeds
D. Duplicate definition of `trim`, defined in two object files

### 8. The same call, at two very different prices

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Architecture cost comparison

An architecture team costs one file read under two candidate designs. The request always follows the same path: application → VFS → cache → driver.

| Call kind | Cost |
|---|---:|
| Both ends in kernel mode | 5 cycles |
| One end in kernel, one in user | 400 cycles |
| Both ends user-mode servers | 900 cycles |

| Component | Monolithic design | Microkernel design |
|---|---|---|
| application | user | user |
| VFS | kernel | user server |
| cache | kernel | user server |
| driver | kernel | kernel |

What does the path cost under each design?

A. 410 cycles and 1810 cycles, a difference of 1400 cycles
B. 410 cycles and 2200 cycles, a difference of 1790 cycles
C. 15 cycles and 2200 cycles, a difference of 2185 cycles
D. 1210 cycles and 2200 cycles, a difference of 990 cycles

### 9. Buying the second half of a percentage point

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Diminishing-returns judgment

A logistics company runs overnight route optimisation on a multiprogrammed batch machine. Each job spends half its life waiting for I/O, and jobs wait independently, so with `n` jobs resident the processor is idle only when all `n` are blocked at once.

| Quantity | Current | Proposed |
|---|---:|---:|
| Total memory | 1024 MB | 2048 MB |
| Memory per job | 256 MB | 256 MB |
| Jobs resident | 4 | 8 |
| I/O wait fraction per job | 0.50 | 0.50 |

Utilisation at 4 jobs is 93.75%. The centre is asked to approve doubling the memory. What does utilisation become, and what has the money bought?

A. 99.61%, a gain of 5.86 percentage points for twice the memory
B. 99.61%, a gain of 6.25 percentage points for twice the memory
C. 187.50%, because utilisation rises in proportion to the jobs resident
D. 93.75%, unchanged, because the I/O wait fraction per job did not change

### 10. Counting the loop the processor actually ran

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Instruction-cycle tracing

An emulator author is validating cycle counts against the reference machine, which has four registers, all starting at zero, and a program counter starting at instruction 0. `LOAD` costs 2 cycles, `ADD` and `SUB` cost 1, `HALT` costs 1, and `JMPZ` costs 3 cycles when the jump is taken and 2 when it is not. `JMPZ r k` jumps to instruction `k` only when register `r` holds zero.

| Address | Instruction | Meaning |
|---:|---|---|
| 0 | `LOAD 0 3` | R0 ← 3 |
| 1 | `LOAD 1 1` | R1 ← 1 |
| 2 | `SUB 0 1` | R0 ← R0 − R1 |
| 3 | `JMPZ 0 5` | jump to 5 if R0 is zero |
| 4 | `JMPZ 3 2` | jump to 2 if R3 is zero |
| 5 | `HALT` | stop |

How many cycles does this program consume before it halts?

A. 17 cycles; the `SUB` at address 2 runs twice
B. 19 cycles; the final `JMPZ` falls through and is not charged
C. 21 cycles; the `SUB` at address 2 runs three times
D. 24 cycles; every `JMPZ` is charged the taken cost of 3 cycles

---

## Instructor Key

### 1. B

Steps 1 and 2 are ordinary user-mode code — the C library is just a function the program called, and building a `FILE` structure allocates from the program's own heap. The trap at step 3 is the transition: it is the one instruction designed to be executed in user mode whose effect is to enter kernel mode at a fixed entry point the kernel chose. Step 4 is the tempting answer because path resolution really is the first step needing kernel data, but by then the privilege change has already happened — which is precisely why the kernel is able to do it.

### 2. C

L1 is searched on every access, so its 1 ns is paid 100 times out of 100: 1 + 0.10 × (10 + 0.20 × 100) = 1 + 0.10 × 30 = 4.00 ns. Option A, 3.70 ns, is the classic slip — weighting each level by the probability of *stopping* there rather than of *reaching* it, which quietly assumes a miss skips the level it missed in. Option B makes the same mistake one level down. Option D is the cost of a full miss and would only be the average if L1 and L2 never hit at all.

### 3. A

`counter` is an initialised global and goes to the data segment; `buf` is an uninitialised global and goes to bss. Both have their size fixed by the compiler and linker, which is why the loader knows exactly how much to reserve before the first instruction runs. `i` is a local on the stack frame and `p`'s 1024 bytes come from the heap — neither region has a size until the program is running. Option B is the tempting one, because `counter` and `i` really do share an initialiser, but an initialiser says what a variable holds, not where it lives.

### 4. D

Follow the chain: firmware at trust 3 hands to bootloader at trust 2, which is downward and legal; bootloader hands to kernel at trust 1, also legal. The kernel then hands to initrd at trust 2 — upward. That is privilege escalation, exactly what secure boot exists to stop, and the boot halts there having consumed 120 + 400 + 1500 = 2020 ms. Option A is the trap: every signature in the table really is valid, so a student checking only signatures concludes the boot succeeds. The trust column is doing the work here, not the signature column.

### 5. C

Walk it with the mode bit in hand. Step 1 executes in user mode. Step 2 is privileged in user mode, so it traps and does not execute — one trap. Step 3 executes and enters kernel mode. Steps 4 and 5 are privileged but now run in kernel mode, so both execute. Step 6 executes and returns to user mode. Step 7 is privileged in user mode again, so it traps — two traps. Five instructions executed, two traps. Option D is the tempting one: it counts every row as having executed, which is the assumption the trap mechanism exists to break.

### 6. A

Four blocks of 128 bytes. Each fill takes 1000 cycles and the CPU polls every 50, so 20 polls at 4 cycles is 80 cycles, plus 128 × 2 = 256 cycles of transfer, giving 336 per block and 1344 in total. Interrupts cost 300 + 256 = 556 per block, or 2224. Polling wins by 880 here — which surprises students taught that interrupts are always better. They are not: at 20 polls per block the spinning is cheap relative to a 300-cycle interrupt. Lengthen the fill time or shorten the poll interval and the answer flips, which is the real lesson.

### 7. D

Check both directions. Every reference is satisfied: `trim` and `log_error` are defined in `util.o`, and `parse_line` in `parse.o`. But `trim` is defined twice, in `util.o` and again in `main.o`, and the linker cannot choose between two bodies for one name. Option C is the trap, and a well-constructed one: a student who checks only the references column is entirely correct about that column and still gets the question wrong. Linking validates definitions as well as references, and a duplicate is as fatal as an absence.

### 8. B

Monolithic: application → VFS crosses the boundary once at 400, then VFS → cache and cache → driver are in-kernel calls at 5 each, totalling 410. Microkernel: application → VFS and VFS → cache are both user-to-user messages at 900 each, and cache → driver crosses into the kernel at 400, totalling 2200. The gap is 1790 cycles for the same logical work, and it buys the isolation that keeps a driver fault from taking down the machine. Option C forgets that the application itself is a user-mode process, so even the monolithic path pays one crossing.

### 9. A

At eight jobs the processor is idle only when all eight block together, which is 0.5⁸ = 0.0039, so utilisation is 99.61%. Doubling the memory therefore bought 99.61 − 93.75 = 5.86 percentage points. Option B is the near-miss that catches most students: 6.25 is 100 − 93.75, the distance to *perfect* utilisation, not the distance actually travelled. The point of the question is the shape of the curve — the first four jobs bought 93.75 points and the next four bought under six, which is why real machines stop raising the degree of multiprogramming long before utilisation reaches 100%.

### 10. C

R0 starts at 3 and `SUB` subtracts 1 each pass, so the loop runs three times, not twice — the third pass is the one that drives R0 to zero and makes the `JMPZ` at address 3 finally jump. Counting: 2 + 2 for the loads, then three passes of `SUB` (1) plus `JMPZ` at 3, plus the `JMPZ` at 4 on the first two passes only. That is 4 + (1+2+3) + (1+2+3) + (1+3) + 1 = 21. Option A is the trap: reasoning "R0 goes 3, 2, 1" and counting two subtractions misses that the loop must run once more to reach zero, which is the classic off-by-one in loop tracing.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Trace-and-diagnose (layer, mode, boot, instruction) | 1, 4, 5, 10 |
| Quantitative cost computation | 2, 6, 8 |
| Classification against a build-time versus run-time rule | 3 |
| Failure diagnosis from a symbol table | 7 |
| Trade-off and diminishing-returns judgment | 9 |

## Unit 1 Topic Coverage

| Unit 1 topic | Question |
|---|---|
| 1 The Layers Between Your Code and the Hardware | 1 |
| 2 The CPU and the Instruction Execution Cycle | 10 |
| 3 The Memory Hierarchy | 2 |
| 4 From Source Code to a Running Program | 7 |
| 5 The Memory Layout of a Running Program | 3 |
| 6 Buses, Devices and Device Controllers | 6 |
| 7 Why Operating Systems Exist | 10 |
| 8 The OS as Resource Manager and Abstraction Layer | 1 |
| 9 OS Resource Allocation and Accounting | 9 |
| 10 User Mode and Kernel Mode | 5 |
| 11 Dual-Mode Operation and Privileged Instructions | 5 |
| 12 Types of Operating Systems | 9 |
| 13 Monolithic Kernels and Microkernels | 8 |
| 14 Layered, Modular and Hybrid Kernel Designs | 8 |
| 15 Booting: From Power-On to the First Process | 4 |

## Difficulty and Answer-Key Balance

- Foundational: 2 questions (1, 3)
- Intermediate: 5 questions (2, 4, 5, 6, 7)
- Advanced: 3 questions (8, 9, 10)
- Correct option A: 3 questions (3, 6, 9)
- Correct option B: 2 questions (1, 8)
- Correct option C: 3 questions (2, 5, 10)
- Correct option D: 2 questions (4, 7)
- Longest consecutive run of one correct letter: 1
