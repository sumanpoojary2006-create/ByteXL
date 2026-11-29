# Operating Systems 10: Deadlocks — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Deadlocks
- **Chapter:** Unit 10
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 7 Unit 10 topics (Deadlock: The Problem and Its Conditions; Resource Allocation Graphs; Deadlock Prevention; Deadlock Avoidance and Safe States; Banker's Algorithm; Deadlock Detection; Deadlock Recovery)
- **Taxonomy:** Subject `tactical`, topic `deadlocks`, subtopics `definition-of-deadlock`, `necessary-and-sufficient-conditions-for-deadlock`, `deadlock-prevention`, `deadlock-avoidance-bankers-algorithm` and `deadlock-detection-and-recovery` from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 10 material only. Synchronization primitives, memory management and file systems are excluded. Banker's algorithm examples use one resource type and at most three processes.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 7 Unit 10 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Two bridges, two cars

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** definition-of-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

Two delivery vans meet on a one-lane bridge from opposite sides. Neither will reverse, and neither can cross until the other leaves.

Which computing problem do the two vans resemble, and why?

A. Starvation, because one van is always passed over by the other
B. Paging, because the vans are moving data between memory and disk
C. Deadlock, because each is waiting for the other to release the lane
D. Compilation, because the vans are turning source code into programs

### 2. Holding one and asking for another

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Condition recognition

A process holds a lock on a customer record and then asks for a lock on an account record, without releasing the first.

Which of the four deadlock conditions does holding the customer lock while asking for the account lock show?

A. Hold and wait, because it keeps one resource while requesting another
B. Mutual exclusion, because the lock is shared by every process
C. No preemption, because the lock can be taken by force
D. Circular wait, because the locks are held in a ring of processes

### 3. Deadlock or just slow?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** definition-of-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Deadlock versus starvation

A set of four processes is waiting, and none of them can ever continue, because each is waiting for a resource held by another in the set.

Is the situation of these four waiting processes deadlock or starvation, and why?

A. Both, because waiting always means both problems
B. Deadlock, because no process in the set can ever make progress
C. Starvation, because the processes are waiting for a long time
D. Neither, because waiting is always temporary

### 4. Reading the arrows

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Resource allocation graph

In a resource allocation graph, an arrow from a process to a resource means the process is requesting it. An arrow from a resource to a process means the resource is assigned to that process.

P1 → R1 and R1 → P2 appear in the graph. What do the edges P1 → R1 and R1 → P2 say about who requests and who holds R1?

A. P1 requests R1, and P2 currently holds R1
B. P1 holds R1, and P2 is requesting R1 as well
C. R1 is requesting both P1 and P2 at once
D. P1 and P2 hold R1 together at the same time

### 5. A ring with one copy each

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Resource allocation graph

A graph has two processes and two resources, each with a single instance. P1 holds R1 and requests R2. P2 holds R2 and requests R1.

Is there a deadlock, and why?

A. No, because the graph has only four nodes
B. No, because both processes hold a resource
C. Yes, because there are more resources than processes
D. Yes, because the cycle involves single-instance resources

### 6. A cycle with a spare copy

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Resource allocation graph

Resource R has two instances. P1 and P2 form a cycle through R, but a third process P3, which is not waiting for anything, holds the second instance and will release it soon.

Is the cycle through R a certain deadlock, and why or why not?

A. A cycle exists, but P3 may release a copy, so no deadlock yet
B. There is a deadlock for certain, because a cycle always means one
C. There is no cycle at all in this particular graph
D. P3 is deadlocked as well as P1 and P2 in the cycle

### 7. Why printers cannot be shared

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-prevention
**Is Curriculum Based:** Yes
**Assessment type:** Prevention

A designer wants to prevent deadlock by removing mutual exclusion, so that resources can be shared. This works for read-only files but not for a printer.

Why not for a printer?

A. Printers are not counted as resources by the system
B. A printer is too fast to be shared between any two jobs
C. Printers have no instances, so they cannot be requested
D. Two jobs printing together would mix their pages

### 8. The cost of asking early

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-prevention
**Is Curriculum Based:** Yes
**Assessment type:** Prevention

To break hold and wait, a process must request all its resources at the start. A process needs a tape drive for only the last minute of a two-hour run.

What is the main drawback of requesting every resource at the start, as this tape-drive job shows?

A. The drive is damaged by being held for so long
B. The process cannot be started at all by the system
C. The drive sits idle for nearly two hours, a waste
D. The process runs faster than it really needs to run

### 9. Always lock A before B

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-prevention
**Is Curriculum Based:** Yes
**Assessment type:** Prevention

A program always locks mutex A before mutex B, in every thread.

Which deadlock condition is prevented?

A. Hold and wait, since threads release A before taking B
B. Mutual exclusion, since the locks become shareable
C. No preemption, since locks can be taken by force
D. Circular wait, since no thread can wait for A while holding B

### 10. What safe means

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Safe state

A system is described as being in a safe state.

What does a safe state guarantee about the processes finishing?

A. No process will ever need any further resources at all
B. There is an order in which every process can still finish
C. No process is waiting for anything right now
D. All of the resources are currently free to use

### 11. Unsafe is not deadlock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Safe state

A system moves into an unsafe state. All processes are still running normally and none is blocked.

What does moving into an unsafe state mean for the processes that are still running?

A. Deadlock is possible, but it is not certain
B. All processes must be ended immediately
C. Deadlock has already occurred in the system
D. Deadlock is impossible for ever after this

### 12. What avoidance needs to know

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Avoidance

A deadlock-avoidance scheme such as the Banker's algorithm must be given certain information when a process starts.

What information about each process must the Banker's algorithm be given in advance?

A. The colour of the process in the process table
B. The maximum of each resource the process may request
C. The name of the programmer who wrote the process
D. The size of the screen attached to the machine

### 13. How much is still needed?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Banker's algorithm

In the Banker's algorithm, Need is Maximum minus Allocated. A process has a maximum of 7 units and currently holds 3.

What is its remaining Need?

A. 3
B. 10
C. 4
D. 7

### 14. Finding a safe order

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Banker's algorithm

A system has 10 units of a resource, and 2 are available.

| Process | Allocated | Needs |
|---|---:|---:|
| P0 | 4 | 2 |
| P1 | 3 | 5 |
| P2 | 1 | 2 |

In what order can the three processes run so that all of them finish?

A. P1, then P0, then P2
B. P0, then P2, then P1
C. No order works
D. P1, then P2, then P0

### 15. Should the request be granted?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Banker's algorithm

Using the same system, with 2 units available, process P1 now requests 2 units. If granted, 0 units would remain, and P0 and P2 each still need 2 while P1 would need 3 more.

What should the Banker's algorithm decide?

A. End P0 first and then grant the request
B. Grant it, because P1 happened to ask first
C. Grant it, because 2 units are available right now
D. Deny it, because afterwards no process could finish

### 16. Who waits for whom

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Detection

A detector builds a wait-for graph from a resource allocation graph. P1 waits for P2, and P2 waits for P1.

What does the detector conclude about P1 and P2 from the wait-for graph, and why?

A. The two are deadlocked, since the graph has a cycle
B. Only P1 is blocked, while P2 is able to continue
C. Both can finish, because each of them is waiting
D. There is a deadlock only with a third process

### 17. How often to look

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Detection

A system uses a detection algorithm that is expensive to run. The administrator must choose how often to run it.

What is the trade-off in choosing how often to run the detection algorithm?

A. Running it never costs any CPU time at all
B. Frequent runs make deadlocks impossible from then on
C. Frequent runs find deadlocks sooner but cost more CPU time
D. Rare runs find deadlocks sooner than frequent runs

### 18. End all, or end one at a time

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Recovery

To recover from a deadlock, the system can end all the deadlocked processes at once, or end them one at a time until the cycle is broken.

How do ending every deadlocked process at once and ending them one at a time compare?

A. Neither approach is ever able to end a deadlock
B. Ending all is wasteful; ending one at a time is slower
C. Ending all loses less work than ending just one
D. Ending one at a time is always the faster way

### 19. Choosing the victim

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Recovery

The system must pick which deadlocked process to end. It prefers the one that has done the least work and holds the fewest resources.

Why is it sensible to end the process that has done the least work and holds the fewest resources?

A. It increases the number of deadlocks in the system
B. It protects the longest process from any harm
C. It keeps the cost low, because little work is lost
D. It makes the chosen process run faster later

### 20. Rolling back to a checkpoint

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Recovery

Instead of ending a process, a system takes back a resource and rolls the process back to an earlier saved point, called a checkpoint. It restarts from there later.

What must the system have done earlier for a rollback to a checkpoint to be possible?

A. The process must always run on a different machine
B. The checkpoint must only be made after the deadlock
C. The process must never use any resources at all
D. The system must save checkpoints in advance

---

## Instructor Key

### 1. C

Each side holds part of the road and waits for the other to free the rest, so neither can proceed, which is a deadlock. Option A describes one party being skipped. Option B and Option D are unrelated concepts.

### 2. A

Holding a resource while waiting for another is hold and wait. Circular wait needs a ring of processes, and no preemption means resources cannot be taken away. Option D needs more than one process, Option C is the opposite of the condition, and Option B misstates it.

### 3. B

In deadlock none of the processes in the set can proceed unless something outside intervenes. In starvation others keep making progress while one is passed over. Option C confuses long waiting with permanent waiting. Option D and Option A are untrue.

### 4. A

The arrow from P1 to R1 is a request edge, and the arrow from R1 to P2 is an assignment edge. So P1 is waiting for R1, which P2 holds. Option B swaps the directions. Option D and Option C do not match the arrow types.

### 5. D

The cycle P1 → R2 → P2 → R1 → P1 with single instances means neither process can ever get the other resource. Option B ignores what each requests. Option A and Option C are not tests for deadlock.

### 6. A

For resources with several instances, a cycle is necessary but not sufficient. P3 can finish, freeing an instance, which lets the cycle resolve. Option B applies the single-instance rule. Option C denies the cycle, and Option D wrongly includes P3.

### 7. D

Some resources are inherently non-shareable, so mutual exclusion cannot be removed for them. Option B, Option C and Option A are untrue.

### 8. C

Requesting everything early keeps resources tied up much longer than necessary, which lowers utilisation. It can also cause starvation for processes that need popular resources. Option D, Option A and Option B are not the drawback.

### 9. D

A fixed order means a wait can only go from a lower to a higher lock, so a cycle cannot form. Option B would mean the locks are not locks. Option A and Option C do not describe an ordering rule.

### 10. B

A safe state means there is at least one sequence in which each process can obtain its remaining needs and finish. It does not mean that nothing is waiting. Option A, Option D and Option C are not guaranteed.

### 11. A

An unsafe state is a warning, not a deadlock. If processes do not ask for their full maximum at the worst moment, they may all finish. Option C, Option D and Option B overstate or deny the risk.

### 12. B

The algorithm checks whether granting a request leaves a safe state, which needs the maximum possible demand of each process. The other items are irrelevant.

### 13. C

Need = 7 − 3 = 4 units. Option B adds instead of subtracting. Option A is the current allocation, and Option D is the maximum.

### 14. B

P0 needs 2, which fits in the 2 available, and returns 4, giving 6. P2 then needs 2 and returns 1, giving 7, and P1 needs 5 and fits. Option A cannot start, since P1 needs 5 against 2 available. Option D also starts with P1, and Option C is wrong because a safe order exists.

### 15. D

After granting, nobody's remaining need fits in the zero units left, so the state would be unsafe. The algorithm denies the request even though the units are available. Option C ignores the safety check. Option B is not a criterion, and Option A is not part of the algorithm.

### 16. A

A cycle in a wait-for graph with single instances means deadlock. Option C confuses waiting with progress. Option B ignores that P2 also waits, and Option D is untrue.

### 17. C

Frequent checks shorten the time that processes stay deadlocked but consume CPU time. Rare checks save time but allow deadlocks to last longer. Option B, Option D and Option A are untrue.

### 18. B

Terminating everything breaks the deadlock immediately but throws away all the work done, while one at a time needs the detector to run after each termination. Option C, Option D and Option A are untrue.

### 19. C

A good victim is cheap to end: little progress is lost, few resources need to be reclaimed, and it is easy to restart. Option D, Option A and Option B are not purposes of the rule.

### 20. D

Rollback needs a saved state to return to, so checkpoints must be taken in advance. Option C, Option A and Option B do not help.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Condition recognition | 2 |
| Deadlock versus starvation | 3 |
| Resource allocation graph | 4, 5, 6 |
| Prevention | 7, 8, 9 |
| Safe state | 10, 11 |
| Avoidance | 12 |
| Banker's algorithm | 13, 14, 15 |
| Detection | 16, 17 |
| Recovery | 18, 19, 20 |

## Unit 10 Topic Coverage

| Unit 10 topic | Questions |
|---|---|
| 1 Deadlock: The Problem and Its Conditions | 1, 2, 3 |
| 2 Resource Allocation Graphs | 4, 5, 6 |
| 3 Deadlock Prevention | 7, 8, 9 |
| 4 Deadlock Avoidance and Safe States | 10, 11, 12 |
| 5 Banker's Algorithm | 13, 14, 15 |
| 6 Deadlock Detection | 16, 17 |
| 7 Deadlock Recovery | 18, 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 8 questions
- Intermediate: 12 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
