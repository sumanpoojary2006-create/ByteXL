# Operating Systems 15: File Systems — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 14 Unit 15 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. A named stream of bytes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-interface-file-concept
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A new developer asks what a file is from the operating system's point of view. Documents, photos and programs are all stored as files.

How would you explain to the developer what a file is?

A. A picture that is shown on the computer screen
B. A type of memory chip that is inside the CPU
C. A named collection of bytes stored on a device
D. A program that checks the keyboard for input

### 2. Reusing a freed number

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** File descriptors

A program opens `a.txt` and gets descriptor 3, then opens `b.txt` and gets descriptor 4. It closes descriptor 3 and then opens `c.txt`.

Which descriptor does `c.txt` receive?

A. 3, the lowest number that is free
B. 0, because it is the standard input
C. 4, because it is the largest
D. 5, the next number in order

### 3. Two openers, two positions

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** Open file table

Two separate programs each call `open` on the same file `log.txt` and each reads 10 bytes.

Which bytes does each read?

A. Neither can read, because the file is open twice
B. Each reads bytes 0 to 9, because each open has its own file position
C. The first reads bytes 0 to 9 and the second reads bytes 10 to 19
D. Both read the last 10 bytes

### 4. Choosing sequential or direct

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** access-methods
**Is Curriculum Based:** Yes
**Assessment type:** Access methods

A program reads a very large log file once from top to bottom to count errors. A second program looks up customer records by number in another file.

Which access method suits each of the two programs?

A. Sequential for the log, and direct for the customer file
B. Direct for the log, and sequential for the customer file
C. Direct for both files
D. Sequential for both files

### 5. What a directory holds

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** directory-structure
**Is Curriculum Based:** Yes
**Assessment type:** Directories

A directory is itself stored by the file system. A programmer wants to know what it contains.

What does a directory hold?

A. The programs that are currently running on it
B. The full contents of every file that is in it
C. The passwords of all of the users of the system
D. A list of names, each linked to an inode

### 6. Counting names for one file

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** directory-structure
**Is Curriculum Based:** Yes
**Assessment type:** Hard links

A file has two hard links, `a.txt` and `b.txt`, so its link count is 2. A user deletes `a.txt`.

What happens to the file?

A. It stays, with link count 1, and opens through `b.txt`
B. It is removed from the disk at once, with no delay
C. It stays, but the link count is still 2 for now
D. It becomes unreadable by every program on the system

### 7. A path that leads nowhere

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** directory-structure
**Is Curriculum Based:** Yes
**Assessment type:** Symbolic links

A symbolic link stores the text `/data/report.txt`. The file `/data/report.txt` is renamed.

What happens when a program opens the symbolic link?

A. It deletes the link at once without any message
B. It opens the renamed file by itself, by magic
C. It creates a brand new empty file at that path
D. It fails, since the stored path names nothing now

### 8. Where the file system's settings live

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Disk layout

A disk formatted with a file system has several regions: a boot block, a superblock, an inode table and data blocks.

Which region holds information about the file system as a whole, such as its size and the number of free blocks?

A. The boot block
B. The inode table
C. The superblock
D. The data blocks

### 9. Where is block 3?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** allocation-method
**Is Curriculum Based:** Yes
**Assessment type:** Contiguous allocation

A file is stored using contiguous allocation. It starts at disk block 100 and is 5 blocks long. The blocks are numbered from 0 within the file.

At which disk block is the file's block number 3?

A. 3
B. 100
C. 105
D. 103

### 10. Following the chain

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** allocation-method
**Is Curriculum Based:** Yes
**Assessment type:** Linked allocation

A file uses linked allocation, so each block holds a pointer to the next one. A program wants the file's block number 4, counting from 0.

How many disk blocks must be read to get it?

A. 1
B. 5
C. 2
D. 4

### 11. One lookup, then the data

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** allocation-method
**Is Curriculum Based:** Yes
**Assessment type:** Indexed allocation

A file uses indexed allocation. The index block lists all the file's data blocks. A program wants any one data block.

How many disk reads are needed, if the index block is not in memory?

A. 2: one for the index block, one for the data block
B. 0, because the blocks are always held in cache
C. 1, because only the data block needs to be read
D. As many reads as the position of the block is

### 12. What an inode stores

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Inodes

In a Unix-style file system, each file has an inode. A new engineer asks what is stored in it.

Which items are stored in a file's inode?

A. The file name, exactly as typed by the user
B. The file size, permissions and block pointers
C. The text that the user typed into the file
D. The brand of the disk that holds the file

### 13. A single indirect block

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Inodes

An indirect block holds pointers to data blocks. A block is 4 KB and each pointer takes 4 bytes. The indirect block is full.

How much data can one single indirect block address?

A. 1 KB
B. 4 KB
C. 4 MB
D. 16 KB

### 14. The size of the bitmap

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** free-space-management
**Is Curriculum Based:** Yes
**Assessment type:** Free-space management

A disk of 1 GB has blocks of 4 KB, which gives 262,144 blocks. A bitmap uses one bit per block to show whether the block is free.

How big is the bitmap?

A. 262,144 KB
B. 32 KB
C. 1 GB
D. 4 KB

### 15. The second read is quick

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** Page cache

A program reads a file, and then reads the same part again a moment later. The second read is much faster. The OS keeps recently read file data in memory.

What is the name of the memory area in which the OS keeps recently read file data?

A. The swap file that is kept on the disk
B. The inode table of the whole file system
C. The boot block at the start of the disk
D. The page cache, also called the buffer cache

### 16. Power failure after write

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-operations
**Is Curriculum Based:** Yes
**Assessment type:** Persistence

A program calls `write`, which returns success. The data is in the page cache and has not been written to the disk. The power fails a second later.

What is the likely result for the data after the power failure, and why?

A. The data may be lost, as it was only in memory
B. The disk is damaged for ever by the power cut
C. The data is certainly safe on the disk by then
D. The file is copied to another computer by the OS

### 17. Log first, then change

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Journaling

A file system writes a description of a change to a journal before it applies the change to the real structures.

Why does writing a description of the change to a journal first help after a crash?

A. The journal removes the need for having any disks
B. The journal makes all of the writes much faster
C. It can finish or undo the change using the journal
D. The journal keeps a full copy of every file

### 18. What recovery does

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Journaling

After a crash, the journal contains one change that was marked complete and one that was not finished.

What does recovery usually do?

A. Deletes the journal and ignores both of the changes
B. Replays the completed change, drops the unfinished one
C. Discards both of the changes that it finds there
D. Applies the unfinished change halfway through it

### 19. Attaching a USB drive

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-mounting
**Is Curriculum Based:** Yes
**Assessment type:** Mounting

A user plugs in a USB drive, and the OS makes its files appear under the directory `/mnt/usb`.

What is the name of the operation that makes the USB drive's files appear under `/mnt/usb`?

A. Swapping the file system
B. Spooling the file system
C. Mounting the file system
D. Compiling the file system

### 20. One interface for many file systems

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** File Systems
**Subtopic:** file-system-mounting
**Is Curriculum Based:** Yes
**Assessment type:** Virtual file system

A Linux machine has disks formatted as ext4, a USB drive formatted as FAT, and a network share. Programs use the same `open` and `read` calls for all of them.

What allows the same `open` and `read` calls to work on ext4, FAT and the network share?

A. The programs contain code for each file system
B. The CPU itself understands each file system
C. Every file system is identical on the inside
D. The VFS layer gives one common interface above them

---

## Instructor Key

### 1. C

To the OS a file is a named sequence of bytes that persists on storage. The meaning of the bytes is up to the programs that use them. Option A, Option B and Option D do not describe a file.

### 2. A

`open` returns the lowest unused descriptor, and 3 became free when it was closed. Option D assumes numbers only grow. Option C is already in use, and Option B is taken by standard input.

### 3. B

Each `open` creates its own entry in the open file table with its own offset, so both start at the beginning. Offsets are shared only when descriptors are duplicated or inherited. Option C assumes a shared offset. Option D and Option A are untrue.

### 4. A

Reading in order is sequential, and jumping to a record by its number is direct access. Option B swaps the files. Option D and Option C apply one method to both.

### 5. D

A directory maps names to files, typically as entries that point to inodes. File contents live in data blocks. Option B, Option A and Option C are not its job.

### 6. A

The data is removed only when the link count reaches 0 and no process has it open. Deleting one name reduces the count. Option B, Option C and Option D are untrue.

### 7. D

A symbolic link stores only a path, so if the target is moved or removed the link dangles. Option B, Option C and Option A are not what happens.

### 8. C

The superblock stores overall parameters of the file system. Data blocks hold file contents, the boot block helps start the computer, and the inode table holds per-file information.

### 9. D

With contiguous allocation, file block n is at start + n, so block 3 is at 100 + 3 = 103. Option B is the first block. Option A ignores the start, and Option C is past the end of a 5-block file.

### 10. B

The system must read blocks 0, 1, 2, 3 and then 4, following each pointer, which is 5 reads. Option A assumes direct access. Option D leaves out the last block, and Option C is the index block case.

### 11. A

The index block is read first to find the address, and then the data block, so 2 reads, regardless of position. Option C forgets the index. Option D describes linked allocation, and Option B is not guaranteed.

### 12. B

The inode holds a file's metadata and block pointers. The name lives in the directory entry, and the contents are in data blocks. Option A, Option C and Option D do not belong in the inode.

### 13. C

A 4 KB block holds 4,096 / 4 = 1,024 pointers, and each points to a 4 KB block, so 1,024 × 4 KB = 4 MB. Option B is one block. Option A is the number of pointers in bytes, and Option D is four blocks.

### 14. B

262,144 bits divided by 8 is 32,768 bytes, which is 32 KB. Option A counts bits as kilobytes. Option D is one block, and Option C is the disk size.

### 15. D

The page cache holds file data in RAM so that repeated reads avoid the disk. The other names refer to different structures.

### 16. A

A write usually completes once data reaches the cache, so a crash before the flush can lose it. `fsync` forces it to disk. Option C, Option B and Option D are untrue.

### 17. C

The journal records intent, so recovery can replay committed changes or discard incomplete ones without checking the whole disk. Option B, Option D and Option A are untrue.

### 18. B

Only complete records are trusted, so the finished change is applied, and the partial change is dropped. Option C, Option D and Option A could leave the file system inconsistent.

### 19. C

Mounting attaches a file system to a directory in the existing tree. The other terms describe unrelated activities.

### 20. D

The VFS layer defines a common set of operations, and each file system implements them. Option C, Option A and Option B are untrue.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| File descriptors | 2 |
| Open file table | 3 |
| Access methods | 4 |
| Directories | 5 |
| Hard links | 6 |
| Symbolic links | 7 |
| Disk layout | 8 |
| Contiguous allocation | 9 |
| Linked allocation | 10 |
| Indexed allocation | 11 |
| Inodes | 12, 13 |
| Free-space management | 14 |
| Page cache | 15 |
| Persistence | 16 |
| Journaling | 17, 18 |
| Mounting | 19 |
| Virtual file system | 20 |

## Unit 15 Topic Coverage

| Unit 15 topic | Questions |
|---|---|
| 1 The File Abstraction | 1 |
| 2 File Descriptors and Open File Tables | 2, 3 |
| 3 File Access Methods | 4 |
| 4 Directories | 5 |
| 5 Path Resolution and Links | 6, 7 |
| 6 File-System Disk Layout | 8 |
| 7 Contiguous and Linked File Allocation | 9, 10 |
| 8 Indexed Allocation and FAT | 11 |
| 9 Inodes and Multilevel Indexing | 12, 13 |
| 10 Free-Space Management | 14 |
| 11 Page Cache and Write-Back | 15 |
| 12 fsync and Persistence | 16 |
| 13 Crash Consistency and Journaling | 17, 18 |
| 14 Mounting and the Virtual File System | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 9 questions
- Intermediate: 11 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
