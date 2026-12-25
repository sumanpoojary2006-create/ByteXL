# Operating Systems 11: Memory Management & Address Translation — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 11 Unit 11 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Programs sharing one machine

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** introduction
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A phone runs a messaging app, a music player and a navigation app at the same time. The operating system must decide where in memory each app lives, and must stop one app from reading another's data.

What is the part of the operating system that decides where each app lives in memory and keeps apps out of each other's data called?

A. File management, which keeps the names of all the saved documents
B. Network management, which sends and receives data over the internet
C. Memory management, which allocates memory and protects processes from each other
D. Battery management, which saves power when the screen is switched off

### 2. What an address space is

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address spaces

A programmer is told that each process has its own address space. A process reads address 4,000 and another process also reads address 4,000.

Do the two processes necessarily read the same physical memory location at address 4,000, and why?

A. Not necessarily, as each process is mapped separately
B. No, because only one process may use address 4,000
C. Yes, because every process always shares its memory
D. Yes, because address 4,000 names one physical location

### 3. The size of a space

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address spaces

A process has a 16-bit logical address space, which means its addresses run from 0 up to 65,535.

How many different addresses can the process use?

A. 65,535
B. 65,536
C. 16
D. 32,768

### 4. Adding the base

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

A relocation register holds 20,000. A process generates logical address 100.

What physical address does the hardware use?

A. 20,100
B. 100
C. 20,000
D. 19,900

### 5. Who sees which address

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Logical and physical addresses

The CPU generates addresses while a program runs, and the memory unit receives addresses from the hardware that translates them.

Which kind of address does the CPU generate, and what turns it into the address that memory receives?

A. Both the CPU and the memory use only logical addresses
B. The CPU generates physical addresses, and the memory-management unit turns them into logical addresses
C. Both the CPU and the memory use only physical addresses
D. The CPU generates logical addresses, and the memory-management unit turns them into physical addresses

### 6. Early or late binding

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address binding

A compiler produces a program with absolute addresses that are fixed in the code, so the program must always be loaded at the same place in memory.

Which address-binding time fixes the program's addresses in this way?

A. Compile-time binding
B. Load-time binding
C. Execution-time binding
D. No binding at all

### 7. Inside or outside the limit?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** contiguous-memory-allocation
**Is Curriculum Based:** Yes
**Assessment type:** Base and limit

A process has base 5,000 and limit 1,000. It accesses logical address 999.

Is the access allowed, and which physical address does it reach?

A. The access is invalid, because the base is too large
B. The access is invalid, and the hardware traps
C. The access is valid, and the physical address is 999
D. The access is valid, and the physical address is 5,999

### 8. Why the limit register exists

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** contiguous-memory-allocation
**Is Curriculum Based:** Yes
**Assessment type:** Base and limit

A system keeps each process in a contiguous block of memory, described by a base register and a limit register. The hardware compares every address with the limit.

What does the limit register protect against?

A. Opening far too many files at the same time
B. Using the network without permission from the OS
C. Reading or writing memory that belongs to another process
D. Running for far too long on the CPU without a break

### 9. Memory carved into equal pieces

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** partition-allocation-strategies
**Is Curriculum Based:** Yes
**Assessment type:** Fixed partitions

A system divides memory into fixed partitions of 8 KB each. A process needing 3 KB receives one partition.

How much memory is wasted, where is it wasted, and what is this waste called?

A. 3 KB is wasted, which is internal fragmentation
B. 5 KB outside the partition is wasted, which is external fragmentation
C. Nothing is wasted, because the partition is allocated
D. 5 KB inside the partition is wasted, which is internal fragmentation

### 10. The first hole that fits

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** partition-allocation-strategies
**Is Curriculum Based:** Yes
**Assessment type:** Allocation strategies

Free holes in address order are 150 KB, 80 KB, 220 KB and 60 KB. A process needing 70 KB arrives.

Which hole does first fit use, and how much is left in it?

A. The 80 KB hole, leaving 10 KB
B. The 150 KB hole, leaving 80 KB
C. The 60 KB hole, leaving nothing
D. The 220 KB hole, leaving 150 KB

### 11. The tightest hole

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** partition-allocation-strategies
**Is Curriculum Based:** Yes
**Assessment type:** Allocation strategies

The same holes are 150 KB, 80 KB, 220 KB and 60 KB, and the process needs 70 KB again.

Which hole does best fit use, and which does worst fit use?

A. Best fit: 80 KB. Worst fit: 220 KB
B. Best fit: 60 KB. Worst fit: 150 KB
C. Best fit: 220 KB. Worst fit: 80 KB
D. Best fit: 150 KB. Worst fit: 60 KB

### 12. Wasted space inside a block

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** Internal fragmentation

A memory manager always hands out memory in blocks of 4 KB. A program asks for 9 KB.

How much is allocated, and how much is wasted?

A. 9 KB is allocated, and nothing is wasted at all
B. 12 KB allocated; 3 KB wasted inside the last block
C. 8 KB is allocated, and 1 KB is simply missing
D. 16 KB is allocated, and 7 KB is wasted in total

### 13. Three small holes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** External fragmentation

Free memory is in three separate holes of 10 KB, 15 KB and 25 KB. A process needs 40 KB in one block.

Can the 40 KB process be placed in memory, and why?

A. It is placed in all three holes at once, split up
B. It is placed in the 25 KB hole, with 15 KB left over
C. It cannot be placed, as no single hole is big enough
D. It is placed, because the total free space is enough

### 14. Moving everything together

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation-and-compaction
**Is Curriculum Based:** Yes
**Assessment type:** Compaction

The three holes of 10 KB, 15 KB and 25 KB are combined by compaction into one hole.

How big is the new hole, and can the 40 KB process now be loaded?

A. 50 KB, and no
B. 50 KB, and yes
C. 40 KB, and no
D. 25 KB, and yes

### 15. Out to disk and back

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** swapping
**Is Curriculum Based:** Yes
**Assessment type:** Swapping

A process uses 100 MB. To make room, the OS swaps it out to a disk that transfers 50 MB per second.

How long does the swap out take?

A. 50 seconds
B. 5 seconds
C. 0.5 seconds
D. 2 seconds

### 16. Code, stack and heap as pieces

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** segmentation
**Is Curriculum Based:** Yes
**Assessment type:** Segmentation

A segmentation system divides a program into logical units such as code, stack and heap, each in its own segment with its own base and limit.

What is the main idea behind dividing memory into segments like these?

A. Memory is divided according to the program's logical parts
B. Memory is divided by the colour of the data
C. Memory is divided into equal pieces of the same size
D. Memory is divided by the age of the program

### 17. Offset beyond the segment

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** segmentation
**Is Curriculum Based:** Yes
**Assessment type:** Segmentation

Segment 1 has base 5,000 and limit 200. A process uses logical address (segment 1, offset 250).

How does the hardware respond to offset 250 in a segment whose limit is 200?

A. It moves the segment to a larger place in memory
B. It accesses physical address 5,250 without any check
C. It traps, since the offset is beyond the limit
D. It accesses physical address 250, ignoring the base

### 18. One copy of the library for five programs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** internal-and-external-fragmentation
**Is Curriculum Based:** Yes
**Assessment type:** Page sharing

Five processes use the same 2 MB library, which is read-only. The OS keeps one copy in memory and maps it into all five.

How much memory is saved compared with five private copies?

A. 0 MB
B. 8 MB
C. 2 MB
D. 10 MB

### 19. A process that goes out of bounds

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** contiguous-memory-allocation
**Is Curriculum Based:** Yes
**Assessment type:** Memory protection

A buggy program tries to write to an address in another process's memory. The memory-management hardware notices.

How does the memory-management hardware respond to this write into another process's memory, and what usually happens next?

A. It copies the other process's memory to the program
B. It restarts the whole computer straight away
C. It raises a trap, and the OS usually ends the process
D. It allows the write because the program asked for it

### 20. When can a program be moved?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Memory Management & Address Translation
**Subtopic:** logical-and-physical-address-map
**Is Curriculum Based:** Yes
**Assessment type:** Address binding

A system wants to move a running process from one part of memory to another during compaction.

What kind of address binding does the system need before it can move a running process?

A. It needs no binding of any kind to work properly
B. It cannot be done on any computer ever built
C. It needs compile-time binding, so addresses never change
D. It needs execution-time binding, so addresses translate

---

## Instructor Key

### 1. C

The memory manager tracks which parts of memory are in use, allocates them to processes and enforces protection. Option A deals with files, Option B with networks, and Option D with power.

### 2. A

Addresses used by a program are logical addresses within its own space, and the OS maps them to different physical locations. Option D confuses logical with physical addresses. Option C is untrue, and Option B forbids the same logical address in two processes.

### 3. B

A 16-bit address can take 2^16 = 65,536 different values. Option C is the number of bits. Option D is half of the right figure, and Option A is the highest address, not the count.

### 4. A

The hardware adds the relocation value to the logical address: 20,000 + 100 = 20,100. Option B means no translation, Option D subtracts instead, and Option C forgets the logical offset.

### 5. D

The program works with logical addresses, and the memory-management unit translates each one into a physical address before memory is accessed. Option B reverses the roles. Option A and Option C remove the translation.

### 6. A

When absolute addresses are built into the code at compile time, the program cannot be moved. Load-time binding fixes addresses when the program is loaded, and execution-time binding allows moving it while it runs.

### 7. D

Valid logical addresses are 0 to 999, so 999 is the last one and maps to 5,000 + 999 = 5,999. Option B wrongly traps. Option C skips the base, and Option A invents a base rule.

### 8. C

The limit check stops a process from going beyond its own block into another's memory. Option D, Option A and Option B are controlled by other mechanisms.

### 9. D

The partition is larger than the process, and the 5 KB left unused inside it is internal fragmentation. Option B uses the wrong name. Option A uses the wrong amount, and Option C ignores the waste.

### 10. B

First fit scans in order and takes the first hole of at least 70 KB, which is the 150 KB hole, leaving 80 KB. Option A is the best-fit choice. Option D is the worst-fit choice, and Option C is too small.

### 11. A

Best fit picks the smallest hole that is big enough, which is 80 KB. Worst fit picks the largest, which is 220 KB. Option C swaps them. Option D picks first fit and a hole that is too small, and Option B uses a hole that is too small.

### 12. B

9 KB needs three 4 KB blocks, which is 12 KB, so 3 KB is wasted inside the last block. Option A ignores the block size. Option C allocates too little, and Option D allocates an extra block.

### 13. C

Contiguous allocation needs one hole of at least 40 KB. The 50 KB free is split into pieces, which is external fragmentation. Option B puts a larger process in a smaller hole. Option A would not be contiguous, and Option D ignores contiguity.

### 14. B

Compaction moves the allocated blocks so that all free space is together, making 50 KB, which is enough for 40 KB. Option A says no incorrectly. Option D and Option C give a wrong size.

### 15. D

100 MB at 50 MB per second takes 100 / 50 = 2 seconds. Option C divides the wrong way round, and Option B and Option A have no basis in the figures.

### 16. A

Segmentation matches memory to the way a programmer sees a program, so each segment can have its own size and protection. Option C describes paging. Option B and Option D are not criteria.

### 17. C

The offset 250 is not less than the limit 200, so the hardware raises a trap. Option B would skip the check. Option D skips the base, and Option A is not done by hardware.

### 18. B

Five copies would take 10 MB, and one shared copy takes 2 MB, saving 8 MB. Option C is the size of one copy. Option D is the total of the copies, and Option A denies any saving.

### 19. C

Protection hardware blocks accesses outside a process's own memory and hands control to the OS. Option D would defeat protection. Option A and Option B are not typical responses.

### 20. D

If addresses are translated on every access, the OS can change the base register after copying the process. Fixed absolute addresses would break after a move. Option C, Option A and Option B are untrue.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Address spaces | 2, 3 |
| Address translation | 4 |
| Logical and physical addresses | 5 |
| Address binding | 6, 20 |
| Base and limit | 7, 8 |
| Fixed partitions | 9 |
| Allocation strategies | 10, 11 |
| Internal fragmentation | 12 |
| External fragmentation | 13 |
| Compaction | 14 |
| Swapping | 15 |
| Segmentation | 16, 17 |
| Page sharing | 18 |
| Memory protection | 19 |

## Unit 11 Topic Coverage

| Unit 11 topic | Questions |
|---|---|
| 1 The Memory Management Problem | 1 |
| 2 Address Spaces | 2, 3 |
| 3 Logical and Physical Addresses | 4, 5 |
| 4 Address Binding | 6, 20 |
| 5 Contiguous Allocation and Base-Limit Protection | 7, 8 |
| 6 Fixed and Dynamic Partitioning | 9 |
| 7 First Fit, Best Fit and Worst Fit | 10, 11 |
| 8 Internal and External Fragmentation | 12, 13 |
| 9 Compaction and Swapping | 14, 15 |
| 10 Segmentation | 16, 17 |
| 11 Memory Protection and Page Sharing | 8, 18, 19 |

## Difficulty and Answer-Key Balance

- Foundational: 12 questions
- Intermediate: 8 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
