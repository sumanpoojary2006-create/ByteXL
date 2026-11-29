# Operating Systems 12: Paging — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 8 Unit 12 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Equal slices of memory

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

An operating system divides a process's address space into equal-sized pieces called pages, and physical memory into pieces of the same size called frames. Any page can be placed in any free frame.

Which kind of fragmentation does paging remove, and why?

A. The need for an address translation mechanism of any kind
B. Internal fragmentation, because pages are always exactly the right size
C. External fragmentation, because any free frame can hold any page
D. The need for memory protection between the processes

### 2. From logical address to frame

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

The page size is 1,024 bytes. A process uses logical address 3,000, which is page 2 with offset 952. The page table says that page 2 is in frame 7.

What physical address, in bytes, does logical address 3,000 map to?

A. 8,120
B. 3,000
C. 2,952
D. 7,952

### 3. Which bit says the page was changed?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** dirty-page-or-dirty-bit
**Is Curriculum Based:** Yes
**Assessment type:** Page table entries

Each page table entry holds a frame number and several control bits, such as valid, dirty, reference and protection. When a page is chosen to be removed from memory, the OS wants to know whether it must be written back to disk.

Which page table entry bit tells the OS whether a page must be written back to disk?

A. The valid bit, which is set when the page is read-only
B. The dirty bit, which is set when the page has been modified
C. The protection bit, which is set when the page is new
D. The reference bit, which is set when the page is empty

### 4. How big is the page table?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Page table size

A system has 32-bit logical addresses and a page size of 4 KB, which is 2^12 bytes. Each page table entry is 4 bytes.

How many pages can a process have, and how big is a single-level page table?

A. 2^20 pages, and a table of 4 MB
B. 2^32 pages, and a table of 16 GB
C. 2^20 pages, and a table of 1 MB
D. 2^12 pages, and a table of 16 KB

### 5. Why not one giant table?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel page tables

Most processes use only a small part of their large address space. A single-level page table would need an entry for every possible page, even unused ones. A two-level page table is used instead.

What is its main benefit?

A. Address translation then needs no memory access at all
B. Table pieces exist only for parts of the address space in use
C. The page size becomes zero for any unused region
D. Every page is stored twice in memory to keep it safe

### 6. A cache for translations

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** TLB

Every memory access needs a page table lookup, which is itself in memory. To avoid doubling the time, the hardware keeps a small, fast cache of recent translations called the TLB.

What happens on a TLB hit?

A. The page is loaded from the disk into a free frame
B. The page table in memory is read twice for each access
C. The process is ended by the operating system
D. The frame number is in the TLB, so no table lookup in memory

### 7. Effective access time

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** hardware-support-for-paging
**Is Curriculum Based:** Yes
**Assessment type:** EAT calculation

A memory access takes 100 ns and a TLB lookup takes 10 ns. The TLB hit ratio is 80%. On a hit the access costs 10 + 100 ns, and on a miss it costs 10 + 100 + 100 ns because the page table must be read.

What is the effective access time, in nanoseconds, with the 80% hit ratio and these hit and miss costs?

A. 110 ns
B. 100 ns
C. 130 ns
D. 210 ns

### 8. Bigger pages, smaller tables

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging
**Is Curriculum Based:** Yes
**Assessment type:** Page size

A system designer is deciding between 4 KB pages and 2 MB huge pages for a large database.

How do 2 MB huge pages compare with 4 KB pages for table size, TLB use and wasted memory?

A. Huge pages need more table entries, and waste less memory
B. Huge pages have no effect at all on the TLB's coverage
C. Huge pages remove the need for any page table at all
D. Huge pages need fewer entries, but waste more in the last page

### 9. Splitting a 16-bit address

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** paging-and-address-translation
**Is Curriculum Based:** Yes
**Assessment type:** Address translation

A system has 16-bit logical addresses and a page size of 1 KB, which is 2^10 bytes.

How many bits are used for the page number, and how many for the offset?

A. 8 bits for the page number, and 8 for the offset
B. 16 bits for the page number, and 0 for the offset
C. 6 bits for the page number, and 10 bits for the offset
D. 10 bits for the page number, and 6 bits for the offset

### 10. Entries in one table page

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Paging
**Subtopic:** structure-of-the-page-table
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel page tables

In a two-level scheme, each page table is itself stored in one 4 KB page, and each entry is 4 bytes.

How many entries fit in one table page?

A. 1,024
B. 4,096
C. 512
D. 4

---

## Instructor Key

### 1. C

With paging, a process does not need contiguous memory, so scattered free frames are all usable and external fragmentation disappears. A little internal fragmentation remains in the last page. Option B is not removed. Option A and Option D are needed more than ever.

### 2. A

The frame starts at 7 × 1,024 = 7,168, and adding the offset 952 gives 8,120. Option D treats a frame as 1,000 bytes. Option B is the logical address, and Option C uses the page number in place of the frame number.

### 3. B

A dirty page has been written to since it was loaded, so it differs from the copy on disk and must be saved before its frame is reused. Option A, Option D and Option C describe other bits incorrectly.

### 4. A

The page number has 32 − 12 = 20 bits, so there are 2^20 = 1,048,576 pages. At 4 bytes each that is 4 MB. Option D uses the offset size as the page count. Option B counts bytes as pages, and Option C uses the wrong entry size.

### 5. B

The outer table points to second-level tables that exist only where needed, which saves a great deal of memory for sparse address spaces. The cost is an extra memory access per translation. Option D, Option A and Option C are untrue.

### 6. D

A TLB hit gives the translation immediately, so the memory access takes only one trip. A miss needs a page table walk. Option B, Option A and Option C describe other events.

### 7. C

The expected time is 0.8 × 110 + 0.2 × 210 = 88 + 42 = 130 ns. Option A is the hit time only. Option D is the miss time only, and Option B ignores the TLB.

### 8. D

Fewer, larger pages mean a smaller table and better TLB coverage, but the unused part of a partly filled page is larger. Option A reverses the table effect. Option B and Option C are untrue.

### 9. C

The offset must be able to address every byte in a 1 KB page, so it needs 10 bits. The remaining 16 − 10 = 6 bits form the page number. Option D swaps them. Option B and Option A do not fit the page size.

### 10. A

4 KB is 4,096 bytes, and at 4 bytes per entry that is 4,096 / 4 = 1,024 entries. This is why 10 bits index each level. Option B is the number of bytes. Option C would suit 8-byte entries, and Option D is the entry size.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Address translation | 2, 9 |
| Page table entries | 3 |
| Page table size | 4 |
| Multilevel page tables | 5, 10 |
| TLB | 6 |
| EAT calculation | 7 |
| Page size | 8 |

## Unit 12 Topic Coverage

| Unit 12 topic | Questions |
|---|---|
| 1 Paging | 1, 9 |
| 2 Page Tables and Address Translation | 2, 9 |
| 3 Page Table Entries | 3 |
| 4 Page Table Size Calculations | 4, 10 |
| 5 Multilevel Page Tables | 5, 10 |
| 6 Translation Lookaside Buffers | 6 |
| 7 TLB and Effective Access Time Calculations | 7 |
| 8 Page Size and Huge Pages | 8 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
