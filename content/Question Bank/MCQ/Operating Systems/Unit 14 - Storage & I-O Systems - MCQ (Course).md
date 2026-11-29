# Operating Systems 14: Storage & I/O Systems — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 12 Unit 14 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The time to reach a sector

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-structure-and-parameters
**Is Curriculum Based:** Yes
**Assessment type:** Disk access time

A hard disk needs 4 ms for the arm to move to the right track (seek time), 4 ms on average for the right sector to rotate under the head (rotational latency), and 0.1 ms to transfer the data.

What is the average time to read one block?

A. 8 ms
B. 4.1 ms
C. 8.1 ms
D. 0.1 ms

### 2. A drive with nothing to move

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** SSD concepts

A laptop uses a solid-state drive, or SSD, instead of a hard disk. It starts programs much faster, especially when it reads many small files from scattered places.

What is the main reason an SSD reads many small scattered files faster than a hard disk?

A. No moving arm or platter, so no seek or spin delay
B. An SSD has a much bigger arm than a hard disk
C. An SSD keeps all of its data inside the CPU
D. An SSD spins faster than any hard disk can

### 3. Following the queue in order

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** FCFS disk scheduling

The disk head is at track 50. Requests arrive for tracks 82, 170, 43, 140, 24, 16 and 190, in this order. FCFS serves them in the order they arrived.

How many tracks does the head move in total?

A. 208
B. 642
C. 314
D. 332

### 4. Always the nearest request

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** SSTF disk scheduling

With the same requests and the head at 50, SSTF always serves the request closest to the current head position. The order is 43, 24, 16, 82, 140, 170, 190.

What is the total head movement, and what is a weakness of SSTF?

A. 208 tracks, and distant requests may starve
B. 208 tracks, and it always moves in one direction
C. 332 tracks, and it serves requests in arrival order
D. 642 tracks, and it is perfectly fair

### 5. The elevator that turns round early

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** SCAN and LOOK

The head is at 50 and is moving towards higher tracks. SCAN goes all the way to the last track, 199, before it reverses. LOOK reverses at the last request, 190. The requests are 82, 170, 43, 140, 24, 16 and 190, and after reversing both serve the low requests down to 16.

How many tracks does the head move under SCAN, and how many under LOOK?

A. SCAN 208 tracks, and LOOK 208 tracks
B. SCAN 332 tracks, and LOOK 314 tracks
C. SCAN 642 tracks, and LOOK 642 tracks
D. SCAN 314 tracks, and LOOK 332 tracks

### 6. Which algorithm for a busy disk?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** disk-scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Algorithm selection

A busy file server's disk has a heavy and constant stream of requests. The administrator wants good throughput without starving requests at the edges of the disk.

Which scheduling algorithm family is a good choice?

A. SSTF, which always serves the nearest request
B. FCFS, which always serves in arrival order
C. Random order, which is the fairest of all
D. SCAN or C-SCAN, which sweep across the disk

### 7. Four disks, one array

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** storage-management-overview-of-mass-storage-structure
**Is Curriculum Based:** Yes
**Assessment type:** RAID

A storage array uses RAID 5 with four disks of 1 TB each. RAID 5 spreads data and one disk's worth of parity across all the disks.

How much usable space does it have, and how many disk failures can it survive?

A. 4 TB, and one disk failure
B. 2 TB, and two disk failures
C. 3 TB, and one disk failure
D. 3 TB, and two disk failures

### 8. One printer for many applications

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-drivers
**Is Curriculum Based:** Yes
**Assessment type:** Device drivers

A company replaces its printer with a new model from another manufacturer. The applications do not need to change, because the OS provides a driver for the new printer and the applications still use the same `write` call.

What does the printer driver do so that the applications do not need to change?

A. It makes the new printer print faster than before
B. It stores a copy of every document on the disk
C. It installs the applications on the computer
D. It translates standard I/O requests into device commands

### 9. One interrupt per block

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** direct-memory-access
**Is Curriculum Based:** Yes
**Assessment type:** DMA

A disk reads a 4 KB block into memory. In interrupt-driven I/O, the device interrupts the CPU for every byte. With DMA, the controller moves the whole block into memory by itself and interrupts the CPU once at the end.

How many interrupts occur for one 4 KB block (4,096 bytes) in each case?

A. Interrupt-driven: 4,096. DMA: 4,096
B. Interrupt-driven: 4. DMA: 1
C. Interrupt-driven: 4,096. DMA: 1
D. Interrupt-driven: 1. DMA: 4,096

### 10. Print now, work on

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Storage & I/O Systems
**Subtopic:** device-independent-io-software
**Is Curriculum Based:** Yes
**Assessment type:** Spooling and asynchronous I/O

A word processor sends a long document to the printer. The OS stores the document in a spool queue on disk and lets the application carry on at once, while the printer prints it later.

Which two ideas are shown when the OS queues the document on disk and lets the application carry on?

A. Spooling, and asynchronous I/O
B. Compaction, and thrashing
C. Paging, and segmentation
D. Mutual exclusion, and deadlock

---

## Instructor Key

### 1. C

Access time is seek plus rotational latency plus transfer: 4 + 4 + 0.1 = 8.1 ms. Option B leaves out one of the 4 ms parts. Option A leaves out the transfer, and Option D is only the transfer.

### 2. A

Flash memory is accessed electronically, so random reads cost almost the same as sequential reads. A hard disk must move its head and wait for rotation. Option D, Option B and Option C are untrue.

### 3. B

The moves are 32, 88, 127, 97, 116, 8 and 174, which add up to 642. Option A is the SSTF total. Option D is the SCAN total, and Option C is the LOOK total.

### 4. A

The moves are 7, 19, 8, 66, 58, 30 and 20, which add up to 208. SSTF can leave far-away requests waiting if nearer ones keep arriving. Option D is the FCFS figure. Option B describes SCAN, and Option C describes FCFS.

### 5. B

SCAN: 149 up to track 199, then 183 down to track 16, which is 332. LOOK: 140 up to track 190, then 174 down to 16, which is 314. LOOK saves the unneeded travel to the end. Option D swaps them. Option A and Option C are the other algorithms' figures.

### 6. D

Sweeping algorithms give good throughput under heavy load and a bounded wait, because every request is reached on a sweep. SSTF can starve distant requests, and FCFS wastes head movement. Option B is fair but slow, Option A risks starvation, and Option C wastes movement.

### 7. C

RAID 5 uses the equivalent of one disk for parity, so usable space is (4 − 1) × 1 TB = 3 TB, and it survives one failed disk. Option A ignores parity. Option D overstates the tolerance, and Option B describes RAID 6 or RAID 10.

### 8. D

Device drivers hide the details of each device behind a common interface, so the rest of the OS and the applications stay device-independent. Option A, Option B and Option C are not its role.

### 9. C

With a byte-by-byte interrupt there are 4,096 interrupts, and with DMA there is one when the transfer is done, leaving the CPU free in between. Option D swaps the schemes. Option B and Option A have no basis.

### 10. A

Spooling queues output for a device that serves one job at a time, and asynchronous I/O lets the caller continue without waiting. Option B, Option C and Option D name unrelated concepts.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Disk access time | 1 |
| SSD concepts | 2 |
| FCFS disk scheduling | 3 |
| SSTF disk scheduling | 4 |
| SCAN and LOOK | 5 |
| Algorithm selection | 6 |
| RAID | 7 |
| Device drivers | 8 |
| DMA | 9 |
| Spooling and asynchronous I/O | 10 |

## Unit 14 Topic Coverage

| Unit 14 topic | Questions |
|---|---|
| 1 HDD Structure and Performance | 1 |
| 2 Solid-State Drives and Flash Storage | 2 |
| 3 Disk Scheduling and I/O Performance | 3 |
| 4 FCFS and SSTF Disk Scheduling | 3, 4 |
| 5 SCAN, C-SCAN, LOOK and C-LOOK | 5, 6 |
| 6 Disk Scheduling Numericals | 6 |
| 7 RAID and Storage Reliability | 7 |
| 8 I/O System Architecture | 8 |
| 9 Programmed I/O, Interrupt-Driven I/O and DMA | 9 |
| 10 Device Drivers and Device-Independent I/O | 8 |
| 11 Buffering, Caching and Spooling | 9, 10 |
| 12 Blocking, Non-Blocking and Asynchronous I/O | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 4 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
