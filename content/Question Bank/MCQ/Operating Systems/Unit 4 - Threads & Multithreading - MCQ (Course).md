# Operating Systems 4: Threads & Multithreading — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Threads & Multithreading
- **Chapter:** Unit 4
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 8 Unit 4 topics (Why Threads Exist; Thread Ownership and Resource Sharing; Processes vs Threads; User-Level and Kernel-Level Threads; Thread Lifecycle and the Thread Control Block; POSIX Threads; Thread Pools; Thread Safety, Reentrancy and Thread-Local Storage)
- **Taxonomy:** Subject `tactical`, topics `processes-thread-and-process-scheduling` (subtopics `benefits-of-threads`, `definition-of-thread`, `concept-of-multithreads`) and `processes-and-scheduling` (subtopics `multithreading-models`, `thread-libraries`, `threading-issues`) from the existing ByteXL slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 4 material only. CPU scheduling algorithms, inter-process communication, synchronisation primitives and deadlock are excluded; locks appear only as a remedy.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 8 Unit 4 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The app that must stay responsive

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A photo app downloads a large album from the internet. While the download is running, the user can still scroll and tap buttons without the screen freezing.

Which design explains why the screen does not freeze during the download?

A. The app asks the user to wait until the download ends
B. The app runs the download first and the screen only afterwards
C. The app uses one thread for the download and another for the screen
D. The app uses a separate computer for the screen

### 2. What each thread keeps for itself

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Shared versus private

Two threads in the same process run the same function. The function has a local variable `i` and the process has a global variable `total`.

Which of `i` and `total` does each thread have its own copy of, and which do the threads share?

A. Each thread has its own `i`, and both threads share the same `total`
B. Each thread has its own copy of both `i` and `total`
C. Both threads share the same `i` and the same `total`
D. Both threads share the same `i`, and each has its own `total`

### 3. When one worker crashes

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Process versus thread

A server runs four workers as four threads inside one process. One thread uses a null pointer and crashes the program.

What happens to the other three threads?

A. They keep running normally, because each thread is independent
B. They are ended too, because they share the same process
C. They are paused and then continue later
D. They move to a different process automatically

### 4. The one that blocks everything

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Model comparison

A program has four user-level threads that all run on one kernel thread. One of them makes a blocking `read` from the disk.

What happens to the other three threads?

A. They are blocked too; the kernel sees one thread
B. They are ended by the kernel as a punishment
C. They run faster, because there is less competition
D. They keep running normally on the other cores

### 5. Three threads, three conditions

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Thread states

A process has three threads. Thread A is running on a core. Thread B is waiting for a disk read. Thread C could run but has no free core.

What are the states of A, B and C?

A. A is blocked, B is runnable and C is running
B. A is running, B is blocked and C is runnable
C. A is running, B is runnable and C is blocked
D. A is runnable, B is running and C is blocked

### 6. Starting and collecting a thread

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** POSIX threads

A C program calls `pthread_create` to start a worker thread. Later the main thread calls `pthread_join` on it.

What does `pthread_join` do?

A. It cancels the worker thread immediately without waiting
B. It starts a second worker thread for the program
C. It copies the worker thread's stack to the main thread
D. It waits until the worker finishes and can receive its result

### 7. Why keep workers waiting?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Thread pools

A web server receives thousands of small requests every minute. Creating a new thread for every request is slow, so the server keeps a fixed set of worker threads that take requests from a queue.

What is a fixed set of reusable worker threads fed from a queue called, and what is its main benefit?

A. A process tree, which makes each request run as a child process
B. A thread lock, which stops requests from running together
C. A thread pool, which reuses threads rather than creating new ones
D. A cache, which stores finished requests for later

### 8. Why the counter came out wrong

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Race condition

Two threads each add 1 to a shared counter 1,000 times, with no locks. The counter starts at 0. The programmer expects 2,000 but sometimes sees a smaller number such as 1,874.

What is the most likely reason the counter sometimes ends below 2,000?

A. The computer made an arithmetic mistake while adding
B. One of the two threads never started at all
C. The counter can only hold values up to about 1,874
D. Two threads can read the same value, so one update is lost

### 9. Four tasks on four cores

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Speed-up reasoning

A program has four independent tasks, and each takes 100 ms on one core. The machine has four cores. The programmer runs the four tasks in four threads at the same time.

About how long does the whole job take?

A. About 200 ms
B. About 25 ms
C. About 100 ms
D. About 400 ms

### 10. Keeping the cost of creating a thread low

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Process versus thread

A developer compares creating a new process with creating a new thread inside an existing process.

How does the cost of creating a thread compare with creating a process, and why?

A. Creating a thread is cheaper, because it reuses the process's address space and open files
B. Creating a thread is more expensive, because it needs a whole new address space
C. They cost exactly the same, because both use the same system call
D. Creating a thread is impossible inside an existing process

---

## Instructor Key

### 1. C

Threads let one program do several things at once. A download thread can wait for the network while a separate thread keeps the screen responsive. Option B would freeze the screen. Option A blocks the user, and Option D is not how a single app is built.

### 2. A

Local variables live on a thread's own stack, so each thread has its own. Global variables live in the process's shared memory, so all threads see the same one. Option D swaps the two. Option B makes everything private, and Option C makes everything shared.

### 3. B

All threads of a process share one address space, so a crash in one takes down the whole process. Separate processes would isolate the failure. Option A describes the isolation of processes, not threads. Option D and Option C describe recoveries that do not happen.

### 4. A

The kernel does not know about the user-level threads, so a blocking call stops the one kernel thread, and with it all of them. A one-to-one model avoids this. Option D would need more kernel threads. Option B and Option C describe effects that do not follow.

### 5. B

Each thread has its own state. A thread on a core is running, one waiting for an event is blocked, and one that could run but has no core is runnable. The process as a whole has no single state. The other options mix these labels.

### 6. D

`pthread_join` makes the caller wait for another thread to end and lets it collect the value that thread returned. Option B describes `pthread_create`. Option A would be `pthread_cancel`, and Option C is not something join does.

### 7. C

A thread pool keeps a number of workers ready and gives them tasks from a queue, so the cost of creating a thread is not paid for every task. Option A describes creating processes. Option D describes storing results, and Option B describes mutual exclusion.

### 8. D

An increment is read, add, write. If two threads read the same value before either writes it, one of the two updates is overwritten. This is a race condition, fixed by a lock or an atomic operation. Option A blames the hardware. Option B would give a much smaller total, and Option C invents a limit.

### 9. C

Four cores can run four threads at once, so all four tasks finish together in about 100 ms. One thread would take 400 ms. Option D is the one-thread time. Option B divides by four twice, and Option A would be right only with two cores.

### 10. A

A new thread shares the code, global data, heap and open files of its process and needs only its own stack and a small record. A new process needs its own address space. Option B reverses the costs. Option C ignores the difference in work, and Option D denies that threads exist.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Shared versus private | 2 |
| Process versus thread | 3, 10 |
| Model comparison | 4 |
| Thread states | 5 |
| POSIX threads | 6 |
| Thread pools | 7 |
| Race condition | 8 |
| Speed-up reasoning | 9 |

## Unit 4 Topic Coverage

| Unit 4 topic | Questions |
|---|---|
| 1 Why Threads Exist | 1, 9 |
| 2 Thread Ownership and Resource Sharing | 2 |
| 3 Processes vs Threads | 3, 10 |
| 4 User-Level and Kernel-Level Threads | 4 |
| 5 Thread Lifecycle and the Thread Control Block | 5 |
| 6 POSIX Threads | 6 |
| 7 Thread Pools | 7 |
| 8 Thread Safety, Reentrancy and Thread-Local Storage | 8 |

## Difficulty and Answer-Key Balance

- Foundational: 8 questions
- Intermediate: 2 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
