# Operating Systems 10: Deadlocks — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 7 Unit 10 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Two programs, two devices

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** definition-of-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A scanning program holds the scanner and waits for the printer. A printing program holds the printer and waits for the scanner. Neither will release what it holds until it gets the other device.

What is the name of this situation, and why can neither program proceed?

A. A race condition, because both use the same device together
B. Starvation, because both programs are too slow to finish
C. Deadlock, because each waits for a resource held by the other
D. Thrashing, because the memory has become too small

### 2. Which one is not a condition?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Condition recognition

For a deadlock to occur, four conditions must hold together: mutual exclusion, hold and wait, no preemption, and circular wait.

Which of the following is NOT one of the four conditions?

A. Time slicing, where the CPU is shared among tasks in turns
B. No preemption: a resource cannot be taken away by force
C. Circular wait: processes wait for each other in a ring
D. Hold and wait: a process keeps one resource and asks for more

### 3. A ring in the graph

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Resource allocation graph

A resource allocation graph shows P1 holding R1 and requesting R2, and P2 holding R2 and requesting R1. Each resource has only one instance. The graph contains a cycle P1 → R2 → P2 → R1 → P1.

What does the cycle P1 → R2 → P2 → R1 → P1 tell us about these two single-instance resources?

A. There is no deadlock, because a cycle is always harmless
B. There is a deadlock, since each resource has one instance
C. The resources in the system are really unlimited
D. The processes are about to finish their work normally

### 4. A cycle that is not a deadlock

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** necessary-and-sufficient-conditions-for-deadlock
**Is Curriculum Based:** Yes
**Assessment type:** Resource allocation graph

A resource type R has two instances. P1 holds one and P3 holds the other, and P3 is not waiting for anything. P1 and P2 form a cycle with R, but P3 will finish soon and release its instance.

Is this a deadlock, given that P3 will finish and release its instance of R?

A. No, since P3 can finish and release an instance of R
B. Yes, because P3 holds one instance of the resource
C. No, because cycles are not possible with two instances
D. Yes, because every cycle in the graph is a deadlock

### 5. Ask for everything at the start

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-prevention
**Is Curriculum Based:** Yes
**Assessment type:** Prevention

To prevent deadlock, a system requires every process to request all the resources it will ever need before it starts, and not to ask for more later.

Which of the four deadlock conditions does requiring all resources up front break, and why?

A. Circular wait, because the resources have been numbered
B. Hold and wait, since no process holds some while it waits
C. No preemption, because the resources can be taken away
D. Mutual exclusion, because the resources become shareable

### 6. Numbering the resources

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-prevention
**Is Curriculum Based:** Yes
**Assessment type:** Prevention

A system gives each resource a number, and processes may request resources only in increasing order of number.

Which deadlock condition does the increasing-number rule break, and why?

A. Mutual exclusion, because numbers make resources shareable
B. Hold and wait, because the resources are all acquired together
C. No preemption, because numbers let resources be taken away
D. Circular wait, since a ring would need a decrease somewhere

### 7. Is the system safe?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Safe state

A system is in a safe state if there is some order in which every process can finish, even if each asks for its maximum demand.

What does it mean for the system to be in an unsafe state?

A. Deadlock has already happened and nothing can move
B. No resources are in use anywhere in the system
C. No order is guaranteed, so deadlock might happen later
D. All of the processes have already finished running

### 8. Who can finish first?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-avoidance-bankers-algorithm
**Is Curriculum Based:** Yes
**Assessment type:** Banker's algorithm

A system has 12 units of one resource. The Banker's algorithm is used.

| Process | Allocated | Maximum |
|---|---:|---:|
| P0 | 5 | 10 |
| P1 | 2 | 4 |
| P2 | 2 | 9 |

There are 3 units available. Need is Maximum minus Allocated.

Which process can finish first, and is the state safe?

A. P0, since it holds the most units; the state is unsafe
B. P2, since it comes last in the table; the state is unsafe
C. None can finish at all, so the state is unsafe
D. P1, since its need of 2 fits in 3 units; the state is safe

### 9. Who is waiting for whom?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Detection

A system builds a wait-for graph, in which an arrow from P to Q means P waits for a resource held by Q. The arrows are P1 → P2, P2 → P3 and P3 → P1.

What does the cycle in this wait-for graph show about P1, P2 and P3?

A. A tree, so the processes can all finish
B. A chain, so only P1 is blocked
C. A cycle, so P1, P2 and P3 are deadlocked
D. No cycle, so there is no deadlock

### 10. Breaking a deadlock

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Deadlocks
**Subtopic:** deadlock-detection-and-recovery
**Is Curriculum Based:** Yes
**Assessment type:** Recovery

A system detects that three processes are deadlocked. The operator decides to end one of the processes so that the others can proceed.

What is the recovery approach of ending a deadlocked process called, and what must the system choose?

A. Recovery by termination, and a victim process must be chosen
B. Prevention by ordering, and a number must be chosen
C. Avoidance by safe states, and a state must be chosen
D. Prevention by sharing, and a device must be chosen

---

## Instructor Key

### 1. C

Deadlock means a set of processes are all waiting for resources held by others in the set, so none can proceed. Option B describes one process being passed over. Option A is about timing of data access, and Option D is about memory.

### 2. A

The four conditions are mutual exclusion, hold and wait, no preemption and circular wait. Time slicing is a scheduling technique and has nothing to do with deadlock. The other three are real conditions.

### 3. B

With single-instance resources, a cycle in the graph means deadlock. Each process holds what the other needs. Option A is wrong for this case. Option D and Option C are not implications of a cycle.

### 4. A

When a resource has several instances, a cycle is necessary but not sufficient for deadlock. If a process outside the cycle can release an instance, the others can continue. Option D is true only for single instances. Option B has no basis, and Option C is wrong because cycles are possible.

### 5. B

If all needed resources are acquired together, a process never holds one while waiting for another. This breaks hold and wait. Option D does not change sharing. Option A would need an ordering, and Option C would need forced release.

### 6. D

In a cycle some process would have to wait for a lower-numbered resource than one it holds, which the rule forbids. So a circular wait cannot form. Option B, Option A and Option C are not effects of an ordering rule.

### 7. C

Unsafe does not mean deadlocked: it means the system can no longer guarantee that every process will finish. Avoidance algorithms keep the system out of unsafe states. Option A describes a deadlock, and Option D and Option B have no basis.

### 8. D

The needs are 5, 2 and 7. P1 can run with the 3 units and then returns 4, making 5 available, so P0 can finish and then P2, giving the safe order P1, P0, P2. Option A cannot start with a need of 5 against 3. Option B needs 7, and Option C is wrong because P1 can run.

### 9. C

Following the arrows gives P1 → P2 → P3 → P1, a cycle, so the three processes wait on each other for ever. Option D misreads the arrows. Option B and Option A describe shapes that are not in the graph.

### 10. A

Ending processes is one way to recover from a deadlock, and the system picks a victim, for example the one that has done the least work. Option B, Option C and Option D are different techniques.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Condition recognition | 2 |
| Resource allocation graph | 3, 4 |
| Prevention | 5, 6 |
| Safe state | 7 |
| Banker's algorithm | 8 |
| Detection | 9 |
| Recovery | 10 |

## Unit 10 Topic Coverage

| Unit 10 topic | Questions |
|---|---|
| 1 Deadlock: The Problem and Its Conditions | 1, 2 |
| 2 Resource Allocation Graphs | 3, 4 |
| 3 Deadlock Prevention | 5, 6 |
| 4 Deadlock Avoidance and Safe States | 7 |
| 5 Banker's Algorithm | 8 |
| 6 Deadlock Detection | 9 |
| 7 Deadlock Recovery | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions
- Intermediate: 5 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
