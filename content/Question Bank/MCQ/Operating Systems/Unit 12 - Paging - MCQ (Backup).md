# Operating Systems 12: Paging — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Paging
- **Chapter:** Unit 12
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 8 Unit 12 topics (Paging; Page Tables and Address Translation; Page Table Entries; Page Table Size Calculations; Multilevel Page Tables; Translation Lookaside Buffers; TLB and Effective Access Time Calculations; Page Size and Huge Pages)
- **Taxonomy:** Subject `tactical`, topics `memory-management` (subtopics `paging`, `structure-of-the-page-table`), `memory-management-and-disk-scheduling` (subtopic `paging-and-address-translation`) and `memory-management-and-virtual-memory` (subtopics `hardware-support-for-paging`, `dirty-page-or-dirty-bit`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 12 material only. Virtual memory, page replacement, thrashing and file systems are excluded. Calculations use powers of two and small whole numbers.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 8 Unit 12 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Pages and frames

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A book store's inventory system uses paging. A process's memory is cut into fixed-size blocks, and physical memory is cut into blocks of the same size.

What are the fixed-size blocks of a process's memory and of physical memory called?

A. The process's blocks are frames, and the memory's blocks are pages
B. Both kinds of blocks are called segments
C. The process's blocks are pages, and the memory's blocks are frames
D. Both kinds of blocks are called partitions

### 2. The last page is never full

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Internal fragmentation

A process needs 10 KB of memory. The system uses 4 KB pages.

How many pages does it get, and how much memory is wasted in the last page?

A. 3 pages, and 2 KB wasted
B. 10 pages, and nothing wasted
C. 3 pages, and 4 KB wasted
D. 2 pages, and 2 KB wasted

### 3. Which page and offset?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

The page size is 4 KB, which is 4,096 bytes. A process uses logical address 10,000.

What are the page number and the offset?

A. Page 10, and offset 0
B. Page 2, and offset 1,808
C. Page 3, and offset 1,808
D. Page 2, and offset 10,000

### 4. Finding the physical address

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

The page size is 1 KB, which is 1,024 bytes. Logical page 3 is stored in frame 9. A process accesses offset 100 in page 3.

What physical address, in bytes, does offset 100 of page 3 map to?

A. 9,316
B. 3,172
C. 100
D. 9,100

### 5. One table for each process

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Page tables

Two processes both use logical page 0. The OS keeps a separate page table for each process, and a hardware register points to the page table of the running process.

Why is a separate table needed?

A. The CPU is unable to read more than one table
B. The tables are needed to store the program's names
C. The tables make the programs bigger when they start
D. Each process maps its pages to different frames

### 6. The valid bit

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** dirty-page-or-dirty-bit
**Is Curriculum Based:** Yes
**Assessment type:** Page table entries

A page table entry has a valid bit. A process accesses a page whose entry has the valid bit set to 0.

How does the hardware respond to an access to a page whose valid bit is 0?

A. The hardware traps, usually with a page fault
B. The access goes ahead normally and nothing happens
C. The page is copied into the CPU's own registers
D. The process is given a free page without any check

### 7. Pages that cannot be written

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** dirty-page-or-dirty-bit
**Is Curriculum Based:** Yes
**Assessment type:** Page table entries

A page table entry for a program's code has a protection bit that marks the page read-only. A buggy statement tries to write into that page.

How does the hardware respond to the write, and what does the OS usually do?

A. The program is made to run faster than before
B. The write succeeds and the program code is changed
C. The page is quietly copied to the disk for safety
D. The hardware traps, and the OS ends the process

### 8. How many pages are possible?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Page table size

A system has 32-bit logical addresses and 4 KB pages, so the offset takes 12 bits.

How many bits form the page number, and how many pages are possible?

A. 32 bits, so 2^32 pages
B. 44 bits, so 2^44 pages
C. 20 bits, so 2^20 pages
D. 12 bits, so 2^12 pages

### 9. The size of the table in bytes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Page table size

A process can have 2^20 pages. Each page table entry takes 4 bytes.

How big is a single-level page table?

A. 4 KB
B. 1 MB
C. 20 MB
D. 4 MB

### 10. Why two levels

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel page tables

A web server process uses only a few megabytes of its huge address space. The system uses a two-level page table.

What does a two-level page table save for a process that uses only a small part of its address space?

A. Time, because there is no translation to be done
B. Memory, as tables for unused regions are never made
C. Power, because the screen stays switched off
D. Disk space, because the program is compressed

### 11. Splitting the address in three

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel page tables

A 32-bit address uses a two-level page table with an outer index of 10 bits, an inner index of 10 bits and a page offset of 12 bits.

How many entries does the outer table have?

A. 1,024
B. 12
C. 4,096
D. 20

### 12. What the TLB is

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** TLB

A CPU has a translation lookaside buffer, or TLB, between the processor and memory.

What does the TLB store, and why does that speed up memory access?

A. The files that were opened most recently by the user
B. Recent page-to-frame translations, to avoid table reads
C. The passwords that were typed most recently on the keyboard
D. The emails that were received most recently

### 13. After a context switch

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** TLB

The OS switches from process A to process B. The TLB still holds translations that belong to A.

What must the OS do, or what must the hardware support?

A. Copy A's whole page table over to process B
B. Leave it alone, since the page numbers look the same
C. Flush the TLB, or tag its entries per process
D. Disable the TLB for ever so it cannot cause errors

### 14. Hit every time

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** EAT calculation

A memory access takes 100 ns and a TLB lookup takes 10 ns. Every translation is found in the TLB, so the hit ratio is 100%.

What is the effective access time, in nanoseconds, when every translation hits in the TLB?

A. 100 ns
B. 110 ns
C. 210 ns
D. 10 ns

### 15. A TLB that misses sometimes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** EAT calculation

A TLB lookup takes 20 ns and a memory access takes 100 ns. The hit ratio is 90%. A hit costs 20 + 100 ns and a miss costs 20 + 100 + 100 ns.

What is the effective access time, in nanoseconds, with the 90% hit ratio and these hit and miss costs?

A. 100 ns
B. 220 ns
C. 120 ns
D. 130 ns

### 16. Half the translations missing

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** EAT calculation

A TLB lookup takes 10 ns and a memory access takes 100 ns. The hit ratio is only 50%. A hit costs 10 + 100 ns and a miss costs 10 + 100 + 100 ns.

What is the effective access time, in nanoseconds, with the 50% hit ratio and these hit and miss costs?

A. 160 ns
B. 210 ns
C. 110 ns
D. 105 ns

### 17. Fewer, larger pages

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Page size

A system moves from 4 KB pages to 64 KB pages for the same process.

How do the page-table size and the memory wasted in the last page change after the move to 64 KB pages?

A. Paging stops working because the pages are too large
B. The table becomes larger, and much less memory is wasted
C. The table becomes smaller, but the last page wastes more
D. Nothing changes at all, because the size is irrelevant

### 18. Why huge pages help the TLB

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Page size

A TLB holds 64 entries. With 4 KB pages it covers 64 × 4 KB = 256 KB of memory. With 2 MB huge pages the same TLB covers 64 × 2 MB.

How much memory does the TLB cover with huge pages?

A. 64 MB
B. 128 MB
C. 256 KB
D. 2 MB

### 19. What the dirty bit saves

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** dirty-page-or-dirty-bit
**Is Curriculum Based:** Yes
**Assessment type:** Page table entries

A page is chosen for removal from memory. Its dirty bit is 0, which means it has not been modified since it was loaded.

What can the OS do with this clean page, and why?

A. Refuse to remove it from memory under any condition
B. Double its size so that it stays on the safe side
C. Reuse its frame at once, with no disk write
D. Write it to the disk first before reusing the frame

### 20. The register that points to the table

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Page tables

A CPU has a special register that holds the address of the page table of the process that is running. When the OS switches processes, it loads this register with the new process's table address.

What is the purpose of the register that holds the address of the running process's page table?

A. It counts the number of pages that the process owns
B. It holds the name of the process that is running
C. It stores the data that the running process is using
D. It tells the hardware where the page table is

---

## Instructor Key

### 1. C

By convention, logical memory is divided into pages and physical memory into frames of the same size. Option A swaps the names. Option B and Option D name other schemes.

### 2. A

10 KB needs three 4 KB pages, which is 12 KB, so 2 KB is wasted inside the last page. Option D rounds down. Option C wastes a whole page, and Option B counts kilobytes as pages.

### 3. B

10,000 divided by 4,096 is 2 with remainder 10,000 − 8,192 = 1,808. So the page is 2 and the offset 1,808. Option C rounds the page up. Option D keeps the full address as offset, and Option A divides by 1,000.

### 4. A

The frame starts at 9 × 1,024 = 9,216, and adding 100 gives 9,316. Option B uses the page number in place of the frame number. Option D treats frames as 1,000 bytes, and Option C ignores the frame.

### 5. D

The same logical page number in two processes refers to different frames, so each process needs its own table, and a register selects the right one at each context switch. Option B, Option A and Option C are not reasons.

### 6. A

A cleared valid bit means that the page is not currently valid in memory, so the access is intercepted by the OS. Option B would ignore protection. Option C and Option D are not what happens.

### 7. D

The protection bits are checked on every access, so a write to a read-only page causes a trap. Option B would allow code to be overwritten. Option C and Option A do not happen.

### 8. C

The page number is what is left after the offset: 32 − 12 = 20 bits, giving 2^20 pages. Option D uses the offset size. Option A uses the whole address, and Option B adds the numbers.

### 9. D

2^20 entries × 4 bytes = 4,194,304 bytes, which is 4 MB. Option B uses a 1-byte entry. Option A is far too small, and Option C multiplies by 20.

### 10. B

A two-level table allocates second-level tables only for regions that are in use, which is a large saving for sparse address spaces. Option A, Option D and Option C are not effects.

### 11. A

A 10-bit index selects one of 2^10 = 1,024 entries. Option C is 2^12, the page size. Option D adds the two index sizes, and Option B is the offset size.

### 12. B

The TLB is a small cache of translations. A hit skips the extra memory access to the page table. The other options are unrelated.

### 13. C

B's logical pages map to different frames from A's, so leftover entries would give wrong translations. The TLB is flushed, or entries are tagged so that they can be told apart. Option B would cause wrong accesses. Option A and Option D are not solutions.

### 14. B

With a hit, the access costs the TLB lookup plus one memory access, which is 10 + 100 = 110 ns. Option A ignores the TLB. Option D ignores the memory access, and Option C is the miss cost.

### 15. D

The expected time is 0.9 × 120 + 0.1 × 220 = 108 + 22 = 130 ns. Option C is the hit time only. Option B is the miss time only, and Option A ignores the TLB.

### 16. A

The expected time is 0.5 × 110 + 0.5 × 210 = 55 + 105 = 160 ns. Option C is the hit time only. Option B is the miss time only, and Option D is a guess.

### 17. C

Larger pages mean fewer entries to store, but a partly filled last page wastes more. Option B reverses the table size. Option D and Option A are untrue.

### 18. B

64 × 2 MB = 128 MB, much more than 256 KB, so fewer TLB misses occur for large working sets. Option C is the figure for small pages. Option D is one huge page, and Option A uses 1 MB per page.

### 19. C

A clean page is identical to the copy on the disk, so no write is needed. Only dirty pages must be saved. Option D, Option A and Option B are not needed.

### 20. D

The hardware needs to know where the current page table is in memory, and loading the register at a context switch selects the right one. Option C, Option A and Option B are not its function.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Internal fragmentation | 2 |
| Address translation | 3, 4 |
| Page tables | 5, 20 |
| Page table entries | 6, 7, 19 |
| Page table size | 8, 9 |
| Multilevel page tables | 10, 11 |
| TLB | 12, 13 |
| EAT calculation | 14, 15, 16 |
| Page size | 17, 18 |

## Unit 12 Topic Coverage

| Unit 12 topic | Questions |
|---|---|
| 1 Paging | 1, 2 |
| 2 Page Tables and Address Translation | 3, 4, 5, 20 |
| 3 Page Table Entries | 6, 7, 19 |
| 4 Page Table Size Calculations | 8, 9 |
| 5 Multilevel Page Tables | 10, 11 |
| 6 Translation Lookaside Buffers | 12, 13 |
| 7 TLB and Effective Access Time Calculations | 14, 15, 16 |
| 8 Page Size and Huge Pages | 17, 18 |

## Difficulty and Answer-Key Balance

- Foundational: 9 questions
- Intermediate: 11 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
