# Operating Systems 11: Memory Management & Address Translation — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Memory Management & Address Translation
- **Chapter:** Unit 11
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 11 Unit 11 topics (The Memory Management Problem; Address Spaces; Logical and Physical Addresses; Address Binding; Contiguous Allocation and Base-Limit Protection; Fixed and Dynamic Partitioning; First, Best and Worst Fit; Fragmentation; Compaction and Swapping; Segmentation; Memory Protection and Page Sharing)
- **Taxonomy:** Subject `tactical`, topics `memory-management` (subtopics `introduction`, `contiguous-memory-allocation`, `swapping`), `memory-management-and-disk-scheduling` (subtopics `internal-and-external-fragmentation`, `partition-allocation-strategies`, `segmentation`) and `memory-management-and-virtual-memory` (subtopics `logical-and-physical-address-map`, `internal-and-external-fragmentation-and-compaction`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 11 material only. Paging, page tables, virtual memory and file systems are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 11 Unit 11 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Why memory needs managing

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** introduction
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A server runs a web server, a database and a backup tool at the same time. Each program believes it has a block of memory starting at address 0 that belongs only to it.

What does the operating system provide to make this possible?

A. Every program is forced to use exactly the same addresses
B. Each process gets a separate physical CPU of its own
C. Each process gets its own address space, mapped to real memory
D. Only one program is ever allowed to be loaded in memory

### 2. From logical to physical

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

A process uses logical addresses starting at 0. The memory-management hardware adds the value of a relocation register, 14,000, to every address the CPU generates. The process reads logical address 346.

Which physical address is accessed?

A. 14,346
B. 13,654
C. 14,000
D. 346

### 3. When is the address fixed?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address binding

A program can be bound to memory addresses at compile time, at load time, or at execution time. A system wants to move a running process to another part of memory without restarting it.

Which address-binding time lets the system move a running process to another part of memory, and why?

A. Compile-time binding, because addresses are fixed in the code
B. Execution-time binding, because addresses are translated while the program runs
C. None of them, because a running process can never be moved
D. Load-time binding, because addresses are fixed when the program starts

### 4. Staying within the limit

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** contiguous-memory-allocation
**Is Curriculum Based:** Yes
**Assessment type:** Base and limit

A process is loaded at base address 3,000 and its limit is 500. The hardware checks that each logical address is less than the limit, and then adds the base. The process accesses logical address 520.

Does the hardware allow the access to logical address 520, and what does it do?

A. The address is beyond the limit, so the hardware traps
B. The access goes to physical address 520, ignoring the base
C. The limit register is quietly changed to 600 by the CPU
D. The access is allowed and goes to physical address 3,520

### 5. The wasted part of a block

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** Fixed partitions

A system divides memory into fixed partitions of 100 KB each. A process that needs 70 KB is placed in one partition.

How much memory is wasted inside that partition, and what is this called?

A. 70 KB, called internal fragmentation
B. 30 KB, called internal fragmentation
C. 100 KB, called external fragmentation
D. 30 KB, called external fragmentation

### 6. Which hole?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** partition-allocation-strategies
**Is Curriculum Based:** Yes
**Assessment type:** Allocation strategies

Free holes in memory, in address order, are 100 KB, 500 KB, 200 KB, 300 KB and 600 KB. A process of 212 KB arrives.

Which hole does first fit choose, and which does best fit choose?

A. First fit: 600 KB. Best fit: 500 KB
B. First fit: 300 KB. Best fit: 500 KB
C. First fit: 500 KB. Best fit: 600 KB
D. First fit: 500 KB. Best fit: 300 KB

### 7. Enough memory in total, but not in one piece

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** External fragmentation

Free memory consists of three separate holes of 20 KB, 30 KB and 40 KB. A process needs 60 KB in one contiguous block.

Why can the process not be loaded, and what is this problem called?

A. The holes are too big; this is internal fragmentation
B. The process is too small; this is paging
C. No single hole is big enough; this is external fragmentation
D. The total free memory is too small; this is thrashing

### 8. Squeezing the holes together

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation-and-compaction
**Is Curriculum Based:** Yes
**Assessment type:** Compaction

A system moves all allocated processes towards one end of memory so that the scattered free holes join into one large hole. This needs execution-time binding.

What is the technique of moving allocated processes together to join the free holes called, and which problem does it solve?

A. Segmentation, which solves internal fragmentation
B. Swapping, which solves external fragmentation
C. Compaction, which solves internal fragmentation
D. Compaction, which solves external fragmentation

### 9. A process in pieces

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** segmentation
**Is Curriculum Based:** Yes
**Assessment type:** Segmentation

A segmentation system has this segment table.

| Segment | Base | Limit |
|---:|---:|---:|
| 0 | 1,000 | 400 |
| 1 | 5,000 | 200 |
| 2 | 3,000 | 600 |

A process uses logical address (segment 2, offset 100).

Which physical address does logical address (segment 2, offset 100) map to?

A. 1,100
B. 3,600
C. 3,100
D. 5,100

### 10. Sharing the code

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** Memory protection

Three processes run the same program, whose code takes 4 MB. The OS keeps one read-only copy of the code in memory and maps it into all three processes.

How much memory is saved compared with giving each process its own copy?

A. 8 MB, since 12 MB of copies shrink to 4 MB
B. 4 MB, because only one process shares the code
C. 12 MB, because all of the code disappears
D. None, because shared code is copied anyway

---

## Instructor Key

### 1. C

Each process gets its own address space, which the OS and hardware map to physical memory. This gives protection and flexibility. Option B is not true for a single-CPU machine. Option A would mean programs overwrite each other, and Option D would stop multiprogramming.

### 2. A

The relocation register is added to the logical address: 14,000 + 346 = 14,346. Option D would mean no translation. Option B subtracts instead of adding, and Option C ignores the offset.

### 3. B

Only with execution-time binding, supported by hardware such as a relocation register, can the OS change a process's location during its life. Option A fixes addresses in the program. Option D fixes them at start, and Option C is untrue.

### 4. A

Valid logical addresses run from 0 to 499. Address 520 is beyond the limit, so a trap is raised and the OS usually ends the process. Option D skips the check. Option B skips the base, and Option C is not something the hardware does.

### 5. B

The partition is 100 KB and the process uses 70 KB, so 30 KB is left unused inside it. Waste inside an allocated block is internal fragmentation. Option D uses the wrong name. Option A and Option C use the wrong amount.

### 6. D

First fit takes the first hole large enough, which is 500 KB. Best fit takes the smallest hole that is large enough, which is 300 KB. Worst fit would take 600 KB. Option B swaps the strategies, and Option A and Option C mix in the worst-fit choice.

### 7. C

The total free memory is 90 KB, but it is split into pieces smaller than 60 KB. Free space scattered between allocations is external fragmentation. Option A names the wrong kind. Option D and Option B are wrong.

### 8. D

Compaction joins free holes so that large requests can be satisfied, but it costs time because processes must be copied. Option A is a different technique. Option B mismatches technique and problem, and Option C names the wrong fragmentation.

### 9. C

For segment 2, the base is 3,000 and the offset 100 is within the limit of 600, so the physical address is 3,000 + 100 = 3,100. Option D uses segment 1's base. Option B adds the limit and not the offset, and Option A uses segment 0's base.

### 10. A

Three private copies would take 12 MB, and one shared copy takes 4 MB, saving 8 MB. The code is read-only, so sharing is safe. Option B undercounts. Option C says all memory is saved, and Option D denies the saving.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Address translation | 2 |
| Address binding | 3 |
| Base and limit | 4 |
| Fixed partitions | 5 |
| Allocation strategies | 6 |
| External fragmentation | 7 |
| Compaction | 8 |
| Segmentation | 9 |
| Memory protection | 10 |

## Unit 11 Topic Coverage

| Unit 11 topic | Questions |
|---|---|
| 1 The Memory Management Problem | 1 |
| 2 Address Spaces | 1 |
| 3 Logical and Physical Addresses | 2 |
| 4 Address Binding | 3 |
| 5 Contiguous Allocation and Base-Limit Protection | 4 |
| 6 Fixed and Dynamic Partitioning | 5 |
| 7 First Fit, Best Fit and Worst Fit | 6 |
| 8 Internal and External Fragmentation | 7 |
| 9 Compaction and Swapping | 8 |
| 10 Segmentation | 9 |
| 11 Memory Protection and Page Sharing | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
