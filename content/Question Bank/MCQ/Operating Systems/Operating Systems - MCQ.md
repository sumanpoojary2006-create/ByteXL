# Operating Systems - MCQ

Section 2 of the assessment: 10 questions, 1 mark each.
Subject `tactical`, no tags. Topics and subtopics use ByteXL's existing operating-systems taxonomy. Explanations below are the authoring record; the uploaded questions carry none.

## Question 1 (medium / apply / processes-and-scheduling / scheduling-algorithms)

An animation lab renders one job at a time. Three jobs are queued at the same instant with CPU bursts of 8 ms, 4 ms and 2 ms, in that order. The lab currently runs them first-come first-served and is considering shortest-job-first instead. By how much would the average waiting time change?

1. It would fall by 4 ms, from roughly 6.7 ms to roughly 2.7 ms **(correct)**
2. It would not change; the same three jobs still have to run
3. It would fall by 2 ms, as only the last job changes position
4. It would fall by 6 ms, since the 8 ms job now runs at the end

**Answer:** 1

**Explanation:** Under first-come first-served the jobs wait 0, 8 and 12 ms, an average of 20/3 or about 6.7 ms. Shortest-job-first runs them as 2, 4, 8, so the waits become 0, 2 and 6 ms, an average of 8/3 or about 2.7 ms: a drop of 4 ms. The no-change answer is the tempting one, because the total CPU time really is identical and the last job still finishes at 14 ms either way, but waiting time measures time spent in the ready queue, and putting short jobs first cuts what the others sit through. The 2 ms and 6 ms figures come from reordering only part of the queue rather than all three.

## Question 2 (medium / analyze / processes-and-scheduling / scheduling-criteria)

A shared build server dispatches jobs strictly by priority. A low-priority log-compaction job has been sitting in the ready queue for two days while higher-priority builds keep arriving. The scheduler is behaving exactly as configured. What is happening, and what is the standard remedy?

1. Deadlock; the compaction job is waiting on a lock a build holds
2. Thrashing; the server lacks the memory to admit the job
3. Starvation; raise a job's priority the longer it has waited **(correct)**
4. Priority inversion; the job holds a lock the builds are after

**Answer:** 3

**Explanation:** Nothing is blocked and nothing is broken: the job is runnable and keeps losing the CPU to newer, higher-priority work, which is starvation, and the usual fix is aging, where a job's effective priority rises with time spent waiting. Deadlock is the tempting answer because the symptom looks like a permanent stall, but a deadlocked job is blocked on a resource, not sitting ready to run. Priority inversion is the reverse situation, where a low-priority job holds something the high-priority ones need. Thrashing would show as constant paging, not as one job never being picked.

## Question 3 (hard / analyze / synchronization-and-deadlocks / deadlock-prevention)

Two payment workers each need to lock two tables. Worker A locks orders and then waits for ledger; worker B locks ledger and then waits for orders. Both stop responding. The team's fix is to require every worker to acquire table locks in alphabetical order. Which of the four deadlock conditions does that remove?

1. Mutual exclusion, because the tables stop being exclusive
2. Circular wait, because no cycle of waiting can now form **(correct)**
3. Hold and wait, because a worker now takes only one lock
4. No preemption, because locks can now be taken away

**Answer:** 2

**Explanation:** A global ordering means every worker requests locks in the same direction, so a cycle of waiting cannot close: the worker holding the alphabetically later lock is never waiting for an earlier one. Hold and wait is the tempting answer, since the fix clearly changes how locks are taken, but each worker still holds one lock while requesting the second; removing hold and wait would mean grabbing both at once or none. The tables remain mutually exclusive, and nothing was made preemptible, so those two conditions are untouched.

## Question 4 (hard / apply / synchronization-and-deadlocks / deadlock-avoidance)

A lab server shares 12 identical licence tokens among three long-running jobs. J0 holds 5 tokens and may need 10 in total; J1 holds 2 and may need 4; J2 holds 2 and may need 9. Three tokens are free. Applying the banker's algorithm, is this state safe?

1. Safe; each job can be handed its maximum straight away
2. Unsafe; the outstanding needs together exceed 12 tokens
3. Unsafe; no job's remaining need fits in three free tokens
4. Safe; J1 can finish first, releasing enough for J0, then J2 **(correct)**

**Answer:** 4

**Explanation:** Remaining needs are 5, 2 and 7. J1 needs 2 and three are free, so it can finish and return all 4, leaving 5 free. That covers J0's need of 5, which finishes and returns 10, leaving 10 free, which covers J2's 7. A safe sequence exists, so the state is safe. The answer that the needs exceed the supply is the tempting one, because 5 + 2 + 7 really is more than 12, but the banker's algorithm asks whether the jobs can be finished one after another, reusing tokens as each releases them, not whether all maximums can be met at once. The claim that no job's need fits is simply false, since J1's remaining need is 2.

## Question 5 (medium / analyze / synchronization-and-deadlocks / the-critical-section-problem)

A ticket counter service runs two threads. Each one reads the seats-sold total, adds one, and writes the new value back, with no lock around the three steps. After 1,000 confirmed sales the recorded total reads 987. What explains the shortfall?

1. Both threads read the same total before either wrote back **(correct)**
2. The processor discarded writes because the counter overflowed
3. Thirteen sales failed and were silently rolled back instead
4. Integer addition cannot be performed by two threads at once

**Answer:** 1

**Explanation:** Reading, adding and writing is three operations, and a thread can be switched out between them. When both threads read the same value, each adds one to it and each writes it back, two sales leave the counter one higher instead of two, which is exactly the kind of loss the numbers show. The rolled-back-sales answer is the tempting one because it also accounts for 13 missing entries, but the sales were confirmed; the loss is in the counter, not in the transactions. Overflow does not apply at these magnitudes, and threads can certainly perform arithmetic concurrently: the problem is the unprotected sequence, not the addition.

## Question 6 (hard / analyze / memory-management / page-replacement)

Noticing heavy paging in a batch job, an administrator doubles the number of page frames it is given, expecting fewer page faults. The job uses FIFO page replacement, and after the change the fault count is higher than before. What does this tell the administrator?

1. The extra frames were never really granted to the job at all
2. FIFO can fault more with more frames; a known anomaly **(correct)**
3. Page faults rise with extra frames under every policy
4. The job's working set expanded because memory was free

**Answer:** 2

**Explanation:** FIFO evicts by arrival order rather than by use, so a larger set of frames can change the eviction order for the worse. This is Belady's anomaly, and it is the reason the result is surprising but not impossible. The misconfiguration answer is the tempting one, because assuming a mistake is the natural first reaction to a backwards result, but the behaviour is a documented property of FIFO and needs no error to explain it. The claim that faults always rise with more frames is false and would make paging pointless; stack policies such as LRU are provably immune to the anomaly. A working set is a property of the program's references, not of how much memory happens to be free.

## Question 7 (medium / analyze / memory-management / thrashing)

A server sits at 8% CPU utilisation while its disk runs constantly and nearly every process is blocked waiting for pages to be read in. Reading the low CPU figure as spare capacity, the administrator starts several more processes, and throughput drops further still. What is going on?

1. The CPU is faulty and cannot deliver the capacity it reports
2. The disk is failing, which no memory change can address
3. The processes have deadlocked over a lock each one holds
4. The system is thrashing, and more processes make it worse **(correct)**

**Answer:** 4

**Explanation:** When the resident processes together need more memory than the machine has, each one keeps evicting pages the others are about to use, so the CPU idles while the disk saturates. That is thrashing, and admitting more processes shrinks each one's share of frames further, which is why throughput fell rather than rose. Deadlock is the tempting answer given that everything is stalled, but deadlocked processes wait on each other and generate no disk traffic at all, whereas here the disk never stops. A faulty CPU or a failing disk would not respond to the process count in this way.

## Question 8 (easy / apply / memory-management / paging)

A system uses 4 KB pages. A process asks for 9 KB of memory, so the operating system allocates three pages to it. Roughly 3 KB of the last page is never used. What is that unused space called, and where does it sit?

1. External fragmentation, in the gaps between the pages
2. Thrashing, because the final page is not fully used
3. Internal fragmentation, inside the last allocated page **(correct)**
4. A page fault, raised whenever the unused gap is touched

**Answer:** 3

**Explanation:** Memory is handed out in whole pages, so a request that does not divide evenly leaves waste inside the last page allocated to the process. Waste inside an allocated block is internal fragmentation. External fragmentation is the tempting answer because the two names are learned together, but it describes free space stranded between allocations, which paging is specifically designed to avoid. Thrashing is about excessive paging activity, and a page fault is an event raised when a referenced page is not resident, neither of which describes unused space.

## Question 9 (easy / understand / operating-systems-overview / system-calls)

An intern asks why their C program cannot write to the disk controller directly, and instead has to call write(), which switches the CPU into kernel mode and back. What is the reason for that detour?

1. Device access is privileged, so only the kernel is allowed to perform it **(correct)**
2. C cannot address hardware; assembly would reach the disk directly
3. The disk controller is too slow to be driven by a user program
4. Kernel mode runs faster, so writes are sent there for speed

**Answer:** 1

**Explanation:** Instructions that touch device registers are privileged and only execute in kernel mode, so a user program has to ask the kernel to act on its behalf; the system call is that request, and the mode switch is what keeps one program from corrupting another's files or the device itself. The assembly answer is the tempting one, since assembly does give lower-level access than C, but the restriction is enforced by the hardware's privilege level and applies whatever language the program is written in. Kernel mode is not faster, and the controller's speed has nothing to do with who is allowed to drive it.

## Question 10 (medium / evaluate / file-systems-and-protection / allocation-method)

A campus media archive holds lecture recordings that are written once, never edited afterwards, and always played back from start to finish. The team is choosing a file allocation method for the archive volume. Which choice best suits that access pattern, and what does it cost them?

1. Linked; no fragmentation, but each block chases a pointer
2. Contiguous; fast sequential reads, but it fragments the disk **(correct)**
3. Indexed; quick random access, but every read consults the index
4. Any of the three; disk scheduling decides sequential speed anyway

**Answer:** 2

**Explanation:** Contiguous allocation places a file's blocks next to each other, which is exactly what a start-to-finish read wants, and its usual drawbacks barely apply here: files that are written once and never extended do not run into a neighbouring file, though the volume still fragments over time as recordings are deleted. Linked allocation is the tempting answer because it avoids that fragmentation entirely, but it scatters blocks and makes the head chase a pointer for each one, which is the cost this workload can least afford. Indexed allocation buys random access the archive never uses, and the any-of-them answer confuses scheduling with layout.
