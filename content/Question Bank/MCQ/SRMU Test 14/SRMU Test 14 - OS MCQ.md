# SRMU Test 14 - Operating Systems MCQ (replacement set)

Eight fresh Operating Systems questions, written because the existing OS bank was served to the same college in Baseline Assessment - 2028 on 2 September 2026 and cannot be reused a week later. With questions 1 and 2 of `SRMU Test 14 - MCQ` these make the ten OS questions the test needs.
Subject `tactical`, 2 marks each, no tags, all `hard`. Explanations below are the authoring record; the uploaded questions carry none.

## Question 1 (hard / apply / memory-management / structure-of-the-page-table)

A 32-bit system pages memory in 4 KB pages, and each page table entry occupies 4 bytes. If the operating system kept one flat, single-level page table per process, how much memory would that table alone occupy for a single process?

1. About 4 kilobytes
2. About 1 megabyte
3. About 4 megabytes **(correct)**
4. About 1 gigabyte

**Answer:** 3

**Explanation:** A 32-bit address space holds 2^32 bytes, and 4 KB pages divide it into 2^20 pages, so the table needs about a million entries at 4 bytes each, which is 4 MB. The 4 kilobyte answer is the tempting one, because it is the page size and a table is easy to picture as fitting in one page, but it is the number of pages, not the page size, that sets the table's length. One megabyte is the entry count mistaken for a byte count. Four megabytes of contiguous, resident memory for every process is exactly why real systems use multilevel, hashed or inverted page tables instead.

## Question 2 (hard / apply / memory-management / page-replacement)

A process with three page frames, all initially empty, issues the reference string 7, 0, 1, 2, 0, 3, 0, 4, 2, 3. The system replaces pages using least-recently-used. How many page faults does the string produce?

1. Six page faults
2. Seven page faults
3. Ten page faults
4. Eight page faults **(correct)**

**Answer:** 4

**Explanation:** The three empty frames make the first three references faults. Reference 2 evicts 7, the second 0 hits, 3 evicts 1, the third 0 hits, 4 evicts 2, 2 evicts 3, and 3 evicts 0: eight faults and two hits. Six is the tempting answer, because that is what an optimal policy achieves on this string by looking ahead and evicting pages with no future reference, and it is the standard yardstick LRU is measured against. Ten would mean every reference faulted, which the two repeats of 0 rule out.

## Question 3 (hard / apply / memory-management / hdd-scheduling)

A disk of 200 cylinders has its head at cylinder 53, with pending requests for cylinders 98, 183, 37, 122, 14, 124, 65 and 67. Serving them first-come first-served moves the head 640 cylinders in total. How far does the head travel under shortest-seek-time-first instead?

1. About 236 cylinders **(correct)**
2. About 640 cylinders
3. About 169 cylinders
4. About 331 cylinders

**Answer:** 1

**Explanation:** Shortest-seek-time-first always takes the nearest pending request: 65, 67, 37, 14, 98, 122, 124, 183, whose seeks are 12, 2, 30, 23, 84, 24, 2 and 59, summing to 236. The 169 figure is the tempting one, because it is the straight-line distance from 14 to 183 and looks like the least the head could possibly move, but the head starts at 53 in the middle and has to double back to reach 14 before climbing to 183. The 640 figure is the first-come first-served total the question already supplies.

## Question 4 (hard / analyze / synchronization-and-deadlocks / deadlock-detection)

A system has resource types with several identical instances each. The detection routine builds a resource-allocation graph and finds a cycle in it. What may the operating system conclude at that point?

1. That the system is deadlocked and must abort a process
2. Nothing certain; a cycle need not mean deadlock here **(correct)**
3. That the system is safe, since free instances remain
4. That no cycle can form once instances are identical

**Answer:** 2

**Explanation:** When every resource type has exactly one instance, a cycle in the graph is both necessary and sufficient for deadlock. With multiple instances it is only necessary: a process outside the cycle may still hold an instance of a resource inside it, and when that process finishes and releases the instance, the cycle resolves itself. Concluding deadlock is the tempting answer, because the single-instance rule is the one usually memorised, but acting on it here would abort a process that was never stuck. Concluding safety is equally unjustified, and cycles certainly can form.

## Question 5 (hard / analyze / synchronization-and-deadlocks / classic-problems-of-synchronization)

A library catalogue uses the first readers-writers solution, in which a writer may enter only when no reader is inside. Search traffic is continuous and overlapping, so the reader count never reaches zero. The nightly index rebuild has not run for a week, and no thread has crashed. What is going on?

1. The writer and the readers are deadlocked over the mutex
2. The writer's request was dropped when the queue overflowed
3. The reader count has overflowed and wrapped below zero
4. The writer starves, as readers keep the count above zero **(correct)**

**Answer:** 4

**Explanation:** The first readers-writers solution gives readers priority by design, so a steady stream of overlapping readers holds the count above zero indefinitely and the writer waits forever. Nothing is blocked in a cycle and nothing has failed: this is starvation, and the remedy is the writer-priority variant, which makes new readers queue behind a waiting writer. Deadlock is the tempting answer, because a week-long stall looks terminal, but the readers are entering and leaving freely, which a deadlock would prevent. A dropped request or a wrapped counter would be a defect; this behaviour is the algorithm working as specified.

## Question 6 (hard / analyze / synchronization-and-deadlocks / semaphores)

A bounded-buffer implementation uses the counting semaphores `empty` and `full` correctly, but a developer deletes the mutex around the steps that pick a slot and write to it, reasoning that the counting semaphores already cap how many producers can proceed. With two producers, items are occasionally overwritten. Why?

1. They were initialised to values that do not match the buffer size
2. Deleting the mutex leaves the semaphore operations non-atomic
3. They bound how many producers proceed, not which slot each takes **(correct)**
4. The buffer is too small for two producers to share it safely

**Answer:** 3

**Explanation:** The `empty` semaphore guarantees that at most as many producers run as there are free slots, but both admitted producers then read the shared insert index, get the same value, and write to the same slot before either advances it. Counting controls admission; the mutex is what makes choosing and claiming a slot indivisible. The non-atomic answer is the tempting one, because it correctly names atomicity as the missing property, but semaphore operations are atomic in their own right and stay so; what lost atomicity is the index update. Initialisation and buffer size are not implicated: the same defect appears at any size.

## Question 7 (hard / analyze / processes-and-scheduling / multithreading-models)

A runtime multiplexes many user-level threads onto a single kernel thread. One of those threads issues a blocking read on a socket that will not have data for several seconds. What happens to the process's other threads while it waits?

1. Only the reader stalls; the runtime schedules the rest
2. All stall, as the kernel sees one schedulable thread **(correct)**
3. All stall, because the runtime holds one global lock
4. Only the reader stalls, and it migrates to another core

**Answer:** 2

**Explanation:** In a many-to-one model the kernel knows nothing about the user threads; it schedules the single kernel thread, and a blocking system call takes that thread off the processor, so the whole process halts however many user threads are runnable. The global-lock answer reaches the right outcome for the wrong reason, and the reason is what a fix depends on: no lock is involved, so removing one would change nothing, whereas mapping threads one-to-one or many-to-many gives the kernel something else to run. The answers where only the reader stalls describe one-to-one mapping, and a many-to-one process cannot use a second core at all.

## Question 8 (hard / apply / file-systems-and-protection / file-system-structure)

A file system uses 4 KB blocks and 4-byte block pointers. Each inode carries 12 direct pointers, one single indirect pointer and one double indirect pointer. What is the largest file the inode can address?

1. About 4 megabytes
2. About 4 terabytes
3. About 64 gigabytes
4. About 4 gigabytes **(correct)**

**Answer:** 4

**Explanation:** A 4 KB block holds 4096/4, or 1024, pointers. The direct pointers reach 12 blocks, the single indirect reaches 1,024 and the double indirect reaches 1,024 x 1,024, or 1,048,576, for about 1,049,612 blocks of 4 KB each: close to 4 GB. Four megabytes is the tempting answer, because 1,024 blocks of 4 KB is exactly that and the single indirect level is the one most easily pictured, but the double indirect level multiplies the reach by another 1,024 and dominates the total. This is why a third, triple indirect pointer exists in the classic inode: without it, files stop at gigabytes.
