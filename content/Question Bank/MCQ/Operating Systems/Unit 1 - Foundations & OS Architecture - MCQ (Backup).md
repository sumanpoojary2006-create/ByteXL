# Operating Systems 1: Foundations & OS Architecture — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 15 Unit 1 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Library call or system call?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Layer identification

A C program calls `printf` to show a message on the screen. The message finally reaches the screen through the kernel.

How does the message from `printf` reach the screen?

A. `printf` is a system call that talks to the screen hardware directly
B. `printf` is part of the kernel and runs in kernel mode
C. `printf` is a library function that uses a system call to ask the kernel to write
D. `printf` sends the message straight to the screen without any other layer

### 2. Which register points to the next instruction?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** introduction
**Is Curriculum Based:** Yes
**Assessment type:** Instruction cycle

A CPU repeats three steps for every instruction: fetch, decode and execute. During the fetch step the CPU must know where in memory the next instruction is.

Which register holds the address of the next instruction that the CPU will fetch?

A. The program counter
B. The mode bit
C. The data register
D. The stack pointer

### 3. Average memory time

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Hit-rate computation

A computer's cache gives the data in 1 ns when it has it, which happens 90% of the time. In the other 10% of the time the data comes from main memory in 100 ns, and the cache access time is not counted.

What is the average access time?

A. 100 ns
B. 10.9 ns
C. 50.5 ns
D. 1.0 ns

### 4. Stack or heap?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Memory layout

A function creates a small local array that is not needed after the function returns. Another part of the program creates a large table with `malloc` that must stay available until the program decides to free it.

Where is each best placed?

A. The local array on the stack, and the table on the heap
B. The local array on the heap, and the table on the stack
C. Both on the heap with no `free`
D. Both on the stack

### 5. Compile, link or load?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** Build stages

Three steps turn source code into a running program. One translates each source file into machine code, one joins the pieces and fills in the missing addresses, and one places the finished program into memory to be run.

Which names go with these steps, in that order?

A. Loading, compiling, linking
B. Linking, compiling, loading
C. Compiling, loading, linking
D. Compiling, linking, loading

### 6. The controller between CPU and device

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Device controllers

A keyboard does not connect to the CPU directly. A small piece of hardware called a device controller sits between them and has its own registers.

What is the controller's job?

A. It lets the CPU reach the device through its registers
B. It runs all of the user's programs for the computer
C. It stores the operating system for the computer
D. It decides which program is allowed to run

### 7. Reading a big file

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Direct memory access

A disk controller copies a 100 MB file into memory using DMA. During the copy the CPU keeps running other programs.

Why is DMA better than having the CPU copy every byte?

A. The file is made smaller during the copy
B. The data moves faster than the speed of the memory
C. The CPU never needs to know the transfer finished
D. The CPU can do other work while the controller moves data

### 8. Why have an operating system?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** introduction
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A company is about to run many programs on a single server. A new manager asks what problem the operating system solves.

What problem does the operating system solve for the company?

A. It makes the hardware itself much cheaper
B. It writes all of the programs for the company
C. It hides hardware details and shares the machine
D. It makes the programs themselves much smaller

### 9. A file instead of a disk block

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Abstraction

A programmer saves a document by calling `write` on a file. The programmer never needs to know which disk blocks are used or how the disk controller works.

Which operating-system idea lets the programmer write to a file without knowing which disk blocks are used?

A. Encryption, where the file is hidden from the owner
B. Arbitration, where the OS rejects the request
C. Compilation, where the file is converted to code
D. Abstraction, where the OS hides hardware details

### 10. Who used all the CPU?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-functions
**Is Curriculum Based:** Yes
**Assessment type:** Accounting

An administrator wants to find out which program has used the most CPU time over the past hour. The OS keeps records of the CPU time that each process has used.

What is the OS's record-keeping of each process's CPU use called?

A. Compiling
B. Accounting
C. Paging
D. Booting

### 11. What runs in kernel mode?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** User and kernel mode

A computer runs a web browser, a music player and the operating system's core code. Some of them run in kernel mode, and some run in user mode.

Which of these programs run in kernel mode, and which run in user mode?

A. The kernel runs in kernel mode; the apps run in user mode
B. Nothing at all ever runs in kernel mode
C. The browser runs in kernel mode, because it is large
D. Everything on the machine runs in kernel mode

### 12. Why a mode bit?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Dual-mode operation

A CPU has a mode bit that is 0 in kernel mode and 1 in user mode. Some instructions, such as changing the memory map, are privileged.

What is the purpose of the mode bit?

A. It makes all of the programs run faster
B. It lets the hardware block privileged ones
C. It stores the name of the running program
D. It counts how many programs are running now

### 13. The only way into the kernel

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-systems-operations
**Is Curriculum Based:** Yes
**Assessment type:** Mode change

A user program must be able to ask for kernel services such as reading a file, but it cannot simply switch itself into kernel mode.

How does the program safely enter the kernel?

A. By deleting the kernel from memory first
B. By setting the mode bit to 0 in its own code
C. By making a system call into a fixed kernel entry
D. By waiting until the computer restarts

### 14. Jobs all night

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Types of operating systems

A company runs its payroll jobs in groups overnight, with no user waiting for any output. The goal is to keep the expensive machine busy.

Which type of operating system suits this overnight payroll work, and why?

A. A real-time system
B. A batch system
C. A mobile system
D. A time-sharing system

### 15. Many users, one machine

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** computing-environments
**Is Curriculum Based:** Yes
**Assessment type:** Types of operating systems

A shared hosting server lets many users type commands at the same time. Each user gets a short turn of CPU time, so each feels that the machine is theirs alone.

Which type of operating system does this server use, and why?

A. A single-user system
B. A real-time system
C. A batch system
D. A time-sharing system

### 16. Why a microkernel is called small

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Kernel design

A microkernel keeps only a few essentials in kernel mode, such as basic scheduling and message passing. Things like file systems and device drivers run as separate user-mode programs.

What is the main advantage of keeping so little code in kernel mode?

A. A fault in a driver is less likely to bring down the kernel
B. It needs no messages between its separate parts
C. Every operation is always faster than in a monolithic kernel
D. It removes the need for having any kernel at all

### 17. Adding a driver without a reboot

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Modular kernels

A Linux administrator loads a new driver into the running kernel with `modprobe`, without restarting the machine.

Which kernel design lets the administrator add a driver to the running kernel without a restart?

A. A kernel that runs only in user mode, never in kernel
B. A kernel that can never change after it starts
C. A modular kernel, which loads and unloads code at run time
D. A kernel that has no drivers of any kind in it

### 18. Mixing two designs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Hybrid kernels

Some operating systems, such as Windows and macOS, use a hybrid kernel. They take ideas from both microkernel and monolithic designs.

What is a hybrid kernel?

A. A kernel that is made up of exactly two files
B. A design that sets the kernel boundary per component
C. A kernel that has been written in two languages
D. A kernel that runs on two computers at once

### 19. What the firmware does first

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** Boot sequence

A computer is switched on and has nothing in RAM yet. The firmware, stored on a chip, runs first.

What does the firmware do first when the computer is switched on?

A. It deletes all of the old files on the disk
B. It starts the web browser for the user
C. It tests hardware and loads the bootloader
D. It runs the user's spreadsheet program

### 20. The first process

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Foundations & OS Architecture
**Subtopic:** building-and-booting-an-operating-system
**Is Curriculum Based:** Yes
**Assessment type:** First process

After the kernel starts on a Linux machine, it creates the first user process, which has process ID 1. All other processes descend from it.

What is special about process 1?

A. It is never allowed to run on the CPU at all
B. It has no parent and also no children at all
C. It is the only process that can use memory
D. It starts system services and adopts orphans

---

## Instructor Key

### 1. C

A library function runs in the program and, when it needs the kernel, makes a system call. The kernel's driver then reaches the hardware. Option A treats the library function as a system call. Option B places it in the kernel, and Option D removes all the layers.

### 2. A

The program counter holds the address of the next instruction and is updated as the program runs. Option D points to the top of the stack. Option C holds data, and Option B records the privilege mode.

### 3. B

The average is 0.9 × 1 + 0.1 × 100 = 0.9 + 10 = 10.9 ns. Option C is the plain average of the two times. Option D is the cache time alone, and Option A is the memory time alone.

### 4. A

The stack is automatic and fast and is released when the function returns. The heap lasts until the programmer frees it. Option B swaps the places. Option D would lose a table that must live on, and Option C would leak memory.

### 5. D

The compiler works on one file at a time, the linker combines the results, and the loader turns the file into a process in memory. The other orders mix the stages.

### 6. A

The CPU talks to a controller through its registers, and the controller handles the details of the device. Option B is the CPU's job. Option C is the job of storage, and Option D is the job of the scheduler.

### 7. D

DMA lets the controller transfer data itself and interrupt the CPU when it is done, so the CPU is not tied up copying. Option B is not possible. Option C is wrong, because the CPU is told by an interrupt, and Option A has no basis.

### 8. C

The OS provides abstraction, arbitration between competing programs and protection of one program from another. Option D is not its purpose. Option A is untrue, and Option B is not the OS's job.

### 9. D

The OS presents files, and the programmer works at that level instead of with blocks. That is abstraction. Option B would refuse the request. Option A hides it from the owner and not from the hardware, and Option C is a different process.

### 10. B

Accounting means recording how much of each resource, such as CPU time or memory, each process has used. It supports billing, limits and finding problems. The other terms describe unrelated activities.

### 11. A

Only the trusted kernel runs with full privileges. Ordinary applications run in user mode and must ask the kernel through system calls. Option C gives an application privileges because of its size. Option D and Option B take the idea to extremes.

### 12. B

The mode bit tells the hardware whether the running code is trusted. In user mode, privileged instructions are blocked and cause a trap. Option A is not its job. Option C and Option D are different features.

### 13. C

A system call is the controlled door: the CPU switches to kernel mode and jumps to a place the kernel has chosen. A program cannot set the mode bit itself. Option B would break protection. Option A is impossible, and Option D is not a way to get a service.

### 14. B

A batch system collects jobs and runs them without user interaction, which keeps the machine fully used. Option A is for deadlines. Option D is for users who wait at a terminal, and Option C is for handheld devices.

### 15. D

Time-sharing switches quickly between users so that every one of them gets quick responses. Option C runs jobs without interaction. Option B is for guaranteed deadlines, and Option A has only one user.

### 16. A

With less code in kernel mode, there is less that can corrupt the whole system. The price is more messages between parts, which can cost speed. Option C is untrue. Option B is the opposite of how it works, and Option D is wrong.

### 17. C

Linux is modular: parts such as drivers can be added to or removed from the running kernel. These pieces still run in kernel mode, so a bad module can crash the system. Option B describes a fixed kernel. Option D and Option A are untrue.

### 18. B

A hybrid kernel keeps some services in the kernel for speed and separates others for safety, choosing the boundary for each component. Option C, Option D and Option A describe things that are not what the word means.

### 19. C

The firmware performs basic checks and finds a bootloader on disk, which in turn loads the kernel. Option D, Option A and Option B describe things that happen long after boot.

### 20. D

Process 1, often `init` or `systemd`, starts the system's services and becomes the parent of orphans. Option C is untrue. Option A is wrong, and Option B is wrong because it has many children.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Layer identification | 1 |
| Instruction cycle | 2 |
| Hit-rate computation | 3 |
| Memory layout | 4 |
| Build stages | 5 |
| Device controllers | 6 |
| Direct memory access | 7 |
| Concept recognition | 8 |
| Abstraction | 9 |
| Accounting | 10 |
| User and kernel mode | 11 |
| Dual-mode operation | 12 |
| Mode change | 13 |
| Types of operating systems | 14, 15 |
| Kernel design | 16 |
| Modular kernels | 17 |
| Hybrid kernels | 18 |
| Boot sequence | 19 |
| First process | 20 |

## Unit 1 Topic Coverage

| Unit 1 topic | Questions |
|---|---|
| 1 The Layers Between Your Code and the Hardware | 1 |
| 2 The CPU and the Instruction Execution Cycle | 2 |
| 3 The Memory Hierarchy | 3 |
| 4 From Source Code to a Running Program | 5 |
| 5 The Memory Layout of a Running Program | 4 |
| 6 Buses, Devices and Device Controllers | 6, 7 |
| 7 Why Operating Systems Exist | 8 |
| 8 The Operating System as Resource Manager and Abstraction Layer | 9 |
| 9 OS Resource Allocation and Accounting | 10 |
| 10 User Mode and Kernel Mode | 11 |
| 11 Dual-Mode Operation and Privileged Instructions | 12, 13 |
| 12 Types of Operating Systems | 14, 15 |
| 13 Monolithic Kernels and Microkernels | 16 |
| 14 Layered, Modular and Hybrid Kernel Designs | 17, 18 |
| 15 Booting: From Power-On to the First Process | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 19 questions
- Intermediate: 1 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
