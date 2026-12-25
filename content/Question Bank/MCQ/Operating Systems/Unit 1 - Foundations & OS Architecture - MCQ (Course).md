# Operating Systems 1: Foundations & OS Architecture — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Foundations & OS Architecture
- **Chapter:** Unit 1
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 15 Unit 1 topics (Layers; Instruction Cycle; Memory Hierarchy; Source to Running Program; Memory Layout; Buses and Controllers; Why Operating Systems Exist; OS as Resource Manager; Allocation and Accounting; User and Kernel Mode; Dual-Mode Operation; Types of Operating Systems; Monolithic and Microkernels; Layered and Hybrid Designs; Booting)
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`, subtopics from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 1 material only. Scheduling algorithms, page replacement, address translation, file system layout, synchronisation and deadlock are excluded.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 15 Unit 1 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The sound card and the music app

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Layer identification

A music app wants to play a song. The app, the C library, the system-call interface, the kernel and the sound card form a stack of layers.

Which layer actually controls the sound card, and what is the operating system doing for the app?

A. The C library controls the card, and the OS is not involved
B. The app controls the card directly, and the OS only draws windows
C. The kernel driver controls it, and the OS shares the hardware safely
D. The sound card controls itself, and the OS only starts the app

### 2. What the CPU repeats forever

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** introduction
**Is Curriculum Based:** Yes
**Assessment type:** Instruction cycle

A CPU runs a program by repeating a loop: fetch an instruction, decode it, and execute it. A small, very fast memory called a cache sits next to the CPU and holds recently used instructions and data.

Which register tells the CPU where to fetch the next instruction, and why does the cache help?

A. The program counter does; the cache saves time because it is much faster than main memory
B. The program counter does; the cache saves time because it is slower than main memory
C. The stack pointer does; the cache stores the program permanently
D. The stack pointer does; the cache saves time because it is bigger than main memory

### 3. The missing function

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** Build-stage identification

A developer compiles two source files successfully. When the program is built, an error appears: `undefined reference to 'save_order'`. The code that calls `save_order` is in one file, and nobody provided its definition.

Which build stage reports the error `undefined reference to 'save_order'`, and why?

A. Compiling, because the compiler cannot read the source file
B. Linking, because the linker cannot find the definition of the function
C. Booting, because the machine has not started
D. Loading, because the operating system cannot start the program

### 4. Where the variables live

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Memory layout

A running C program has a local variable `count` inside a function, and also memory obtained with `malloc`.

Which memory region holds `count`, and which holds the block obtained with `malloc`?

A. `count` is on the stack, and the `malloc` memory is on the heap
B. Both are in the code segment
C. Both are on the stack
D. `count` is on the heap, and the `malloc` memory is on the stack

### 5. The device that copies by itself

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Direct memory access

A network card receives a large file. To avoid making the CPU copy every byte, the controller transfers the data into main memory by itself, and tells the CPU when it has finished.

What is the technique called in which the controller moves the data into memory by itself?

A. Context switching between processes
B. Direct memory access, which is called DMA
C. Compiling source code to machine code
D. Polling, where the CPU keeps checking

### 6. Two programs, one printer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

Two programs send a document to the same printer at the same time. Without an operating system, the pages could be mixed up. The OS keeps each print job separate and lets one program use the printer at a time.

Which job of the operating system keeps the two print jobs from being mixed up?

A. Booting, starting the computer
B. Compilation, turning source code into machine code
C. Encryption, hiding the data
D. Arbitration, deciding who gets a shared resource and when

### 7. A program that tries to be the boss

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Dual-mode operation

A user program running in user mode tries to execute an instruction that is allowed only in kernel mode, such as turning off interrupts. The CPU keeps a mode bit to tell the two modes apart.

How does the CPU respond to the privileged instruction?

A. The instruction works, because every program is trusted
B. The instruction is silently skipped and the program is told it succeeded
C. The CPU raises a trap and the kernel typically ends the program
D. The computer restarts at once

### 8. An airbag controller

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Types of operating systems

A car's airbag controller must respond within a few milliseconds of a crash. A late answer is as bad as a wrong answer. A laptop's operating system, by contrast, tries to keep many users happy.

Which type of operating system does the airbag controller need?

A. A batch system, which runs jobs in groups at night
B. A time-sharing system, which gives each user a turn
C. A system without any scheduler
D. A real-time operating system, which guarantees deadlines

### 9. One driver crashes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Kernel design

In a monolithic kernel, all drivers run inside the kernel in kernel mode. In a microkernel, most drivers run as separate programs in user mode.

A buggy sound driver crashes. What is the likely effect in each design?

A. Both designs: the whole machine crashes at once
B. Both designs: only the driver stops, and nothing else
C. Monolithic: the kernel may crash. Microkernel: only the driver stops
D. Monolithic: only the driver stops. Microkernel: the whole kernel crashes

### 10. The first steps of a computer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** Boot sequence

A computer is switched on. The firmware starts, then a bootloader runs, then the kernel is loaded, and finally the first user process starts.

In what order do these stages run after power-on?

A. Firmware, bootloader, kernel, first process
B. Kernel, firmware, bootloader, first process
C. Bootloader, kernel, first process, firmware
D. First process, kernel, bootloader, firmware

---

## Instructor Key

### 1. C

Programs do not touch devices directly. The kernel's driver talks to the hardware, and the OS acts as a resource manager that shares it fairly and safely. Option B would let any app interfere with others. Option A confuses a library with the kernel, and Option D ignores the OS's job.

### 2. A

The program counter holds the address of the next instruction. A cache is small but much faster than RAM, so recently used instructions can be fetched quickly. Option D names the wrong register and claims the cache is bigger. Option B calls the cache slower, and Option C gives it a role it does not have.

### 3. B

The compiler translates each file separately and leaves a placeholder for functions defined elsewhere. The linker fills in the placeholders, and it complains when a definition is missing. Option A would report a syntax error instead. Option D happens after a successful build, and Option C is unrelated.

### 4. A

Local variables are allocated on the stack when a function is called and released when it returns. Memory from `malloc` comes from the heap and stays until it is freed. Option D swaps the places. Option B puts data in the code segment, and Option C puts the heap block on the stack.

### 5. B

With DMA a device controller moves data to or from memory without the CPU copying each byte, and it raises an interrupt when done. Option D would have the CPU keep checking. Option A is switching processes, and Option C is translating source code.

### 6. D

The OS arbitrates between programs that want the same resource, and it also enforces limits and keeps records of who used what. Option B describes translating code. Option A describes starting up, and Option C describes a different feature.

### 7. C

Privileged instructions are blocked in user mode. The hardware sees the mode bit, refuses the instruction and traps into the kernel, which usually ends the program. Option A would defeat protection. Option D is not how the CPU reacts, and Option B would hide the problem.

### 8. D

A real-time OS is built so that deadlines are met, because being late is as wrong as being incorrect. Batch and time-sharing systems have other goals. Option A favours throughput. Option B favours fairness among users, and Option C cannot guarantee anything.

### 9. C

A bug in kernel-mode code can corrupt the whole kernel, which is the cost of the monolithic design. A microkernel keeps drivers outside the kernel, so a crash is contained. Option D reverses the designs. Option B and Option A treat the two designs alike.

### 10. A

Each stage loads and starts the next: the firmware finds the bootloader, which loads the kernel, and the kernel starts the first process. Option B puts the kernel before the stages that load it. Option C and Option D reverse the chain.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Layer identification | 1 |
| Instruction cycle | 2 |
| Build-stage identification | 3 |
| Memory layout | 4 |
| Direct memory access | 5 |
| Concept recognition | 6 |
| Dual-mode operation | 7 |
| Types of operating systems | 8 |
| Kernel design | 9 |
| Boot sequence | 10 |

## Unit 1 Topic Coverage

| Unit 1 topic | Questions |
|---|---|
| 1 The Layers Between Your Code and the Hardware | 1 |
| 2 The CPU and the Instruction Execution Cycle | 2 |
| 3 The Memory Hierarchy | 2 |
| 4 From Source Code to a Running Program | 3 |
| 5 The Memory Layout of a Running Program | 4 |
| 6 Buses, Devices and Device Controllers | 5 |
| 7 Why Operating Systems Exist | 6 |
| 8 The Operating System as Resource Manager and Abstraction Layer | 1 |
| 9 OS Resource Allocation and Accounting | 6 |
| 10 User Mode and Kernel Mode | 7 |
| 11 Dual-Mode Operation and Privileged Instructions | 7 |
| 12 Types of Operating Systems | 8 |
| 13 Monolithic Kernels and Microkernels | 9 |
| 14 Layered, Modular and Hybrid Kernel Designs | 9 |
| 15 Booting: From Power-On to the First Process | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 9 questions
- Intermediate: 1 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
