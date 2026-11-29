# Operating Systems 5: CPU Scheduling — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 9 Unit 5 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Many programs, one CPU core

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** cpu-scheduling-basic-concepts
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A small server has one CPU core, and ten programs are ready to run at the same moment. A systems engineer explains that the operating system needs a scheduler.

What does the scheduler decide when ten programs are ready and there is only one core?

A. It copies the programs to the disk
B. It makes the CPU faster so all ten run together
C. It decides which ready program gets the CPU next
D. It deletes the programs that are not needed

### 2. Can the CPU be taken back?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** preemptive-and-non-preemptive
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A scheduler can be preemptive or non-preemptive. A call centre's phone system is being designed, and an urgent call must be able to take the CPU from a less urgent task.

Which kind of scheduler allows an urgent call to take the CPU from a less urgent task?

A. A preemptive scheduler, which can take the CPU from a running process
B. Both kinds, in the same way
C. Neither kind, because the CPU can never be taken back
D. A non-preemptive scheduler, which can take the CPU from a running process

### 3. Turnaround and waiting

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Metric computation

A print job arrives at time 2 ms and needs 4 ms of CPU. It finishes at time 12 ms. Turnaround time is completion time minus arrival time, and waiting time is turnaround time minus burst time.

What are its turnaround time and waiting time?

A. Turnaround 12 ms and waiting 8 ms
B. Turnaround 10 ms and waiting 6 ms
C. Turnaround 6 ms and waiting 10 ms
D. Turnaround 10 ms and waiting 10 ms

### 4. First in, first served

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Waiting-time computation

A bank's back-office server has three jobs that all arrive at time 0, in the order A, B, C. A needs 6 ms, B needs 3 ms and C needs 3 ms. The server uses first-come first-served.

What is the average waiting time, in milliseconds, of A, B and C under first-come first-served?

A. 5 ms
B. 4 ms
C. 6 ms
D. 3 ms

### 5. Shortest first

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Waiting-time computation

The same three jobs arrive at time 0: A needs 6 ms, B needs 3 ms and C needs 3 ms. This time the server runs the shortest job first and does not interrupt a running job.

What is the average waiting time, in milliseconds, of A, B and C under shortest-job-first?

A. 4 ms
B. 3 ms
C. 2 ms
D. 5 ms

### 6. Who has the highest priority?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Priority reading

An alarm system has three tasks, and a smaller priority number means a higher priority. P1 has priority 3, P2 has priority 1 and P3 has priority 2. All three are ready at the same time.

Which task runs first?

A. P3
B. P1
C. All three together
D. P2

### 7. Two jobs taking turns

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** fcfs-sjf-rr
**Is Curriculum Based:** Yes
**Assessment type:** Round-robin tracing

A kiosk server uses round robin with a time slice of 2 ms. Job A needs 4 ms and job B needs 2 ms. Both arrive at time 0, with A first in the queue. Ignore switch times.

When does job A finish?

A. At 4 ms
B. At 8 ms
C. At 6 ms
D. At 2 ms

### 8. A new job starts at the top

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Feedback queues

A multilevel feedback queue has three levels. A new process enters the top queue, and a process that uses up its whole time slice is moved down one level.

A long calculation that never waits keeps using its full slice. In which queue does a long calculation that never waits finally end up, and why?

A. In the top queue, where it first started out
B. In the middle queue, where it stays permanently
C. Outside every queue, so it is never run
D. In the lowest queue, after sinking step by step

### 9. The job that never gets a turn

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** scheduling-algorithms
**Is Curriculum Based:** Yes
**Assessment type:** Starvation and aging

In a priority scheduler, urgent jobs keep arriving, and a low-priority report job never gets the CPU. The administrator adds aging, which slowly raises the priority of a job the longer it waits.

What does aging achieve for the waiting report job, and why?

A. The CPU runs at a faster speed for the urgent jobs
B. The report job is deleted after it has waited too long
C. The waiting job eventually rises high enough to run
D. The urgent jobs are all removed from the system for good

### 10. The idle gap

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** CPU Scheduling
**Subtopic:** turnaround-time
**Is Curriculum Based:** Yes
**Assessment type:** Utilisation computation

A weather-data server runs two jobs in arrival order. Job A arrives at 0 ms and needs 4 ms. Job B arrives at 6 ms and needs 2 ms. The CPU is idle when nothing is ready, and the idle time counts toward the total time.

What is the CPU utilisation from time 0 until both jobs finish?

A. 75%
B. 100%
C. 50%
D. 60%

---

## Instructor Key

### 1. C

With more ready programs than cores, the OS must choose who runs. The scheduler makes that choice, and the choice affects waiting time and fairness. Option B is not possible, since one core runs one program at a time. Option A and Option D are not scheduling.

### 2. A

A preemptive scheduler can stop a running process, for example when its time runs out or a more urgent one arrives. A non-preemptive one waits until the process blocks or finishes. Option D reverses the definitions. Option B ignores the difference, and Option C is untrue.

### 3. B

Turnaround is 12 − 2 = 10 ms. Waiting is 10 − 4 = 6 ms. Option A forgets to subtract the arrival time. Option D forgets to subtract the burst, and Option C swaps the two values.

### 4. A

A waits 0 ms, B waits 6 ms and C waits 9 ms. The total is 15 and the average is 15 / 3 = 5 ms. Option D is the average under shortest-job-first. Option B is a guess between the two, and Option C is the burst time of the first job.

### 5. B

The order is B, C, A. B waits 0 ms, C waits 3 ms and A waits 6 ms. The total is 9 and the average is 3 ms. Option D is the first-come first-served answer. Option A is a guess between the two, and Option C has no basis.

### 6. D

The smallest number is the highest priority, so priority 1 goes first. That is P2. Option B picks the first task in the list. Option A picks the middle priority, and Option C is impossible on one core.

### 7. C

A runs 0 to 2 ms, then B runs 2 to 4 ms and finishes. A then runs 4 to 6 ms and finishes at 6 ms. Option A is when B finishes. Option D is the end of A's first slice, and Option B has no basis.

### 8. D

Each time the process uses its whole slice it is demoted, so a CPU-heavy job sinks to the lowest queue. Short interactive jobs stay near the top. Option A would need it to wait often. Option B would stop it moving, and Option C would remove it from scheduling.

### 9. C

Aging bounds the wait: a job that waits long enough climbs the ranking until it runs. It does not remove urgent work or delete the waiting job. Option D would change who is served. Option B would lose the report, and Option A is untrue.

### 10. A

A runs 0 to 4, the CPU idles from 4 to 6, and B runs 6 to 8. The CPU worked for 6 ms out of 8 ms, which is 75%. Option B ignores the idle gap. Option C is 4 out of 8, and Option D is 6 out of 10.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 2 |
| Metric computation | 3 |
| Waiting-time computation | 4, 5 |
| Priority reading | 6 |
| Round-robin tracing | 7 |
| Feedback queues | 8 |
| Starvation and aging | 9 |
| Utilisation computation | 10 |

## Unit 5 Topic Coverage

| Unit 5 topic | Questions |
|---|---|
| 1 The CPU Scheduling Problem | 1 |
| 2 Preemptive and Non-Preemptive Scheduling | 2 |
| 3 Scheduling Criteria and Performance Metrics | 3, 10 |
| 4 First-Come, First-Served Scheduling | 4 |
| 5 Shortest Job First and Shortest Remaining Time First | 5 |
| 6 Priority Scheduling and Aging | 6, 9 |
| 7 Round Robin Scheduling | 7 |
| 8 Multilevel Queue and Multilevel Feedback Queue Scheduling | 8 |
| 9 CPU Scheduling Numericals | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
