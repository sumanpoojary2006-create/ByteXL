# Operating Systems 15: File Systems — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** File Systems
- **Chapter:** Unit 15
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 14 Unit 15 topics (The File Abstraction; File Descriptors and Open File Tables; File Access Methods; Directories; Path Resolution and Links; File-System Disk Layout; Contiguous and Linked Allocation; Indexed Allocation and FAT; Inodes; Free-Space Management; Page Cache and Write-Back; fsync and Persistence; Journaling; Mounting and the Virtual File System)
- **Taxonomy:** Subject `tactical`, topic `file-systems-and-protection`, subtopics `file-system-interface-file-concept`, `file-system-operations`, `access-methods`, `directory-structure`, `file-system-structure`, `allocation-method`, `free-space-management` and `file-system-mounting` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 15 material only. Disk scheduling, memory management and protection are excluded. Calculations use 4 KB blocks and 4-byte pointers.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 14 Unit 15 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Reading a file in order or by position

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** access-methods
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A music player reads a song file from the beginning to the end, one block after another. A database program jumps straight to record number 5,000 in a large file without reading the first 4,999 records.

Which access methods do the two programs use?

A. Both use sequential access
B. The player uses direct access, and the database uses sequential access
C. The player uses sequential access, and the database uses direct access
D. Both use direct access

### 2. The numbers returned by open

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** File descriptors

A program starts with descriptors 0, 1 and 2 already open for standard input, output and error. It then calls `open` on a file called `report.txt`, and the call succeeds.

What value does `open` return?

A. 3, the lowest unused descriptor number
B. 1, because the file is for output
C. -1, because descriptors above 2 are not allowed
D. 0, because the file is the first one

### 3. Finding a file by its path

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** directory-structure
**Is Curriculum Based:** Yes
**Assessment type:** Path resolution

A user opens `/home/maya/notes.txt`. The OS starts at the root directory, looks for `home`, then looks inside `home` for `maya`, and then inside `maya` for `notes.txt`.

What is the name of the step-by-step lookup the OS performs on this path?

A. Compaction, which joins the free holes together
B. Path resolution, going one directory at a time
C. Paging, which loads the needed pages into memory
D. Spooling, which queues output for a slow device

### 4. A shortcut and a second name

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** directory-structure
**Is Curriculum Based:** Yes
**Assessment type:** Links

A file `data.txt` has one name. A user creates a hard link `copy.txt` to the same file and a symbolic link `shortcut.txt` that stores the path `data.txt`. Then the user deletes `data.txt`.

Which of the three names still lead to the file's data after `data.txt` is deleted?

A. Data stays via `copy.txt`, but `shortcut.txt` breaks
B. Everything still works, because no data is removed
C. Both `copy.txt` and `shortcut.txt` stop working
D. The data is lost, but `shortcut.txt` still works fine

### 5. Contiguous or linked?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** allocation-method
**Is Curriculum Based:** Yes
**Assessment type:** Allocation methods

A file system can store a file in one contiguous run of blocks, or as a chain of blocks where each block points to the next.

How do contiguous and linked allocation compare for reaching a block directly and for using free space?

A. Both of them are equally fast for any direct access
B. Contiguous reaches blocks fast but fragments; linked is slower
C. Linked allocation needs all blocks side by side on disk
D. Contiguous is slow for direct access, and linked is fast

### 6. A table that holds all the links

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** allocation-method
**Is Curriculum Based:** Yes
**Assessment type:** FAT and indexed allocation

The FAT file system keeps a table in which entry n holds the number of the block that follows block n in a file. Following the chain in memory is faster than reading the pointer from each disk block.

How does indexed allocation differ?

A. Each block holds a pointer to the block after it
B. The whole file is stored in one run of blocks
C. The whole file is stored in a single disk sector
D. An index block lists every block of the file

### 7. How far can the direct pointers reach?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Inodes

An inode has 12 direct pointers. Each pointer refers to one data block of 4 KB. A file needs more space than the direct pointers can address, so the inode also has an indirect pointer.

How large a file can the 12 direct pointers address on their own?

A. 12 KB
B. 4 KB
C. 48 KB
D. 4 MB

### 8. Keeping track of free blocks

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** free-space-management
**Is Curriculum Based:** Yes
**Assessment type:** Free-space management

A disk has 8 blocks, numbered 0 to 7. The free-space bitmap uses 1 for a free block and 0 for a used block. The bitmap reads 1 0 0 1 1 0 1 0.

Which blocks are free?

A. Blocks 1, 2, 5 and 7
B. Blocks 1, 4, 5 and 7
C. All eight blocks
D. Blocks 0, 3, 4 and 6

### 9. Write now or write later

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** Write-back and fsync

A program writes data to a file and the OS keeps the data in the page cache in memory, writing it to the disk a few seconds later. The program must be sure that the data is safely on the disk before it reports success to a user.

Which call should the program make to be sure the data is on the disk before it reports success?

A. Nothing, because the data is always on disk when `write` returns
B. `seek`, which moves to the end of the file
C. `fsync`, which forces the cached data of the file onto the disk
D. `close`, which always writes to the disk at once

### 10. A crash in the middle of an update

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Journaling and mounting

A file system uses a journal. Before changing its structures, it first writes a note describing the change to a log. If the power fails halfway, the system uses the log at the next start to finish or undo the change. The disk is then attached to the directory tree with the `mount` command.

Which two ideas are shown?

A. Journaling for crash safety, and mounting
B. Compaction for fragmentation, and paging for memory
C. Spooling for printers, and DMA for transfers
D. Deadlock prevention, and priority aging in a scheduler

---

## Instructor Key

### 1. C

Sequential access reads in order, while direct access jumps to any block by its number. A file is just a named sequence of bytes, and the OS supports both patterns. Option B swaps them. Option A and Option D apply one method to both.

### 2. A

A file descriptor is a small number that indexes the process's table of open files, and `open` returns the lowest free number, which is 3. Option D and Option B are already taken. Option C is the value for failure.

### 3. B

The kernel walks the path component by component, reading each directory to find the next entry, until it reaches the file's inode. Option A, Option D and Option C are different concepts.

### 4. A

A hard link is another name for the same file, so the data stays until the last name is removed. A symbolic link stores only a path, which now leads nowhere. Option D reverses the two. Option B claims that nothing is removed, and Option C breaks the hard link too.

### 5. B

A contiguous file can be reached with simple arithmetic but needs a large enough free run. A linked file can use any free blocks, but reaching block n means following n pointers. Option D reverses the effects. Option A ignores the difference, and Option C describes contiguous allocation.

### 6. D

Indexed allocation gathers all pointers of a file into an index block, which supports direct access without chains. Option B describes contiguous allocation, Option A describes linked allocation, and Option C is not a method.

### 7. C

12 blocks × 4 KB = 48 KB. Larger files use the indirect pointer, which points to a block of more pointers. Option A counts the blocks as kilobytes. Option D is the reach of a single indirect block, and Option B is one block.

### 8. D

Reading the bits from block 0, a 1 in positions 0, 3, 4 and 6 marks a free block. Option A lists the used blocks. Option B and Option C do not match the bits.

### 9. C

A successful `write` usually means only that the data reached the cache. `fsync` asks the OS to flush it to stable storage. Option D does not guarantee that. Option B does not write anything, and Option A is untrue.

### 10. A

A journal records intended changes so recovery is quick and the structure stays consistent, and mounting makes a file system visible under a directory. Option B, Option C and Option D name unrelated topics.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| File descriptors | 2 |
| Path resolution | 3 |
| Links | 4 |
| Allocation methods | 5 |
| FAT and indexed allocation | 6 |
| Inodes | 7 |
| Free-space management | 8 |
| Write-back and fsync | 9 |
| Journaling and mounting | 10 |

## Unit 15 Topic Coverage

| Unit 15 topic | Questions |
|---|---|
| 1 The File Abstraction | 1 |
| 2 File Descriptors and Open File Tables | 2 |
| 3 File Access Methods | 1 |
| 4 Directories | 3 |
| 5 Path Resolution and Links | 3, 4 |
| 6 File-System Disk Layout | 5 |
| 7 Contiguous and Linked File Allocation | 5 |
| 8 Indexed Allocation and FAT | 6 |
| 9 Inodes and Multilevel Indexing | 7 |
| 10 Free-Space Management | 8 |
| 11 Page Cache and Write-Back | 9 |
| 12 fsync and Persistence | 9 |
| 13 Crash Consistency and Journaling | 10 |
| 14 Mounting and the Virtual File System | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 3 questions
- Intermediate: 7 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
