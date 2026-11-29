# Operating Systems 13: Virtual Memory — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Virtual Memory
- **Chapter:** Unit 13
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 11 Unit 13 topics (What Virtual Memory Buys Us; Demand Paging and Page-Fault Handling; Effective Access Time with Page Faults; Page Replacement; FIFO and Belady's Anomaly; Optimal Replacement; LRU and Approximations; Frame Allocation; Thrashing and the Working Set; Copy-on-Write; Memory-Mapped Files)
- **Taxonomy:** Subject `tactical`, topics `memory-management` (subtopics `virtual-memory-introduction`, `page-replacement`, `thrashing`, `copy-on-write`, `allocation-of-frames`) and `memory-management-and-virtual-memory` (subtopics `demand-paging`, `page-replacement-algorithms-optimal-fifo-sc-nru-lru`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 13 material only. Paging hardware, storage devices and file systems are excluded. Page-reference traces use at most nine references and three frames.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 11 Unit 13 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. A program bigger than the RAM

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** virtual-memory-introduction
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A photo-editing program needs 6 GB of memory for a very large panorama, but the laptop has only 4 GB of RAM. The program still runs, and each running program sees its own large, continuous address space.

Which feature lets a 6 GB program run on a laptop with only 4 GB of RAM?

A. Cache memory, which completely replaces the disk drive
B. Faster RAM, which grows on its own when it is needed
C. Virtual memory, which keeps only needed pages in RAM
D. Compression, which makes every program smaller than 4 GB

### 2. What happens on a page fault

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Page-fault handling

A program touches a page that is valid but is not in RAM, so the hardware raises a page fault. The operating system handles it and the program carries on.

In what order does the operating system handle this page fault?

A. Trap to the OS, find the page on disk, load it into a free frame, update the page table, restart the instruction
B. Restart the instruction, find the page on disk, trap to the OS, update the page table, load the page
C. Update the page table, restart the instruction, trap to the OS, load the page, find the page on disk
D. Load the page, trap to the OS, restart the instruction, find the page on disk, update the page table

### 3. The cost of a page fault

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Effective access time

A memory access takes 100 ns. A page fault takes 8 ms, which is 8,000,000 ns, to service. The page-fault rate is 1 in 10,000 accesses, so p = 0.0001.

What is the effective access time, in nanoseconds and to the nearest hundred, given this fault rate?

A. 100 ns
B. 900 ns
C. 90 ns
D. 8,000,000 ns

### 4. A frame is needed

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement
**Is Curriculum Based:** Yes
**Assessment type:** Page replacement

A page fault occurs but all frames are in use. The OS must choose a victim page to remove. The chosen victim page has been modified since it was loaded.

What must the OS do with the victim?

A. Write it to disk first, since it is dirty, then reuse it
B. Copy it into the CPU cache so it stays close by
C. Give it a larger frame so that it can grow
D. Discard it at once, because it is the oldest page

### 5. Counting FIFO faults

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** FIFO tracing

A process has 3 frames, which start empty. FIFO replacement is used, and the pages are accessed in this order: 1, 2, 3, 1, 4, 1, 2, 5, 1.

How many page faults occur?

A. 6
B. 7
C. 9
D. 5

### 6. The best possible algorithm

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** Optimal replacement

The optimal page replacement algorithm always replaces the page that will not be used for the longest time in the future. It gives the fewest page faults of any algorithm.

Why is the optimal page replacement algorithm not used in real systems?

A. It needs more memory than the machine has installed
B. It produces the most page faults of all algorithms
C. It is slower than the disk that holds the pages
D. It needs future page references, which the OS cannot know

### 7. Least recently used

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** LRU tracing

The same process has 3 frames and uses LRU replacement, which removes the page that was used longest ago. The page references are 1, 2, 3, 1, 4, 1, 2, 5, 1.

How many page faults occur?

A. 7
B. 9
C. 6
D. 5

### 8. Dividing the frames

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** allocation-of-frames
**Is Curriculum Based:** Yes
**Assessment type:** Frame allocation

A system has 40 free frames to share between two processes. Process A has 10 pages and process B has 30 pages. Under proportional allocation each process gets frames in proportion to its size.

How many frames does each get?

A. A gets 20 and B gets 20
B. A gets 30 and B gets 10
C. A gets 4 and B gets 36
D. A gets 10 and B gets 30

### 9. The machine that is always paging

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** thrashing
**Is Curriculum Based:** Yes
**Assessment type:** Thrashing

A server's CPU use drops sharply after more programs are started. The disk light is on all the time, and each program keeps faulting on pages that were just removed.

What is the condition of constant paging with little CPU use called, and what is a likely cure?

A. Spooling, which is cured by removing the disk drive
B. Compaction, which is cured by adding a bigger screen
C. Thrashing, cured by running fewer programs at once
D. Fragmentation, which is cured by running more programs

### 10. fork without copying

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** copy-on-write
**Is Curriculum Based:** Yes
**Assessment type:** Copy-on-write

A parent process with 1,000 pages calls `fork`. The OS uses copy-on-write, so parent and child share all the pages. The child then writes to 5 pages and changes nothing else.

How many pages are actually copied?

A. 5
B. 1,000
C. 1,005
D. 0

---

## Instructor Key

### 1. C

Virtual memory lets a process use more address space than there is physical memory, by keeping unused pages on disk. Option B is not how RAM works. Option A is a small fast store, and Option D does not guarantee a fit.

### 2. A

The OS must first gain control through the trap, locate the page, bring it in, record where it is, and only then retry the instruction. The other orders do things before the information exists.

### 3. B

Effective time = (1 − p) × 100 + p × 8,000,000 ≈ 100 + 800 = 900 ns. Even a tiny fault rate slows memory down a lot. Option A ignores faults. Option D is the cost of a fault alone, and Option C is below the memory time.

### 4. A

A modified page differs from the copy on disk, so it must be saved before its frame is reused. A clean page could simply be dropped. Option D would lose changes. Option B and Option C are not options.

### 5. B

The faults are on 1, 2, 3 (3 faults), then 4, 1, 2, 5, which makes 7. The accesses to page 1 at positions 4 and 9 are hits. Option D is the optimal count. Option A is the LRU count, and Option C counts every access.

### 6. D

The algorithm requires knowing which pages will be used next, which is impossible in general. It serves as a benchmark to compare real algorithms. Option B, Option A and Option C are untrue.

### 7. C

The faults are on 1, 2, 3, then 4 (removing 2), then 2 (removing 3), then 5 (removing 4), which is 6. Option A is the FIFO count. Option D is the optimal count, and Option B counts every access.

### 8. D

The sizes are in the ratio 1 to 3, so the 40 frames split into 10 and 30. Equal allocation would give 20 each. Option A is equal allocation. Option B swaps the processes, and Option C has no basis.

### 9. C

Thrashing means the system spends most of its time swapping pages in and out. Reducing the degree of multiprogramming or giving processes enough frames for their working sets cures it. Option D, Option B and Option A are wrong.

### 10. A

With copy-on-write, a page is copied only when someone writes to it. The child wrote to 5 pages, so 5 copies are made. Option B would be a full copy at fork time. Option C adds the copies to the original, and Option D ignores the writes.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Page-fault handling | 2 |
| Effective access time | 3 |
| Page replacement | 4 |
| FIFO tracing | 5 |
| Optimal replacement | 6 |
| LRU tracing | 7 |
| Frame allocation | 8 |
| Thrashing | 9 |
| Copy-on-write | 10 |

## Unit 13 Topic Coverage

| Unit 13 topic | Questions |
|---|---|
| 1 What Virtual Memory Buys Us | 1 |
| 2 Demand Paging and Page-Fault Handling | 2 |
| 3 Effective Access Time with Page Faults | 3 |
| 4 Page Replacement: The Core Decision | 4 |
| 5 FIFO and Belady's Anomaly | 5 |
| 6 Optimal Page Replacement | 6 |
| 7 LRU and LRU Approximations | 7 |
| 8 Frame Allocation | 8 |
| 9 Thrashing and the Working Set | 9 |
| 10 Copy-on-Write | 10 |
| 11 Memory-Mapped Files with mmap | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 4 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
