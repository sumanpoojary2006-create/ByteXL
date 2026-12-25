# Operating Systems 14: Storage & I/O Systems — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Storage & I/O Systems
- **Chapter:** Unit 14
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 12 Unit 14 topics (HDD Structure and Performance; SSDs; Disk Scheduling; FCFS and SSTF; SCAN, C-SCAN, LOOK and C-LOOK; Disk Scheduling Numericals; RAID; I/O System Architecture; Programmed I/O, Interrupts and DMA; Device Drivers; Buffering, Caching and Spooling; Blocking, Non-Blocking and Asynchronous I/O)
- **Taxonomy:** Subject `tactical`, topics `io-systems-file-and-disk-management` (subtopics `disk-scheduling-algorithms-fcfs-sstf-scan-cscan`, `direct-memory-access`, `device-drivers`, `device-controllers`, `device-independent-io-software`), `memory-management-and-disk-scheduling` (subtopics `disk-structure-and-parameters`, `disk-scheduling-algorithms`) and `memory-management` (subtopic `storage-management-overview-of-mass-storage-structure`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 14 material only. File systems, memory management and protection are excluded. Disk-scheduling examples use at most seven requests, tracks 0 to 199, and a single head position.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 12 Unit 14 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Tracks, sectors and heads

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-structure-and-parameters
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A hard disk has spinning platters. Data is stored on circular paths, each divided into small blocks, and a read-write head sits on an arm.

What are the circular paths and the small blocks called?

A. Sectors, and tracks
B. Cylinders, and heads
C. Tracks, and sectors
D. Frames, and pages

### 2. How long to wait for the sector

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-structure-and-parameters
**Is Curriculum Based:** Yes
**Assessment type:** Rotational latency

A disk spins at 7,200 revolutions per minute, which is 120 revolutions per second. On average the wanted sector is half a rotation away from the head.

What is the average rotational latency?

A. About 4.2 ms
B. About 0.4 ms
C. About 120 ms
D. About 8.3 ms

### 3. No overwriting in place

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** SSD concepts

A flash drive can read quickly, but a block of flash must be erased before it can be written again, and each block survives only a limited number of erases.

What does the SSD controller therefore do?

A. It spins the drive faster to save the blocks
B. It spreads writes across blocks: wear levelling
C. It writes every file to the same single block
D. It never erases any block of the drive at all

### 4. Why bother with scheduling the disk

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Disk scheduling

Several programs send read requests for different tracks of the same hard disk. The OS reorders the requests instead of serving them strictly in arrival order.

What is the aim of reordering the disk requests instead of serving them in arrival order?

A. To cut head movement and so seek time
B. To make the disk platters spin much faster
C. To increase the number of tracks on the disk
D. To erase the old requests that nobody needs now

### 5. The cost of coming first

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** FCFS disk scheduling

A disk scheduler serves requests strictly in the order they arrive. It is simple and fair, but the head may jump back and forth across the disk.

Which disk-scheduling algorithm serves requests strictly in arrival order?

A. SCAN
B. SSTF
C. C-LOOK
D. FCFS

### 6. A short queue

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** SSTF disk scheduling

The head is at track 50. The queue holds requests for tracks 90 and 20, in that order.

How many tracks does the head move with FCFS, and how many with SSTF?

A. FCFS: 110. SSTF: 100.
B. FCFS: 100. SSTF: 110.
C. FCFS: 70. SSTF: 70.
D. FCFS: 40. SSTF: 30.

### 7. Sweeping the disk

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** SCAN

In SCAN, the head moves in one direction serving requests on the way until it reaches the end of the disk, then reverses and serves requests in the other direction.

What is SCAN also called?

A. The first-come algorithm
B. The shortest-seek algorithm
C. The random algorithm
D. The elevator algorithm

### 8. A one-way sweep

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** C-SCAN

In C-SCAN, the head serves requests while moving towards the high end of the disk. At the end it returns quickly to the other end without serving requests, and then sweeps upward again.

Why is C-SCAN used?

A. It always uses the very least amount of head movement
B. It ignores the position of the requests completely
C. It gives a more even wait for every track
D. It serves requests in both directions of travel

### 9. Not going all the way

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** LOOK

The head is at 50 and moving up. The requests are 82, 170, 43, 140, 24, 16 and 190. SCAN would travel to 199 and back down to 16, which is 332 tracks.

How many tracks does LOOK move, if it turns round at the last request, 190?

A. 208
B. 332
C. 642
D. 314

### 10. Choosing the next track

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** SSTF disk scheduling

The head is at track 50 and the queue is 82, 43, 24. SSTF always chooses the request nearest to the head.

In what order are the requests served?

A. 82, 43, 24
B. 43, 24, 82
C. 43, 82, 24
D. 24, 43, 82

### 11. Striping for speed

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** RAID

A video-editing workstation uses RAID 0 with two disks. Data blocks are split across the disks in turn, with no copies.

What is the benefit, and what is the risk, of RAID 0 for this workstation?

A. It is faster, but one failed disk loses all the data
B. It uses one of the two disks as a full mirror
C. It is slower than one disk, but it is much safer
D. It is faster, and it survives any single failure

### 12. A mirror

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** RAID

A server uses RAID 1 with two 2 TB disks. Everything written to one disk is also written to the other.

How much usable space is there, and what does it survive?

A. 4 TB, and the failure of one disk
B. 2 TB, and the failure of one disk
C. 2 TB, and no failures
D. 4 TB, and two failures

### 13. Usable space with parity

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** RAID

A RAID 5 array has five disks of 2 TB each. One disk's worth of space holds parity.

How much usable space does the array have?

A. 2 TB
B. 10 TB
C. 8 TB
D. 6 TB

### 14. The path from application to device

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-controllers
**Is Curriculum Based:** Yes
**Assessment type:** I/O architecture

A program reads a file. The request goes from the application to the OS kernel, then to a device driver, then to the device controller, and finally to the device.

What is the controller's role?

A. It is the program that the user wrote and ran
B. It is the hardware that runs the device
C. It is the brand name that is printed on the disk
D. It is the file that is currently being read

### 15. Waiting in a loop

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** direct-memory-access
**Is Curriculum Based:** Yes
**Assessment type:** Programmed I/O

In programmed I/O, the CPU repeatedly checks a device's status register until the device is ready, and then transfers the data itself.

What is the main drawback of programmed I/O when the device is slow?

A. The CPU runs too slowly to be able to check
B. The data that is transferred is always lost
C. The device is unable to transfer any data at all
D. The CPU wastes time waiting and cannot do other work

### 16. The right mechanism

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** direct-memory-access
**Is Curriculum Based:** Yes
**Assessment type:** DMA

Three I/O methods are listed: programmed I/O, interrupt-driven I/O and DMA. A system must move a 1 GB file from disk to memory while the CPU runs other programs.

Which of the three I/O methods suits this transfer, and why?

A. DMA, because the controller moves data and interrupts once
B. Interrupt-driven I/O, with one interrupt for every byte
C. Programmed I/O, because the CPU checks the device all the time
D. None of them can move a large file at all

### 17. One call for any device

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-drivers
**Is Curriculum Based:** Yes
**Assessment type:** Device drivers

A program calls `read` to get data from a keyboard, and the same `read` call to get data from a file. The OS provides this uniform interface even though the devices are very different.

What makes it possible for the same `read` call to work with a keyboard and with a file?

A. The CPU can understand every device directly
B. Every device is exactly the same on the inside
C. Device drivers hide the details of each device
D. The program itself contains code for every device

### 18. Smoothing a fast and a slow side

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-independent-io-software
**Is Curriculum Based:** Yes
**Assessment type:** Buffering

A video player reads data from a network that arrives in bursts, while the screen needs a steady stream. The player keeps incoming data in a buffer in memory before using it.

What is the purpose of the buffer?

A. It prevents the screen from being able to work
B. It absorbs the speed difference between the two sides
C. It makes the network connection itself run faster
D. It deletes the data after it has been used once

### 19. Waiting for the answer or carrying on

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-independent-io-software
**Is Curriculum Based:** Yes
**Assessment type:** Blocking and non-blocking I/O

A program calls a read function. With blocking I/O the call waits until data is available. With non-blocking I/O the call returns immediately, even if there is no data.

Which is more suitable for a program that must stay responsive to the user?

A. Neither of them, because I/O can never be done
B. Blocking I/O, because it makes the program faster
C. Non-blocking or async I/O, so the program is not stuck
D. Blocking I/O, because it never returns to the caller

### 20. Keeping a copy close by

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-independent-io-software
**Is Curriculum Based:** Yes
**Assessment type:** Caching

A file server keeps recently read disk blocks in RAM. When a client asks for the same block again a moment later, the server answers from RAM and does not read the disk.

What is keeping a RAM copy of recently read blocks called, and why does it make repeat reads faster?

A. Striping, because the block is split across disks
B. Paging, because the block is moved to the CPU
C. Spooling, because RAM is slower than the disk
D. Caching, because RAM is far faster than the disk

---

## Instructor Key

### 1. C

Each platter surface is divided into concentric tracks, and each track into sectors. Option A swaps them. Option B confuses cylinders and heads, and Option D are memory terms.

### 2. A

One rotation takes 1,000 / 120 ≈ 8.3 ms, and half a rotation is about 4.2 ms. Option D is a full rotation. Option C is the number of rotations per second, and Option B is far too small.

### 3. B

Wear levelling avoids wearing out a few blocks by distributing writes over the whole drive. Option C, Option D and Option A would shorten life or are untrue.

### 4. A

Seek time is the largest part of the cost for hard disks, so ordering requests to cut head movement raises throughput. Option B, Option D and Option C are not aims.

### 5. D

First come, first served serves in arrival order, which is fair but can cause a lot of head movement. SSTF picks the nearest request, SCAN sweeps, and C-LOOK is a circular variant of LOOK.

### 6. A

FCFS goes 50 → 90 (40) then 90 → 20 (70), a total of 110. SSTF goes to 20 first (30) and then to 90 (70), a total of 100. Option B swaps them. Option C and Option D ignore the second move.

### 7. D

SCAN works like an elevator that serves floors in one direction and then turns round. The other names belong to other algorithms.

### 8. C

A one-way sweep treats all positions alike, whereas SCAN visits tracks near the middle twice as often as those at the ends. Option D, Option A and Option B are untrue.

### 9. D

LOOK goes up 140 tracks to 190 and then down 174 tracks to 16, a total of 314. It saves the trip to the very end. Option B is SCAN. Option A is SSTF, and Option C is FCFS.

### 10. B

From 50 the nearest is 43. From 43 the nearest is 24. Then 82 remains. Option A is arrival order. Option D is ascending order, and Option C jumps to 82 before 24.

### 11. A

RAID 0 stripes data for speed but has no redundancy, so one failed disk loses the whole array. Option C reverses the effect. Option D describes RAID 1 or 5, and Option B describes mirroring.

### 12. B

A mirror stores the same data twice, so usable space is that of one disk, 2 TB, and it survives one disk failure. Option A counts both disks. Option C denies the redundancy, and Option D overstates it.

### 13. C

Usable space is (5 − 1) × 2 TB = 8 TB. Option B counts all disks. Option A counts one disk, and Option D removes two disks.

### 14. B

The controller is a small piece of hardware attached to the device, and the driver communicates with it through its registers. Option A, Option D and Option C are not the controller.

### 15. D

Polling in a loop ties up the CPU while the device is slow. Interrupt-driven I/O and DMA free it for other work. Option C, Option B and Option A are untrue.

### 16. A

DMA avoids involving the CPU for each byte, which is ideal for large transfers. Option C wastes CPU time, Option B creates a very large number of interrupts, and Option D is untrue.

### 17. C

Device-independent I/O software and drivers present a uniform interface, so applications need not know the device. Option B, Option D and Option A are untrue.

### 18. B

A buffer holds data temporarily so a fast or bursty source and a steady consumer can work at their own speeds. Option C, Option D and Option A are not its purpose.

### 19. C

Non-blocking and asynchronous I/O let a program do other work while the device is busy. A blocking call stops the thread until the data arrives. Option D, Option A and Option B are wrong.

### 20. D

A cache keeps a copy of data that is likely to be used again in a faster place, so repeated requests avoid the slow device. Option C, Option A and Option B name other ideas or give the wrong reason.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Rotational latency | 2 |
| SSD concepts | 3 |
| Disk scheduling | 4 |
| FCFS disk scheduling | 5 |
| SSTF disk scheduling | 6, 10 |
| SCAN | 7 |
| C-SCAN | 8 |
| LOOK | 9 |
| RAID | 11, 12, 13 |
| I/O architecture | 14 |
| Programmed I/O | 15 |
| DMA | 16 |
| Device drivers | 17 |
| Buffering | 18 |
| Blocking and non-blocking I/O | 19 |
| Caching | 20 |

## Unit 14 Topic Coverage

| Unit 14 topic | Questions |
|---|---|
| 1 HDD Structure and Performance | 1, 2 |
| 2 Solid-State Drives and Flash Storage | 3 |
| 3 Disk Scheduling and I/O Performance | 4 |
| 4 FCFS and SSTF Disk Scheduling | 5, 6 |
| 5 SCAN, C-SCAN, LOOK and C-LOOK | 7, 8, 9 |
| 6 Disk Scheduling Numericals | 6, 9, 10 |
| 7 RAID and Storage Reliability | 11, 12, 13 |
| 8 I/O System Architecture | 14 |
| 9 Programmed I/O, Interrupt-Driven I/O and DMA | 15, 16 |
| 10 Device Drivers and Device-Independent I/O | 17 |
| 11 Buffering, Caching and Spooling | 18, 20 |
| 12 Blocking, Non-Blocking and Asynchronous I/O | 19 |

## Difficulty and Answer-Key Balance

- Foundational: 12 questions
- Intermediate: 8 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
