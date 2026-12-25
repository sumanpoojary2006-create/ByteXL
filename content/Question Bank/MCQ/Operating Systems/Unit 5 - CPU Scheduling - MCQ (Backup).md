# Operating Systems 5: CPU Scheduling — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** CPU Scheduling
- **Chapter:** Unit 5
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 9 Unit 5 topics (The CPU Scheduling Problem; Preemptive and Non-Preemptive Scheduling; Scheduling Criteria and Performance Metrics; First-Come, First-Served; SJF and SRTF; Priority Scheduling and Aging; Round Robin; Multilevel Queue and Multilevel Feedback Queue; CPU Scheduling Numericals)
- **Taxonomy:** Subject `tactical`, topics `processes-thread-and-process-scheduling` (subtopics `preemptive-and-non-preemptive`, `waiting-time`, `turnaround-time`, `fcfs-sjf-rr`) and `processes-and-scheduling` (subtopics `cpu-scheduling-basic-concepts`, `scheduling-algorithms`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 5 material only. Threads, inter-process communication, synchronisation primitives, deadlock and memory management are excluded. Calculations use at most three jobs and small whole numbers.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 9 Unit 5 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The line of waiting programs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

In an operating system, programs that are able to run but do not yet have a CPU wait together in a list.

What is the name of the list in which processes that are ready to run wait for a CPU?

A. The disk queue
B. The print queue
C. The ready queue
D. The password list

### 2. Short bursts or long bursts?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** CPU and I/O bursts

A chat server's helper process spends most of its time waiting for the network and uses the CPU only for a moment between waits. A video-rendering process uses the CPU for long stretches.

How do the CPU bursts of the chat helper and the rendering process compare?

A. The chat helper has short CPU bursts, and the rendering process has long CPU bursts
B. Neither uses the CPU
C. Both have long CPU bursts
D. The chat helper has long CPU bursts, and the rendering process has short CPU bursts

### 3. Running until it is done

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A non-preemptive scheduler gives the CPU to a process. The process is running a long calculation, and a more urgent process arrives.

What happens to the long calculation?

A. It is deleted
B. It keeps the CPU until it finishes or blocks
C. It is stopped at once so the urgent process can run
D. It is moved to the disk

### 4. The new, more urgent job

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Preemption reasoning

A preemptive priority scheduler is running job X with priority 4. A new job Y with priority 1 arrives. A smaller number means a higher priority.

How does the scheduler treat job X when the higher-priority job Y arrives?

A. It stops X, runs Y, and returns to X later
B. It lets X finish, and then runs Y
C. It runs both on the same core at the same time
D. It ends X permanently

### 5. Waiting time from a finish time

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** waiting-time
**Is Curriculum Based:** Yes
**Assessment type:** Metric computation

A job arrives at time 0, needs 4 ms of CPU and finishes at time 10 ms. Waiting time is the time spent in the ready queue.

What is its waiting time?

A. 4 ms
B. 10 ms
C. 14 ms
D. 6 ms

### 6. How long until the first reply

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Response time

A user's request arrives at time 2 ms. The process handling it first gets the CPU at time 7 ms. Response time is the time from arrival to the first time on the CPU.

What is the response time?

A. 5 ms
B. 7 ms
C. 2 ms
D. 9 ms

### 7. Jobs finished per second

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Throughput

A batch server completes 6 jobs in 3 seconds. Throughput is the number of jobs completed per unit of time.

What is the server's throughput, in jobs per second?

A. 3 jobs per second
B. 18 jobs per second
C. 0.5 jobs per second
D. 2 jobs per second

### 8. The convoy

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

In a first-come first-served system, one very long job arrives first, followed by several short jobs. The short jobs have to wait behind the long one.

What is the name of the problem in which short jobs wait behind one very long job?

A. Priority inversion
B. Starvation by aging
C. The convoy effect
D. The thundering herd

### 9. Does the order of arrival matter?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Arrival-order comparison

Two jobs arrive at time 0 and are served first-come first-served. In order X the jobs are 8 ms then 2 ms. In order Y they are 2 ms then 8 ms.

What are the average waiting times for X and Y?

A. Both are 5 ms
B. X is 1 ms and Y is 4 ms
C. Both are 4 ms
D. X is 4 ms and Y is 1 ms

### 10. Which job runs first?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Shortest-job-first

A shortest-job-first scheduler has four jobs ready at the same time, with burst times 7, 2, 4 and 3 ms.

In what order does shortest-job-first run the four jobs with bursts 7, 2, 4 and 3 ms?

A. 7, 4, 3, 2
B. 2, 3, 4, 7
C. 4, 2, 3, 7
D. 7, 2, 4, 3

### 11. Why SJF is hard to use

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

Shortest-job-first gives the lowest average waiting time, but real operating systems cannot use it exactly.

What is the main reason real operating systems cannot use shortest-job-first exactly?

A. The scheduler cannot know burst lengths ahead
B. It needs a separate computer to run on
C. The CPU cannot compare numbers quickly enough
D. It makes the CPU run much more slowly

### 12. Three jobs, shortest first

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Waiting-time computation

A render server has three jobs that arrive together with burst times 4, 1 and 3 ms. It uses non-preemptive shortest-job-first.

What is the average waiting time? (Give it to two decimal places.)

A. 2.67 ms
B. 1.67 ms
C. 4.00 ms
D. 5.00 ms

### 13. The low-priority job is stuck

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Starvation

A priority scheduler always runs the highest-priority job. High-priority jobs keep arriving, and a low-priority job waits for hours.

What is the name of the problem in which a low-priority job never gets the CPU?

A. Aging
B. A convoy
C. Starvation
D. A time slice

### 14. Climbing the ladder

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Aging computation

A job starts with priority number 20, and a smaller number means a higher priority. With aging, the number drops by 1 for every 10 ms the job waits.

What is its priority number after waiting 100 ms?

A. 20
B. 10
C. 19
D. 0

### 15. What happens when the slice ends?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Round robin

A round robin scheduler gives each process a time slice of 4 ms. Process A uses its whole slice and still needs more time.

Where does process A go when its slice ends before it has finished?

A. It goes to the front of the ready queue
B. It stays on the CPU until it finishes
C. It is ended
D. It goes to the back of the ready queue

### 16. How many turns does a job need?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Round robin counting

A job needs 7 ms of CPU, and the round robin time slice is 3 ms.

How many separate turns on the CPU does the job need?

A. 3
B. 4
C. 2
D. 7

### 17. A slice so long that nothing rotates

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Quantum effect

A round robin scheduler uses a time slice of 10 seconds. Every job in the system needs less than 1 second of CPU time.

How does the scheduler behave?

A. It stops working
B. Like shortest-job-first, because the jobs are short
C. Like first-come first-served, since jobs end in one turn
D. Like priority scheduling, because the slice is long

### 18. Fixed queues

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Multilevel queues

A multilevel queue scheduler has three fixed queues: system tasks, interactive tasks and batch jobs. The system queue is served first, then the interactive queue, then the batch queue.

A batch job is running and a system task arrives. Which task is served first?

A. The batch job is moved up into the system queue
B. The system task goes first, since its queue ranks higher
C. The batch job continues because it started first
D. The two run together at the same time on one core

### 19. Two slices, then down

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Feedback queues

A feedback queue system has queue Q0 with a time slice of 2 ms and queue Q1 with a time slice of 4 ms. A new job needing 5 ms of CPU starts in Q0 and never blocks. A job that uses its whole slice moves down one queue.

In which queue is the job when it finishes, and how much CPU time did it get in Q0?

A. It finishes in Q1, after 4 ms in Q0
B. It finishes in Q0, after 2 ms in Q0
C. It finishes in Q1, after 2 ms in Q0
D. It finishes in Q0, after 5 ms in Q0

### 20. Why the chart shows an empty block

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Idle time

A scheduling chart for a server shows a gap between two jobs where no job is ready. The gap is marked 'idle'.

Why should the idle block be drawn in the chart?

A. Because the idle block is treated as a real job by the OS
B. Because every chart must always have a gap in it
C. Because the CPU is broken for the duration of that time
D. Because time still passes, so it delays every later finish time

---

## Instructor Key

### 1. C

The ready queue holds processes that need only a turn on the CPU. The scheduler picks the next one from it. The other options are lists for different resources or unrelated things.

### 2. A

A process that mostly waits for I/O uses the CPU in short bursts, and a compute-heavy process uses it in long ones. A scheduler that knows this can serve short bursts quickly. The other options reverse or ignore the pattern.

### 3. B

A non-preemptive scheduler cannot take the CPU back from a running process. The urgent process must wait. A preemptive scheduler would stop the calculation. Option C describes preemption. Option D and Option A describe things a scheduler does not do.

### 4. A

Under preemptive priority scheduling, a newly arrived job with a strictly higher priority takes the CPU at once. Option B describes the non-preemptive version. Option D would lose X's work, and Option C is impossible on one core.

### 5. D

Turnaround is 10 − 0 = 10 ms. The job ran for 4 ms, so it waited 10 − 4 = 6 ms. Option B is the turnaround. Option A is the burst, and Option C adds the two.

### 6. A

Response time is 7 − 2 = 5 ms. Option B ignores the arrival time. Option C is the arrival time, and Option D adds the two.

### 7. D

Throughput is 6 jobs / 3 s = 2 jobs per second. Option B multiplies instead of dividing. Option C divides the other way round, and Option A is the number of seconds.

### 8. C

The convoy effect is when many short jobs queue up behind one long job, so the average waiting time becomes high. The other names describe different problems. Aging is a cure for starvation and not a cause.

### 9. D

In X the waits are 0 and 8 ms, which average 4 ms. In Y they are 0 and 2 ms, which average 1 ms. The same jobs give very different results. Option B swaps the orders. Option A uses the average of the bursts, and Option C gives X's value to both.

### 10. B

Shortest-job-first always picks the job with the smallest burst, so the order is 2, 3, 4, 7. Option A is longest first. Option D is the arrival order, and Option C has no order.

### 11. A

The algorithm needs each process's next CPU burst, and the system can only estimate it from the past. Option C is untrue. Option D and Option B have no basis.

### 12. B

The order is 1, 3, 4. The waits are 0, 1 and 4 ms, a total of 5 and an average of 5 / 3 = 1.67 ms. Option A is the average burst time. Option C is the burst of the first job, and Option D is the total waiting time.

### 13. C

A job that never gets the CPU because others always outrank it is starved. Aging is the cure, since it raises the priority of waiting jobs. Option B is a different problem. Option A and Option D are not problems.

### 14. B

In 100 ms there are ten steps of 10 ms, so the number falls by 10, from 20 to 10. Option A means no aging. Option D is the number after 200 ms, and Option C drops it by one step only.

### 15. D

When the slice expires, a process that is not finished goes to the back of the queue, so everyone gets a turn. Option C would lose its work. Option B would make the algorithm non-preemptive, and Option A would let it take another turn at once.

### 16. A

The job uses 3 ms, then 3 ms, then 1 ms, which is three turns. Option C forgets the last 1 ms. Option B counts the extra turn that the final millisecond needs, and Option D is the number of milliseconds.

### 17. C

If every job finishes inside one slice, nobody is preempted, and the jobs simply run one after another in arrival order. Option B would need burst knowledge. Option D would need priorities, and Option A is untrue.

### 18. B

Between queues the scheduler serves the highest-priority queue first, and in a multilevel queue a process stays in its queue. Option C gives start order priority over queue order. Option D is impossible on one core, and Option A breaks the rule that processes do not move.

### 19. C

The job uses its full 2 ms slice in Q0 and moves down. In Q1 it needs the remaining 3 ms, which fits in the 4 ms slice, so it finishes there. Option D ignores the demotion. Option A gives it the wrong slice length, and Option B keeps it in Q0.

### 20. D

When no job is ready, the clock keeps running, so the jobs after the gap start later and finish later. Leaving it out would give wrong completion times. Option C is untrue. Option A treats a gap as work, and Option B invents a rule.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 3, 8, 11 |
| CPU and I/O bursts | 2 |
| Preemption reasoning | 4 |
| Metric computation | 5 |
| Response time | 6 |
| Throughput | 7 |
| Arrival-order comparison | 9 |
| Shortest-job-first | 10 |
| Waiting-time computation | 12 |
| Starvation | 13 |
| Aging computation | 14 |
| Round robin | 15 |
| Round robin counting | 16 |
| Quantum effect | 17 |
| Multilevel queues | 18 |
| Feedback queues | 19 |
| Idle time | 20 |

## Unit 5 Topic Coverage

| Unit 5 topic | Questions |
|---|---|
| 1 The CPU Scheduling Problem | 1, 2 |
| 2 Preemptive and Non-Preemptive Scheduling | 3, 4 |
| 3 Scheduling Criteria and Performance Metrics | 5, 6, 7 |
| 4 First-Come, First-Served Scheduling | 8, 9 |
| 5 Shortest Job First and Shortest Remaining Time First | 10, 11, 12 |
| 6 Priority Scheduling and Aging | 13, 14 |
| 7 Round Robin Scheduling | 15, 16, 17 |
| 8 Multilevel Queue and Multilevel Feedback Queue Scheduling | 18, 19 |
| 9 CPU Scheduling Numericals | 20 |

## Difficulty and Answer-Key Balance

- Foundational: 13 questions
- Intermediate: 7 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
