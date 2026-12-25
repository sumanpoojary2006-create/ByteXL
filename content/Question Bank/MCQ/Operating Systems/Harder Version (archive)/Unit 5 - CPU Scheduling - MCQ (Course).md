# Operating Systems 5: CPU Scheduling — 10 Higher-Order MCQs (Course)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 9 Unit 5 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Five events, how many decisions

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** Decision-point classification

An emergency-dispatch console runs on a single CPU. The kernel's trace shows five events, and the scheduler may pick a new process only at certain moments.

| # | Event |
|---:|---|
| E1 | The running process asks for a disk read and must wait |
| E2 | The timer interrupt fires and the running process is still runnable |
| E3 | A waiting process's disk read finishes, so it becomes ready |
| E4 | The running process exits |
| E5 | The running process makes a system call that returns at once |

A non-preemptive scheduler decides only when the running process gives up the CPU itself. A preemptive scheduler also decides whenever a process changes between running and ready, or between waiting and ready.

How many of the five events are decision points under each kind of scheduler?

A. Non-preemptive: 2 (E1 and E4); preemptive: 4 (E1 to E4)
B. Non-preemptive: 2 (E1 and E4); preemptive: 5 (all of them)
C. Non-preemptive: 3 (E1, E3 and E4); preemptive: 4 (E1 to E4)
D. Non-preemptive: 4 (E1 to E4); preemptive: 4 (E1 to E4)

### 2. The urgent job that had to wait

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Preemption trade-off tracing

An ambulance-routing server handles three jobs. A smaller priority number means higher priority, and a job preempts only if its priority is strictly higher than the running job's.

| Job | Arrives | Burst | Priority |
|---|---:|---:|---:|
| A | 0 ms | 8 ms | 3 |
| B | 2 ms | 2 ms | 1 |
| C | 3 ms | 1 ms | 2 |

Compare a non-preemptive priority scheduler with a preemptive one. How long does the urgent job B wait before its first run under each, and how many times is A dispatched?

A. Non-preemptive: B waits 2 ms and A is dispatched twice; preemptive: B waits 0 ms and A is dispatched twice
B. Non-preemptive: B waits 6 ms and A is dispatched once; preemptive: B waits 0 ms and A is dispatched twice
C. Non-preemptive: B waits 0 ms and A is dispatched once; preemptive: B waits 6 ms and A is dispatched twice
D. Non-preemptive: B waits 6 ms and A is dispatched once; preemptive: B waits 0 ms and A is dispatched once

### 3. Reading the three clocks off a chart

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Metric computation from a Gantt chart

A print server runs three jobs that all arrive at time 0 with bursts of 7, 4 and 5 ms. A round robin scheduler with a 3 ms quantum produces this chart.

| Slice | Job | From | To |
|---:|---|---:|---:|
| 1 | P1 | 0 | 3 |
| 2 | P2 | 3 | 6 |
| 3 | P3 | 6 | 9 |
| 4 | P1 | 9 | 12 |
| 5 | P2 | 12 | 13 |
| 6 | P3 | 13 | 15 |
| 7 | P1 | 15 | 16 |

Waiting time is turnaround minus burst. Response time is the first time on the CPU minus arrival.

What are the average waiting time and the average response time?

A. Waiting 9.33 ms and response 9.33 ms
B. Waiting 14.67 ms and response 3.00 ms
C. Waiting 9.33 ms and response 3.00 ms
D. Waiting 3.00 ms and response 9.33 ms

### 4. Four short jobs behind one long one

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Convoy computation

A payroll run submits five jobs together at time 0, in the order L, S1, S2, S3, S4. L needs 60 ms and each short job needs 2 ms.

| Job | Burst |
|---|---:|
| L | 60 ms |
| S1, S2, S3, S4 | 2 ms each |

Compute the average waiting time, in milliseconds, of the five jobs under first-come first-served and under shortest-job-first.

A. 50.4 ms under first-come first-served and 4.0 ms under shortest-job-first
B. 50.4 ms under first-come first-served and 20.0 ms under shortest-job-first
C. 64.0 ms under first-come first-served and 17.6 ms under shortest-job-first
D. 4.0 ms under first-come first-served and 50.4 ms under shortest-job-first

### 5. Cutting in line, or waiting your turn

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Preemptive versus non-preemptive shortest-first

A serverless platform receives four invocations. Ties on remaining time go to the invocation that arrived first, and a new arrival never preempts on a tie.

| Invocation | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 8 ms |
| P2 | 1 ms | 4 ms |
| P3 | 2 ms | 2 ms |
| P4 | 3 ms | 1 ms |

Calculate the average waiting time, in milliseconds, under non-preemptive shortest-job-first and under shortest-remaining-time-first.

A. 2.75 ms and 5.50 ms
B. 5.50 ms and 5.50 ms, because preemption only moves the waiting around
C. 9.25 ms and 6.50 ms
D. 5.50 ms and 2.75 ms

### 6. When the waiting job finally runs

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Aging computation

A telecom billing scheduler uses priority numbers where a smaller number means higher priority. A waiting batch job starts at priority 40. Every 25 ms it spends in the ready queue its number drops by 1. New jobs keep arriving at priority 10. When two jobs have equal priority, the one that has waited longer runs first.

When does the waiting job first get to run?

A. At 750 ms
B. At 1,000 ms
C. At 1,200 ms
D. At 775 ms

### 7. How long the last in line waits

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Quantum trade-off computation

A call-centre routing server has 6 processes in a round robin queue. A context switch costs 2 ms. The worst-case wait for the next turn is (n − 1) × (q + s), where n is the number of processes, q the quantum and s the switch cost, and the share of time lost to switching is s / (q + s).

Compare a quantum of 20 ms with a quantum of 5 ms.

What are the worst-case wait and the switching share for each?

A. q = 20 ms: 110 ms and 28.6%; q = 5 ms: 35 ms and 9.1%
B. q = 20 ms: 100 ms and 9.1%; q = 5 ms: 25 ms and 28.6%
C. q = 20 ms: 110 ms and 9.1%; q = 5 ms: 35 ms and 28.6%
D. q = 20 ms: 132 ms and 9.1%; q = 5 ms: 42 ms and 28.6%

### 8. Where the long job sinks to

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Feedback-queue tracing

A video-conferencing server uses three queues. Q0 has a 4 ms quantum, Q1 has an 8 ms quantum and Q2 is first-come first-served. A new process enters Q0, a process that uses its whole quantum drops one queue, and the scheduler always serves the highest non-empty queue.

| Process | Arrives | CPU needed | Behaviour |
|---|---:|---:|---|
| A | 0 ms | 20 ms | A recording job that never blocks |
| B | 4 ms | 3 ms | A chat message |

B arrives at the very instant A's first quantum ends. When does each finish, and what is B's response time?

A. A finishes at 23 ms in Q1; B finishes at 7 ms with a response time of 0
B. A finishes at 23 ms in Q2; B finishes at 15 ms, because A's turn in Q1 goes first
C. A finishes at 20 ms in Q0; B finishes at 24 ms
D. A finishes at 23 ms in Q2; B finishes at 7 ms with a response time of 0

### 9. An arrival at the instant of a switch

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Convention-dependent tracing

A parcel-sorting controller runs three jobs under round robin with a 3 ms quantum and no switch cost.

| Job | Arrives | Burst |
|---|---:|---:|
| P1 | 0 ms | 7 ms |
| P2 | 2 ms | 4 ms |
| P3 | 3 ms | 2 ms |

P3 arrives at the exact instant P1's first quantum expires. The convention in use is that the arriving process joins the ready queue before the preempted process.

What are the completion times of P1, P2 and P3?

A. P1 12 ms, P2 13 ms, P3 11 ms
B. P1 13 ms, P2 12 ms, P3 8 ms
C. P1 11 ms, P2 12 ms, P3 8 ms
D. P1 13 ms, P2 12 ms, P3 11 ms

### 10. The gap that does not disappear

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Idle-time computation

A weather-radar queue serves three scans first-come first-served. The CPU is idle whenever nothing is ready, and the idle time counts toward the total elapsed time.

| Scan | Arrives | Burst |
|---|---:|---:|
| A | 0 ms | 4 ms |
| B | 10 ms | 3 ms |
| C | 11 ms | 2 ms |

What are the CPU utilisation over the whole run and the average turnaround time?

A. 60% and 10.67 ms
B. 75% and 3.67 ms
C. 60% and 3.67 ms
D. 100% and 3.67 ms

---

## Instructor Key

### 1. A

A non-preemptive scheduler acts only when the running process blocks (E1) or ends (E4). A preemptive one also acts when the timer returns a running process to ready (E2) and when a waiting process becomes ready (E3). E5 changes nothing about who is running, so it is never a decision point. Option B counts the quick system call. Option D gives the non-preemptive scheduler decisions it cannot make, since E2 and E3 are decided by the timer and the device and not by the process. Option C adds E3, which only a preemptive scheduler reconsiders.

### 2. B

Without preemption A runs 0 to 8 ms, then B from 8 to 10 and C from 10 to 11, so B waits 6 ms. With preemption B arrives at 2 ms with a stronger priority and takes the CPU at once, so its wait is 0. A runs 0 to 2, is displaced, and resumes at 5 ms after B and C, which makes two dispatches. Option C swaps the schedulers. Option D forgets that the displaced job must be dispatched again, and Option A gives the non-preemptive scheduler a preemption it cannot perform.

### 3. C

The completion times are 16, 13 and 15 ms, so the turnarounds are 16, 13 and 15 and the waits are 9, 9 and 10, which average 9.33 ms. The first runs begin at 0, 3 and 6 ms, so the responses are 0, 3 and 6, which average 3.00 ms. Option A treats response as equal to waiting, which holds only for a job that is never interrupted. Option B reports turnaround as waiting. Option D swaps the two measures.

### 4. A

Under first-come first-served the shorts wait 60, 62, 64 and 66 ms behind L, and L waits 0, so the total is 252 and the average is 50.4 ms. Shortest-job-first runs the shorts first, who wait 0, 2, 4 and 6 ms, and L then waits 8 ms, for a total of 20 and an average of 4.0 ms. This is the convoy effect. Option C gives the turnaround averages and not the waiting times. Option D swaps the policies, and Option B reports the total waiting time for the second policy instead of its average.

### 5. D

Non-preemptive shortest-job-first runs P1 to 8 ms, then P4, P3 and P2, so the waits are 0, 10, 7 and 5 ms, an average of 5.50. Shortest-remaining-time-first lets each shorter arrival take over: P1 waits 7, P2 3, P3 0 and P4 1, an average of 2.75. Option A swaps the two. Option B assumes preemption cannot change the total waiting, but it does, because it finishes short work sooner. Option C gives average turnaround and not waiting.

### 6. A

The job needs its number to fall from 40 to 10, which is 30 steps of 25 ms, so it reaches 10 at 750 ms. At that point it ties with the new arrivals, and because it has waited longer it runs first. Option D wrongly insists on being strictly better than the tie. Option B waits until the number reaches 0, which is the top of the scale and is not needed. Option C has no basis in the figures. Aging makes the wait bounded, and the bound depends on how fast urgent work arrives.

### 7. C

With q = 20 the wait is 5 × 22 = 110 ms and the switching share is 2 / 22 = 9.1%. With q = 5 it is 5 × 7 = 35 ms and 2 / 7 = 28.6%. A shorter quantum improves responsiveness and costs throughput. Option B leaves out the switch cost from the wait. Option A swaps the two switching shares. Option D uses n in place of n − 1, which counts the waiting process itself as one of those ahead of it.

### 8. D

A uses its first 4 ms and drops to Q1. B is now in Q0, the highest queue, so it runs from 4 to 7 ms, finishing within its quantum with a response time of 0. A then takes its 8 ms turn in Q1, from 7 to 15, drops to Q2 with 8 ms left, and finishes from 15 to 23. Option B lets a lower queue go ahead of a higher one. Option C assumes A is never demoted. Option A gets the times right but leaves A in Q1, when its second full quantum has sent it down.

### 9. B

At 3 ms the queue holds P2, then P3 joins, then the preempted P1. The order of service is P2 (3 to 6), P3 (6 to 8), P1 (8 to 11), P2 (11 to 12) and P1 (12 to 13), so P1 finishes at 13, P2 at 12 and P3 at 8. Option A is what the other convention gives, with P1 re-queued first. Options D and C mix completion times from the two conventions. Neither convention is wrong, but an answer must say which one it uses.

### 10. C

A runs from 0 to 4, the CPU is idle from 4 to 10, B runs from 10 to 13 and C from 13 to 15. The CPU works for 9 ms out of 15, which is 60%. The turnarounds are 4, 3 and 4 ms, so the average is 3.67 ms. Option D ignores the idle block. Option A averages the completion times, which are 4, 13 and 15, and not the turnarounds. Option B stops the clock at the last arrival at 12 ms and not at the last completion.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Decision-point classification | 1 |
| Preemption trade-off tracing | 2 |
| Metric computation from a Gantt chart | 3 |
| Convoy computation | 4 |
| Preemptive versus non-preemptive shortest-first | 5 |
| Aging computation | 6 |
| Quantum trade-off computation | 7 |
| Feedback-queue tracing | 8 |
| Convention-dependent tracing | 9 |
| Idle-time computation | 10 |

## Unit 5 Topic Coverage

| Unit 5 topic | Questions |
|---|---|
| 1 The CPU Scheduling Problem | 1 |
| 2 Preemptive and Non-Preemptive Scheduling | 1, 2 |
| 3 Scheduling Criteria and Performance Metrics | 3, 10 |
| 4 First-Come, First-Served Scheduling | 4 |
| 5 Shortest Job First and Shortest Remaining Time First | 5 |
| 6 Priority Scheduling and Aging | 6 |
| 7 Round Robin Scheduling | 7, 9 |
| 8 Multilevel Queue and Multilevel Feedback Queue Scheduling | 8 |
| 9 CPU Scheduling Numericals | 9, 10 |

## Difficulty and Answer-Key Balance

- Foundational: 1 questions
- Intermediate: 5 questions
- Advanced: 4 questions
- Correct option A: 3 questions (1, 4, 6)
- Correct option B: 2 questions (2, 9)
- Correct option C: 3 questions (3, 7, 10)
- Correct option D: 2 questions (5, 8)
- Longest consecutive run of one correct letter: 1
