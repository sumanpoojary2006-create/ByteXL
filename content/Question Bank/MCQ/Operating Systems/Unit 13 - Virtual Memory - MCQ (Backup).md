# Operating Systems 13: Virtual Memory — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 11 Unit 13 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The illusion of a large space

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** virtual-memory-introduction
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A computer has 8 GB of RAM, yet each of ten running programs behaves as if it has its own private address space of many gigabytes.

What is the main benefit of virtual memory for these ten programs on 8 GB of RAM?

A. Each program receives its own separate 8 GB memory chip
B. All programs share exactly the same data without protection
C. Each program gets a private, large address space
D. The disk is no longer needed by the system at all

### 2. Why programs seem to use less memory

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** virtual-memory-introduction
**Is Curriculum Based:** Yes
**Assessment type:** Locality

A large program rarely touches all its pages at once. Over short periods it uses a small group of pages again and again.

What is the behaviour of using a small group of pages again and again called, and why does it matter for virtual memory?

A. Locality of reference, which keeps a few pages in RAM useful
B. Swapping, which removes the need for any RAM at all
C. Thrashing, which keeps the whole program fast and small
D. Fragmentation, which makes the program run faster

### 3. Loading a page only when needed

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Demand paging

A system with demand paging starts a program without loading any of its pages. Pages are brought in only when the program first touches them.

What is the main advantage of loading pages only when they are first touched?

A. Page faults can never happen while the program runs
B. Unused pages are never loaded, saving memory and time
C. Every page is loaded twice for extra safety on reboot
D. The program no longer needs any disk drive at all

### 4. The first access to a page

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Page-fault handling

A program accesses a page for the first time. The page table entry for that page has the valid bit set to 0, and the page is on disk.

What happens when the program touches this page, and who handles it?

A. A page fault, which the OS handles by loading the page
B. A normal memory access, because the page is on disk
C. A network error reported to the user's program
D. A complete restart of the machine by the hardware

### 5. Why a rare fault still hurts

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Effective access time

A memory access takes 200 ns and a page fault takes 10 ms, which is 10,000,000 ns. The fault rate is p = 0.00001, one in 100,000 accesses.

What is the effective access time, in nanoseconds and to the nearest ten, given this fault rate?

A. 10,000,000 ns
B. 200 ns
C. 100 ns
D. 300 ns

### 6. How many faults are acceptable?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** demand-paging
**Is Curriculum Based:** Yes
**Assessment type:** Effective access time

A memory access takes 100 ns and a page fault takes 8,000,000 ns. A designer wants the effective access time to be at most 110 ns.

Roughly what fault rate p is the highest allowed?

A. About 1 in 800,000
B. About 1 in 800
C. About 1 in 8
D. About 1 in 100

### 7. Dirty or clean victim

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement
**Is Curriculum Based:** Yes
**Assessment type:** Page replacement

All frames are full. The OS can remove page X, which is clean, or page Y, which is dirty. Both are equally likely to be used again.

Which one is cheaper to remove?

A. Neither of the pages can be removed from memory
B. Page Y, because dirty pages are always faster to remove
C. They cost exactly the same amount of time to remove
D. Page X, because it can be dropped with no disk write

### 8. Why replace at all?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement
**Is Curriculum Based:** Yes
**Assessment type:** Page replacement

The OS runs out of free frames while a process faults on a new page.

What does page replacement do?

A. It buys more RAM for the machine automatically
B. It shrinks the page so that it fits in memory
C. It picks a page to evict so its frame can be reused
D. It deletes the whole process that caused the fault

### 9. A surprising result with FIFO

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** Belady's anomaly

The reference string is 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5. With FIFO and 3 frames there are 9 page faults. With FIFO and 4 frames there are 10 page faults.

What does the rise from 9 to 10 faults, when frames go from 3 to 4, demonstrate?

A. That FIFO is always the best algorithm available
B. That 4 frames are always better than 3 frames
C. That page faults simply cannot be counted at all
D. Belady's anomaly: more frames can give more faults

### 10. The oldest page goes first

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** FIFO tracing

A process has 3 frames and uses FIFO replacement. The page references are 1, 2, 3, 4, 1, 2, 5.

How many page faults occur?

A. 5
B. 7
C. 3
D. 4

### 11. What the best algorithm gets

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** Optimal replacement

For the references 1, 2, 3, 1, 4, 1, 2, 5, 1 and 3 frames, FIFO gives 7 faults and LRU gives 6.

How many faults does the optimal algorithm give, and what is its role?

A. 5 faults, used as a benchmark for other algorithms
B. 0 faults, and it needs no memory of any kind
C. 7 faults, and it is used in every real system
D. 9 faults, and it is the worst algorithm of all

### 12. Counting LRU faults

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** LRU tracing

A process has 3 frames and uses LRU. The page references are 1, 2, 3, 1, 4, 1, 2, 5, 1.

How many page faults occur?

A. 7
B. 6
C. 5
D. 4

### 13. A cheap guess at least-recently-used

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** page-replacement-algorithms-optimal-fifo-sc-nru-lru
**Is Curriculum Based:** Yes
**Assessment type:** LRU approximation

True LRU is expensive because it must update a record on every memory access. Real systems use a reference bit that the hardware sets when a page is used, and the OS clears it periodically.

How does the OS use the reference bit to choose a page to remove?

A. The bit counts the exact time of the last use
B. Pages whose reference bit is 1 are always removed first
C. Pages whose reference bit is 0 were not used lately
D. The bit stores the contents of the page itself

### 14. Splitting frames equally

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** allocation-of-frames
**Is Curriculum Based:** Yes
**Assessment type:** Frame allocation

A system has 60 free frames and 3 processes. It uses equal allocation, which gives every process the same number of frames.

How many frames does each process get?

A. 60
B. 20
C. 180
D. 3

### 15. Too few frames

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** allocation-of-frames
**Is Curriculum Based:** Yes
**Assessment type:** Frame allocation

A process is given far fewer frames than the pages it needs in active use, so it keeps faulting.

What is the likely effect on the process's page-fault rate and speed when it has too few frames?

A. The process uses less CPU and finishes sooner
B. There are no page faults at all for this process
C. The process runs faster than usual, using less memory
D. A very high fault rate, and the process runs slowly

### 16. How many pages it needs now

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** thrashing
**Is Curriculum Based:** Yes
**Assessment type:** Working set

The working set of a process is the set of pages it has used in its most recent window of time. In the last window a process used the pages 3, 5, 3, 7, 5, 9.

How many pages are in its working set?

A. 4 pages, namely 3, 5, 7 and 9 that were used
B. 2 pages, the pages that were used twice
C. 6 pages, one for each reference that was made
D. 9 pages, the highest page number in the list

### 17. When memory is oversubscribed

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** thrashing
**Is Curriculum Based:** Yes
**Assessment type:** Thrashing

The total of the working sets of all running processes is larger than physical memory. The system starts thrashing.

What should the OS do to stop the thrashing, and why?

A. Mark all of the pages as dirty to protect them
B. Start many more processes to keep the CPU busy
C. Suspend some processes so the rest have enough
D. Switch off the page table to save some memory

### 18. Sharing until someone writes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** copy-on-write
**Is Curriculum Based:** Yes
**Assessment type:** Copy-on-write

After `fork`, a parent and its child share the same physical pages, which are marked read-only. When one of them writes to a page, the OS makes a private copy for the writer.

What is the technique called in which a page is copied only when one side writes to it, and why does it save work?

A. Copy-never
B. Copy-on-write
C. Copy-on-read
D. Copy-at-boot

### 19. Mapping a file into memory

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** copy-on-write
**Is Curriculum Based:** Yes
**Assessment type:** Memory-mapped files

A program calls `mmap` to map a data file into its address space. It then reads the file by accessing memory addresses, and the OS loads the pages from the file when they are first touched.

What is the benefit of mapping the file into memory with `mmap` instead of reading it with explicit calls?

A. The file is always read completely at the very start
B. The file can only ever be read a single time
C. The file is used like memory, with pages loaded on demand
D. The file is deleted from the disk after it is mapped

### 20. fork followed by exec

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Virtual Memory
**Subtopic:** copy-on-write
**Is Curriculum Based:** Yes
**Assessment type:** Copy-on-write

A shell process with 2,000 pages calls `fork`, and the child immediately calls `exec` to run a different program, without writing to any shared page. The OS uses copy-on-write.

About how many pages are copied because of the `fork`?

A. 1,000, because half of the pages are copied
B. 4,000, because both processes need a copy
C. 2,000, because every page is copied at fork time
D. Almost none, because the shared pages are never written

---

## Instructor Key

### 1. C

Virtual memory gives each process its own address space, protects processes from each other, and keeps only active pages in RAM. Option A would need much more hardware. Option B removes protection, and Option D gets the role of the disk backwards.

### 2. A

Programs show locality, so keeping the pages in current use in RAM works well even if the rest is on disk. Option D, Option C and Option B describe other ideas.

### 3. B

Loading on demand avoids reading unused pages and lets programs start quickly. It causes page faults at first use. Option C, Option D and Option A are untrue.

### 4. A

An invalid entry makes the hardware trap to the OS, which loads the page and retries. Option B, Option D and Option C are not caused by the entry.

### 5. D

Effective time ≈ 200 + 0.00001 × 10,000,000 = 200 + 100 = 300 ns. Option B ignores the faults. Option A is the fault cost only, and Option C is below the memory time.

### 6. A

The extra time allowed is 10 ns, so p × 8,000,000 ≤ 10, giving p ≤ 1 / 800,000. Faults must be very rare. Option B is a thousand times too lenient. Option C and Option D are far too high.

### 7. D

A clean page matches the disk copy, so removing it needs no write. A dirty page must be written back first. Option B, Option C and Option A are untrue.

### 8. C

Replacement frees a frame by evicting a page, saving it first if necessary. The other options are not what it does.

### 9. D

Belady's anomaly is the surprising case in which adding frames increases faults under FIFO. LRU and optimal do not behave like this. Option B, Option A and Option C contradict the data.

### 10. B

Pages 1, 2 and 3 fault first. Page 4 replaces 1, then 1 replaces 2, 2 replaces 3 and 5 replaces 4. Every reference is a fault, so there are 7. Option A is the optimal count. Option D and Option C undercount.

### 11. A

The optimal algorithm gives the fewest faults, here 5, but needs future knowledge, so it is used only for comparison. Option C, Option D and Option B are untrue.

### 12. B

Faults occur on 1, 2, 3, then 4 (evicting 2), 2 (evicting 3) and 5 (evicting 4), which is 6. Option A is the FIFO count. Option C is the optimal count, and Option D undercounts.

### 13. C

A page with a cleared reference bit has not been touched since the last clearing, which approximates being least recently used. Option B, Option A and Option D are untrue.

### 14. B

60 frames shared by 3 processes gives 60 / 3 = 20 each. Option A is the total. Option D is the number of processes, and Option C multiplies instead of dividing.

### 15. D

If the frames cannot hold the pages in use, the process constantly replaces pages it needs again. Option C, Option B and Option A are untrue.

### 16. A

The working set counts distinct pages: 3, 5, 7 and 9, which is 4. Option C counts every reference. Option B undercounts, and Option D is the highest page number.

### 17. C

If the working sets do not fit, suspending a process or swapping it out gives the others enough frames to run without constant faults. Option B, Option D and Option A make things worse or are meaningless.

### 18. B

Copy-on-write delays copying until a write happens, saving time and memory when most pages are never changed. The other names are not real techniques.

### 19. C

A memory-mapped file uses the paging mechanism: pages are fetched on first access and can be shared between processes. Option D, Option A and Option B are untrue.

### 20. D

With copy-on-write nothing is copied at `fork`, and since the child replaces its memory with `exec`, the shared pages are never copied. Option C describes a full copy. Option A and Option B have no basis.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Locality | 2 |
| Demand paging | 3 |
| Page-fault handling | 4 |
| Effective access time | 5, 6 |
| Page replacement | 7, 8 |
| Belady's anomaly | 9 |
| FIFO tracing | 10 |
| Optimal replacement | 11 |
| LRU tracing | 12 |
| LRU approximation | 13 |
| Frame allocation | 14, 15 |
| Working set | 16 |
| Thrashing | 17 |
| Copy-on-write | 18, 20 |
| Memory-mapped files | 19 |

## Unit 13 Topic Coverage

| Unit 13 topic | Questions |
|---|---|
| 1 What Virtual Memory Buys Us | 1, 2 |
| 2 Demand Paging and Page-Fault Handling | 3, 4 |
| 3 Effective Access Time with Page Faults | 5, 6 |
| 4 Page Replacement: The Core Decision | 7, 8 |
| 5 FIFO and Belady's Anomaly | 9, 10 |
| 6 Optimal Page Replacement | 11 |
| 7 LRU and LRU Approximations | 12, 13 |
| 8 Frame Allocation | 14, 15 |
| 9 Thrashing and the Working Set | 15, 16, 17 |
| 10 Copy-on-Write | 18, 20 |
| 11 Memory-Mapped Files with mmap | 19 |

## Difficulty and Answer-Key Balance

- Foundational: 8 questions
- Intermediate: 12 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
