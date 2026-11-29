# Operating Systems 5: CPU Scheduling — 20 Higher-Order MCQs (Backup)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** CPU Scheduling
- **Chapter:** Unit 5
- **Scope:** All 9 Unit 5 topics (The CPU Scheduling Problem; Preemptive and Non-Preemptive Scheduling; Scheduling Criteria and Performance Metrics; First-Come, First-Served; SJF and SRTF; Priority Scheduling and Aging; Round Robin; Multilevel Queue and Multilevel Feedback Queue; CPU Scheduling Numericals)
- **Taxonomy:** Subject `tactical`, topics `processes-thread-and-process-scheduling` (subtopics `preemptive-and-non-preemptive`, `waiting-time`, `turnaround-time`, `fcfs-sjf-rr`) and `processes-and-scheduling` (subtopics `cpu-scheduling-basic-concepts`, `scheduling-algorithms`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, address or counter represents. Tracing and computation questions give the starting state, the rule being applied and every step in time order.
- **Evidence rule:** Readers never need to invent an unstated arrival time, burst length, priority, quantum, tie-breaking convention or switch cost. Everything needed to answer is on the page.
- **Scope guard:** Unit 5 material only. Threads, inter-process communication, synchronisation primitives, deadlock and memory management are excluded; locks appear only inside the priority-inversion scenario; they belong to later units.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 9 Unit 5 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Two processes and a waiting disk

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** Burst-cycle utilisation

A video-upload service runs identical worker processes. Each worker computes for 4 ms and then waits 6 ms for the network, and repeats. The scheduler hands the CPU to another ready worker whenever one waits, and the workers' cycles are spread so they overlap as well as possible.

What is the CPU utilisation with two workers, and what is the smallest number of workers that keeps the CPU fully busy?

A. 80%, and two workers
B. 40%, and three workers
C. 80%, and three workers
D. 100%, and two workers

### 2. The queue after four events

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** Ready-queue tracing

A print-shop controller serves ready jobs in first-in first-out order. At the start D is running and the ready queue, front first, is A, B, C. Four events then occur in this order.

| # | Event |
|---:|---|
| 1 | D blocks to wait for the printer |
| 2 | The timer fires and the running job is moved to the back of the queue |
| 3 | D's printer wait ends, so D joins the back of the ready queue |
| 4 | The running job finishes |

Which job is running now, and what is the ready queue, front first?

A. C is running, and the queue is A, D
B. A is running, and the queue is B, C, D
C. B is running, and the queue is C, A, D
D. C is running, and the queue is D, A

### 3. Three preemptions in a row

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Preemption counting

A smart-factory alert system handles four jobs. A smaller priority number means higher priority, and a new arrival preempts only if its priority is strictly higher.

| Job | Arrives | Burst | Priority |
|---|---:|---:|---:|
| A | 0 ms | 12 ms | 5 |
| B | 2 ms | 6 ms | 4 |
| C | 4 ms | 4 ms | 3 |
| D | 6 ms | 2 ms | 2 |

How many times is a running job preempted by the preemptive scheduler, and how long does D wait before its first run under the preemptive and the non-preemptive schedulers?

A. Four preemptions; D waits 0 ms preemptively and 12 ms non-preemptively
B. Three preemptions; D waits 0 ms preemptively and 6 ms non-preemptively
C. Three preemptions; D waits 6 ms preemptively and 0 ms non-preemptively
D. Two preemptions; D waits 0 ms preemptively and 6 ms non-preemptively

### 4. What preemption changes and what it does not

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Metric comparison

A document-conversion queue has four jobs of 5 ms each, all arriving at time 0 and listed in order A, B, C, D. Compare first-come first-served, which runs each job to completion, with round robin using a 2 ms quantum.

What changes, and what stays the same, when round robin replaces first-come first-served for these four jobs?

A. The average response time is 7.5 ms in both, because the total work is the same
B. Round robin finishes everything sooner, because preemption removes idle time from the CPU
C. Both finish at 20 ms, while average response falls from 7.5 ms to 3.0 ms with round robin
D. Round robin finishes at 20 ms and first-come first-served at 15 ms, because it avoids switching

### 5. The chart says 12, and the answer says 5.67

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** waiting-time
**Is Curriculum Based:** Yes
**Assessment type:** Metric computation from a Gantt chart

A fraud-detection queue runs three transactions under round robin with a 2 ms quantum. The chart is below.

| Slice | Job | From | To |
|---:|---|---:|---:|
| 1 | P1 | 0 | 2 |
| 2 | P2 | 2 | 4 |
| 3 | P3 | 4 | 6 |
| 4 | P1 | 6 | 8 |
| 5 | P2 | 8 | 9 |
| 6 | P3 | 9 | 11 |
| 7 | P1 | 11 | 12 |

P1 arrives at 0 ms with a burst of 5 ms, P2 at 1 ms with 3 ms and P3 at 2 ms with 4 ms.

What are the average response time and the average waiting time?

A. Response 1.00 ms and waiting 9.67 ms
B. Response 5.67 ms and waiting 1.00 ms
C. Response 2.00 ms and waiting 5.67 ms
D. Response 1.00 ms and waiting 5.67 ms

### 6. Same average, different experience

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** waiting-time
**Is Curriculum Based:** Yes
**Assessment type:** Metric interpretation

A cloud task scheduler is tested with three tasks, and two schedules give these waiting times.

| Schedule | Task 1 | Task 2 | Task 3 | Average |
|---|---:|---:|---:|---:|
| X | 0 ms | 0 ms | 30 ms | 10 ms |
| Y | 10 ms | 10 ms | 10 ms | 10 ms |

What do these two schedules show about judging a scheduler by its average waiting time alone?

A. Y is better, because its average waiting time is lower than X's average
B. X is better, because two of its three tasks do not have to wait at all
C. Averages are equal, but X has a task waiting 30 ms against 10 ms, so the average hides it
D. The two schedules are identical, because identical averages mean identical service

### 7. A schedule with two empty stretches

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Idle-time computation

A parcel-tracking server runs four jobs first-come first-served. When nothing is ready the CPU idles.

| Job | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 5 ms |
| P2 | 7 ms | 3 ms |
| P3 | 8 ms | 4 ms |
| P4 | 20 ms | 2 ms |

What are the average waiting time and the CPU utilisation over the whole run?

A. 0.5 ms and 63.6%
B. 0.5 ms and 100%
C. 4.0 ms and 63.6%
D. 2.0 ms and 100%

### 8. Same three jobs, two arrival orders

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Arrival-order comparison

A bank's back-office runs three report jobs first-come first-served. Their lengths are 30, 4 and 2 ms. All arrive at time 0, and two arrival orders are compared.

| Order | Jobs in arrival order |
|---|---|
| X | 30 ms, 4 ms, 2 ms |
| Y | 2 ms, 4 ms, 30 ms |

Calculate the average waiting time, in milliseconds, of the three jobs in arrival order X and in arrival order Y.

A. 21.33 ms in order X and 21.33 ms in order Y
B. 12.00 ms in both orders, because the jobs are the same
C. 2.67 ms in order X and 21.33 ms in order Y
D. 21.33 ms in order X and 2.67 ms in order Y

### 9. Two jobs of the same length

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Tie-breaking analysis

A shipping-label printer uses non-preemptive shortest-job-first. Ties go to the job that arrived earlier.

| Job | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 6 ms |
| P2 | 1 ms | 3 ms |
| P3 | 2 ms | 3 ms |
| P4 | 3 ms | 1 ms |

In what order do the jobs run, and how long does P3 wait?

A. P1, P4, P2, P3, and P3 waits 8 ms
B. P1, P4, P2, P3, and P3 waits 5 ms
C. P1, P4, P3, P2, and P3 waits 5 ms
D. P1, P2, P3, P4, and P3 waits 7 ms

### 10. Three arrivals and one interruption

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Preemptive shortest-first analysis

A log-compaction service runs four jobs under shortest-remaining-time-first. A new arrival preempts only when its burst is strictly less than the remaining time of the running job.

| Job | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 9 ms |
| P2 | 1 ms | 3 ms |
| P3 | 2 ms | 5 ms |
| P4 | 3 ms | 2 ms |

How many times is a running job preempted, and what is the average turnaround time?

A. Once, and 3.75 ms
B. Twice, and 8.50 ms
C. Once, and 8.50 ms
D. Three times, and 8.50 ms

### 11. Predicting the fourth burst

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Burst-estimate computation

An interactive session on a cloud desktop is scheduled by predicted burst length. The prediction rule is:

```text
next prediction = a x (last actual burst) + (1 - a) x (previous prediction)
```

Here a = 0.5 and the first prediction is 8 ms. The first three actual bursts are 4, 12 and 6 ms.

What is the prediction for the fourth burst?

A. 9 ms
B. 7.33 ms
C. 6 ms
D. 7.5 ms

### 12. Where the heavy job lands among five

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Priority-order computation

A hospital's report generator runs five jobs that all arrive at time 0. The scheduler is non-preemptive priority with a smaller number meaning higher priority. If two jobs tie on priority, the one with the lower job number runs first.

| Job | Burst | Priority |
|---|---:|---:|
| P1 | 10 ms | 3 |
| P2 | 1 ms | 1 |
| P3 | 2 ms | 4 |
| P4 | 1 ms | 1 |
| P5 | 5 ms | 2 |

How long does P3 wait, and what is the average waiting time?

A. P3 waits 7 ms and the average is 5.40 ms
B. P3 waits 17 ms and the average is 5.40 ms
C. P3 waits 19 ms and the average is 9.20 ms
D. P3 waits 17 ms and the average is 9.20 ms

### 13. The lock that dragged the urgent job

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Priority-inversion timeline

An industrial-robot controller has three tasks. L has low priority and holds a lock. H has high priority and needs it. M has medium priority and does not use it. A smaller number means higher priority.

| Time | Event |
|---:|---|
| 0 ms | L starts and takes the lock; it needs 3 ms of work before it releases it |
| 1 ms | H becomes ready, preempts L, tries the lock and blocks |
| 2 ms | M becomes ready and needs 10 ms of CPU |

How long does H wait before it gets the lock without priority inheritance, and with it?

A. 12 ms without inheritance and 2 ms with it
B. 10 ms without inheritance and 0 ms with it
C. 2 ms without inheritance and 12 ms with it
D. 12 ms in both cases

### 14. A job that ages its way forward

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Aging computation

A payroll batch scheduler uses priority numbers where a smaller number means higher priority. A waiting job starts at priority 60. Every 20 ms in the ready queue lowers its number by 1. New jobs keep arriving at priority 25. When priorities are equal, the job that has waited longer runs first.

When does the waiting job first run?

A. At 500 ms
B. At 1,200 ms
C. At 720 ms
D. At 700 ms

### 15. Which job goes first, and who just arrived

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Convention-dependent tracing

A telemetry hub runs three jobs under round robin with a 2 ms quantum and no switch cost. P3 arrives at the exact instant P2's quantum expires. The convention in use is that the arriving process joins the queue before the preempted one.

| Job | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 5 ms |
| P2 | 1 ms | 3 ms |
| P3 | 4 ms | 2 ms |

What are the completion times of P1, P2 and P3?

A. P1 7 ms, P2 9 ms, P3 8 ms
B. P1 10 ms, P2 9 ms, P3 8 ms
C. P1 10 ms, P2 9 ms, P3 9 ms
D. P1 7 ms, P2 10 ms, P3 9 ms

### 16. When the quantum is longer than any job

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Quantum-effect analysis

A ticket-printing server has three jobs of 20, 30 and 10 ms, listed in order A, B, C, all arriving at time 0. Compare round robin with a 100 ms quantum and with a 10 ms quantum. There is no switch cost.

What is the average response time under each, and what is the average waiting time?

A. 100 ms quantum: 23.3 ms; 10 ms quantum: 10.0 ms; the average waiting time is lower with the 10 ms quantum
B. 100 ms quantum: 10.0 ms; 10 ms quantum: 23.3 ms; the average waiting time is 23.3 ms in both
C. Both quanta give 10.0 ms, because round robin always rotates
D. 100 ms quantum: 23.3 ms; 10 ms quantum: 10.0 ms; the average waiting time is 23.3 ms in both

### 17. A quantum that fits both limits

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Quantum selection

A round robin server has 8 processes. A context switch costs 0.5 ms. The administrator requires the switching share, s / (q + s), to be at most 5%, and the worst-case wait, (n − 1) × (q + s), to be at most 100 ms. The candidate quanta are 5, 10, 15 and 20 ms.

Which quantum meets both requirements?

A. 20 ms
B. 10 ms
C. 5 ms
D. 15 ms

### 18. Three queues, three arrivals

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel queue tracing

An industrial controller has three fixed queues. The system queue is served first, the interactive queue second and the batch queue last. A job in a higher queue preempts a running job from a lower queue at once.

| Job | Queue | Arrives | CPU needed |
|---|---|---:|---:|
| B1 | Batch | 0 ms | 10 ms |
| I1 | Interactive | 2 ms | 3 ms |
| S1 | System | 4 ms | 2 ms |

What are the completion times of S1, I1 and B1?

A. S1 at 12 ms, I1 at 15 ms, B1 at 10 ms
B. S1 at 6 ms, I1 at 5 ms, B1 at 15 ms
C. S1 at 6 ms, I1 at 7 ms, B1 at 15 ms
D. S1 at 7 ms, I1 at 5 ms, B1 at 15 ms

### 19. A recording job and a chat message in feedback queues

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Feedback-queue tracing

A telehealth platform uses three feedback queues. Q0 has a 2 ms quantum, Q1 a 4 ms quantum and Q2 is first-come first-served. A new process enters Q0, using a full quantum drops a process one queue, and a process arriving in a higher queue preempts a running lower-queue process. The preempted process stays in its queue and later gets a fresh quantum.

| Job | Arrives | CPU needed |
|---|---:|---:|
| X | 0 ms | 12 ms, never blocks |
| Y | 3 ms | 2 ms |

When does each job finish, and in which queue does X finish?

A. X finishes at 14 ms in Q1; Y finishes at 5 ms
B. X finishes at 14 ms in Q2; Y finishes at 5 ms
C. X finishes at 12 ms in Q0; Y finishes at 14 ms
D. X finishes at 14 ms in Q2; Y finishes at 14 ms

### 20. The periodic boost

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Starvation analysis

A feedback-queue scheduler on a call-recording server keeps new interactive work in the top queue. A CPU-bound recording job has sunk to the bottom queue, and new interactive work arrives continuously. The administrator adds a rule that every 2 seconds all processes are moved back to the top queue.

What does the 2-second boost rule do for the starving recording job?

A. Without the rule the job can wait indefinitely; with it, the wait is bounded by about 2 s plus its turn
B. The rule bounds the wait only if the boost interval is shorter than the quantum of the top queue
C. The scheduler could never starve the job anyway, because lower queues always have longer quanta
D. The rule makes every process stay in the top queue permanently, so the queues no longer separate anything

---

## Instructor Key

### 1. C

One worker is on the CPU for 4 ms of every 10 ms cycle, which is 40%. Two workers fill 8 ms of the 10, which is 80%. A third brings the demand to 12 ms per 10 ms, which is enough to keep the CPU busy all the time. Option D assumes two workers already saturate the CPU. Option B is the single-worker utilisation. Option A gets 80% right but then claims that two workers are enough for a fully busy CPU.

### 2. A

After event 1, A runs and the queue is B, C. After event 2, A goes to the back and B runs, leaving C, A. After event 3 the queue is C, A, D. After event 4, B has finished and C runs with A, D behind it. Option C stops after event 3's queue without removing the finished job. Option D puts D ahead of A, but D arrived after A. Option B ignores events 2 to 4.

### 3. B

Each arrival has a stronger priority than the job running: B displaces A at 2 ms, C displaces B at 4 ms and D displaces C at 6 ms, so there are three preemptions and D starts at once. Without preemption A runs to 12 ms and D, the strongest of those waiting, runs from 12 to 14 ms, so it waits 6 ms. Option D misses one of the three arrivals. Option C swaps the two schedulers. Option A counts A's final resumption as a preemption and adds 6 ms to D's wait.

### 4. C

With no arrival gaps the CPU is busy for the whole 20 ms either way, so the finishing time is the same. The responses under first-come first-served are 0, 5, 10 and 15 ms, which average 7.5. Under round robin the first runs start at 0, 2, 4 and 6 ms, which average 3.0. Preemption improves response and leaves the total work untouched. Option B credits preemption with removing idle time that was never there. Option A says response cannot change, and Option D invents a saving.

### 5. D

The first runs begin at 0, 2 and 4 ms, so the responses are 0, 1 and 2, which average 1.00 ms. The completions are 12, 9 and 11 ms, so the turnarounds are 12, 8 and 9, and subtracting the bursts gives waits of 7, 5 and 5, which average 5.67 ms. Option B swaps the two measures. Option A reports average turnaround as waiting. Option C forgets to subtract the arrival times from the first runs.

### 6. C

Both averages are 10 ms, so the average cannot separate them. The longest wait in X is 30 ms and in Y it is 10 ms, so a user of task 3 would experience X very differently. A number that summarises a schedule has to be read alongside the worst case. Option B ignores the task that waits 30 ms. Option A claims a lower average that does not exist. Option D treats an average as a complete description.

### 7. A

P1 runs 0 to 5, the CPU idles until 7, P2 runs 7 to 10 and P3 10 to 14, the CPU idles until 20, and P4 runs 20 to 22. Only P3 waits, for 2 ms, so the average is 0.5 ms. The CPU works for 14 ms out of 22, which is 63.6%. Option B ignores the idle blocks. Option C reports average turnaround. Option D gets neither measure.

### 8. D

In order X the waits are 0, 30 and 34 ms, a total of 64 and an average of 21.33. In order Y they are 0, 2 and 6 ms, a total of 8 and an average of 2.67. First-come first-served has no say in the order, so the same jobs can cost very different amounts. Option C swaps the orders. Option B assumes the average depends only on the set of jobs, and Option A repeats the long-first figure for both.

### 9. A

Only P1 has arrived at time 0, so it runs to 6 ms. By then P2, P3 and P4 are waiting. P4 is shortest and runs 6 to 7. P2 and P3 tie at 3 ms, and P2 arrived first, so P2 runs 7 to 10 and P3 runs 10 to 13, having waited 10 − 2 = 8 ms. Option C breaks the tie the other way. Option D is arrival order and ignores burst lengths. Option B gets the order right and miscounts the wait.

### 10. C

P2 arrives at 1 ms with 3 ms against P1's 8 remaining, so P1 is displaced. P3 and P4 do not preempt: at 2 ms P3 needs 5 against P2's 2 remaining, and at 3 ms P4 needs 2 against P2's 1 remaining. The schedule is P1, P2, P4, P3, P1 and the turnarounds are 19, 3, 9 and 3, which average 8.50. Option D counts every arrival as a preemption. Option A gives the average waiting time, which is 3.75. Option B overcounts by one.

### 11. D

After the first burst of 4 ms the prediction becomes 0.5 × 4 + 0.5 × 8 = 6. After 12 ms it is 0.5 × 12 + 0.5 × 6 = 9. After 6 ms it is 0.5 × 6 + 0.5 × 9 = 7.5. Option B is the plain average of the three bursts, which gives every burst equal weight. Option C is the last burst alone, which corresponds to a = 1. Option A stops one burst early.

### 12. B

The order is P2, P4, P5, P1, P3, since P2 and P4 tie and P2 has the lower number. The waits are 0, 1, 2, 7 and 17 ms, so P3 waits 17 and the average is 27 / 5 = 5.40 ms. Option C gives P3's turnaround and the average turnaround. Option D pairs the right wait with the average turnaround. Option A gives P1's wait for P3.

### 13. A

L has run 1 ms before H arrives and 1 ms more before M arrives, so it needs 1 more ms. Without inheritance M outranks L and runs from 2 to 12 ms, after which L finishes at 13 and H has waited from 1 to 13, which is 12 ms. With inheritance L takes H's priority, so M cannot interrupt it, and L finishes at 3 ms, so H waits 2 ms. Option C swaps the two cases. Option D treats inheritance as making no difference. Option B forgets H's waiting before L finished.

### 14. D

The number has to fall from 60 to 25, which is 35 steps of 20 ms, so it reaches 25 at 700 ms. It then ties with the arrivals and, having waited longer, runs. Option C insists on being strictly better than the tie. Option B waits until the number reaches 0. Option A stops at 500 ms, which is 25 steps and leaves the number at 35, far above 25.

### 15. B

P1 runs 0 to 2 and P2 2 to 4. At 4 ms the queue holds P1, then the arriving P3, then the preempted P2. P1 runs 4 to 6, P3 6 to 8, P2 8 to 9 and P1 9 to 10. Option D is the result when the preempted job is queued first. Options C and A each combine one value from each convention. A chart built on the other convention is not wrong, only different, so the convention must be stated.

### 16. D

A quantum longer than every job makes round robin behave like first-come first-served: A, B and C start at 0, 20 and 50, an average response of 23.3 ms. With a 10 ms quantum they start at 0, 10 and 20, an average of 10.0 ms. The average waiting time is 23.3 ms either way here, which shows that response improves without the total waiting changing. Option B swaps the quanta. Option A claims a waiting improvement that this workload does not show. Option C assumes a long quantum still rotates.

### 17. B

For 5% overhead, q must satisfy 0.5 / (q + 0.5) ≤ 0.05, which means q ≥ 9.5 ms. For the wait, 7 × (q + 0.5) ≤ 100 gives q ≤ 13.8 ms. Only 10 ms lies in between. Option C fails the overhead limit at 9.1%. Option D and Option A satisfy the overhead limit and break the wait limit at 108.5 ms and 143.5 ms.

### 18. C

B1 runs 0 to 2 ms until I1 takes over. I1 runs 2 to 4, and then S1 outranks it and runs 4 to 6. I1 resumes for its last millisecond until 7, and B1 finishes its remaining 8 ms from 7 to 15. Option A lets B1 run to completion first, ignoring preemption. Option D lets I1 finish before S1 runs, which would need the interactive queue to be immune from preemption. Option B mixes an I1 time from that case with S1's time from the correct one.

### 19. B

X runs 0 to 2 in Q0 and drops to Q1. It runs from 2 to 3 ms before Y arrives in Q0 and preempts it. Y runs 3 to 5 and finishes. X resumes in Q1 with a fresh 4 ms quantum, runs 5 to 9 and drops to Q2 with 5 ms left, which it finishes from 9 to 14. Option A leaves X in Q1 and ignores the second demotion. Option C assumes no demotion and a lower queue that goes first. Option D makes Y wait for X, ignoring that a higher queue preempts a lower one.

### 20. A

With strict priority between queues, steady new work at the top can keep the bottom queue from ever running, so the job's wait has no limit. The periodic boost returns it to the top at least every 2 seconds, which bounds the wait, though it still has to take its turn behind what is there. The boost also lets a process that has changed character prove itself again. Option C confuses long quanta with a share of the CPU. Option B sets an unnecessary condition, and Option D describes a boost interval so short that everything stays at the top, which is a tuning risk and not the effect of this one.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Burst-cycle utilisation | 1 |
| Ready-queue tracing | 2 |
| Preemption counting | 3 |
| Metric comparison | 4 |
| Metric computation from a Gantt chart | 5 |
| Metric interpretation | 6 |
| Idle-time computation | 7 |
| Arrival-order comparison | 8 |
| Tie-breaking analysis | 9 |
| Preemptive shortest-first analysis | 10 |
| Burst-estimate computation | 11 |
| Priority-order computation | 12 |
| Priority-inversion timeline | 13 |
| Aging computation | 14 |
| Convention-dependent tracing | 15 |
| Quantum-effect analysis | 16 |
| Quantum selection | 17 |
| Multilevel queue tracing | 18 |
| Feedback-queue tracing | 19 |
| Starvation analysis | 20 |

## Unit 5 Topic Coverage

| Unit 5 topic | Questions |
|---|---|
| 1 The CPU Scheduling Problem | 1, 2 |
| 2 Preemptive and Non-Preemptive Scheduling | 3, 4 |
| 3 Scheduling Criteria and Performance Metrics | 4, 5, 6 |
| 4 First-Come, First-Served Scheduling | 7, 8 |
| 5 Shortest Job First and Shortest Remaining Time First | 9, 10, 11 |
| 6 Priority Scheduling and Aging | 12, 13, 14 |
| 7 Round Robin Scheduling | 15, 16, 17 |
| 8 Multilevel Queue and Multilevel Feedback Queue Scheduling | 18, 19, 20 |
| 9 CPU Scheduling Numericals | 7, 9, 15 |

## Difficulty and Answer-Key Balance

- Foundational: 0 questions
- Intermediate: 11 questions
- Advanced: 9 questions
- Correct option A: 5 questions (2, 7, 9, 13, 20)
- Correct option B: 5 questions (3, 12, 15, 17, 19)
- Correct option C: 5 questions (1, 4, 6, 10, 18)
- Correct option D: 5 questions (5, 8, 11, 14, 16)
- Longest consecutive run of one correct letter: 1
