# Operating Systems 4: Threads & Multithreading — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 8 Unit 4 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The button that still works

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A video-editing app is exporting a movie, and the Cancel button still responds while the export is running.

What is the most likely reason the Cancel button still responds during the export?

A. The export finishes before the user can press anything
B. The Cancel button does not need the CPU at all to work
C. The export runs in one thread and another handles the button
D. The movie is exported by a different computer entirely

### 2. Two cores, four tasks

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** benefits-of-threads
**Is Curriculum Based:** Yes
**Assessment type:** Speed-up reasoning

A program has four independent tasks of 50 ms each. It runs on a machine with two cores. The tasks are run in four threads at once.

About how long does the whole job take, ignoring switching costs?

A. About 100 ms
B. About 25 ms
C. About 200 ms
D. About 50 ms

### 3. Local or global?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Shared versus private

Two threads run a function. A global variable `orders` is declared outside the function, and a variable `temp` is declared inside it. Thread 1 sets `orders` to 5 and sets its own `temp` to 7.

What does thread 2 see?

A. `orders` and `temp` are both left unchanged
B. `orders` is 5, but its own `temp` is unchanged
C. `orders` is unchanged, and its own `temp` is 7
D. `orders` is 5, and its own `temp` is 7 as well

### 4. Closing a file in one thread

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Shared resources

Two threads share one process. Thread A closes file descriptor 4. A moment later thread B tries to write to descriptor 4.

What happens to thread B's write?

A. It fails, because the descriptor table is shared and 4 is closed
B. It works, because each thread has its own descriptor table
C. It makes the whole process end with a crash
D. It writes to a private copy of the file made for thread B

### 5. Why every thread needs its own stack

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A senior engineer explains that every thread gets its own stack even though the threads share the same code and global data.

What is the reason each thread needs its own stack although threads share code and globals?

A. It is used to save the files of the process on the disk when the thread ends
B. It is where all the global variables of the process are kept for every thread
C. It makes the thread run faster than the other threads in the process
D. It holds a thread's own calls and locals, so threads sharing one would clash

### 6. Thread or process?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Cost comparison

A team must start 1,000 small workers every second. A thread starts faster than a process, because it does not need a new address space.

How does creating a thread compare with creating a process in cost, and why?

A. Threads are cheaper, because they share the process's memory and files
B. Processes are cheaper to create, because they need much less setup work
C. Both cost the same, because both are just tasks to the kernel
D. Neither can ever be created while a program is running

### 7. Sharing data is easy, but risky

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Communication

A developer compares how two threads and two separate processes pass data to each other.

How do threads and separate processes differ in the way they can share data?

A. Threads and processes cannot exchange data with each other in any way
B. Threads can never share any data directly, so they must always use pipes
C. Processes can read each other's variables directly without any help
D. Threads can read the same variables directly, but must be careful when writing

### 8. The shared crash

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** concept-of-multithreads
**Is Curriculum Based:** Yes
**Assessment type:** Isolation

A text editor runs its spell checker as a separate process. A second editor runs its spell checker as a thread. In both cases, the spell checker crashes.

Which editor is more likely to stay open?

A. Both are equally likely to stay open
B. Neither, because any crash closes every program
C. The one with the spell checker as a separate process
D. The one with the spell checker as a thread

### 9. A blocking call in a simple library

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Model comparison

A thread library runs all its user-level threads on one kernel thread. One thread calls a slow network function that blocks.

What happens to the program's other threads?

A. They are ended by the library
B. They carry on, because the kernel gives each one its own core
C. They move to another program
D. They all stop, because the single kernel thread is blocked

### 10. One-to-one in plain words

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Model recognition

A runtime uses the one-to-one model, where each user thread is backed by its own kernel thread.

Which benefit does the one-to-one thread model give?

A. It makes threads cost nothing to create or to run
B. One thread can block without stopping the others
C. It removes the need for any stack in each thread
D. It lets only one thread of the program run at a time

### 11. Many threads, one core

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** multithreading-models
**Is Curriculum Based:** Yes
**Assessment type:** Parallelism

A program uses the many-to-one model, with ten user threads on one kernel thread. It runs on a machine with eight cores, and all ten threads have plenty of work.

How many cores can the program use at one time?

A. One
B. Two
C. Eight
D. Ten

### 12. Three threads, three states

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Thread states

Thread A is waiting for the user to press a key. Thread B is running on a core. Thread C is ready and waiting for a free core.

What state is each of the three threads in?

A. A is runnable, B is blocked and C is running
B. A is blocked, B is running and C is runnable
C. A is running, B is runnable and C is blocked
D. A is runnable, B is running and C is blocked

### 13. What the thread control block holds

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** TCB contents

The kernel keeps a small thread control block (TCB) for each thread.

Which item belongs in a thread's own TCB?

A. The text of the program's source code
B. The list of all open files in the process
C. The thread's saved registers and stack pointer
D. The password of the user who started the program

### 14. Keeping the result until someone asks

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** definition-of-thread
**Is Curriculum Based:** Yes
**Assessment type:** Joinable threads

A joinable thread finishes its work and returns a result. Nobody has called `pthread_join` on it yet.

What is the state of the thread's resources?

A. They are freed at once when the thread finishes
B. They are kept until another thread joins it
C. They are freed when the program has one more thread
D. They are given to the main thread automatically

### 15. What create returns

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** POSIX threads

A program calls `pthread_create` to start a worker. The call succeeds.

What does `pthread_create` return?

A. The number of threads in the program
B. The worker's result
C. -1, and 0 reports an error
D. 0, and a non-zero value reports an error

### 16. The loop with the shared address

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Argument passing

A loop creates three threads and gives each one `&i`, the address of the loop variable. Each thread prints the number it finds at that address.

What will the three threads print, and why?

A. Not guaranteed, because all three read one changing variable
B. It always prints 3 three times, once for each thread
C. It always prints 0, 1 and 2 in the order of creation
D. Each thread has its own private copy of the variable `i`

### 17. Why keep threads ready

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Thread pools

A server uses a pool of 8 worker threads that are created once and reused for every request.

What is the main advantage of creating the 8 worker threads once and reusing them?

A. It removes the need for any memory at all
B. It makes every request run on a separate computer
C. It avoids creating a thread for every request
D. It stops requests from ever having to wait

### 18. How big should the pool be?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** thread-libraries
**Is Curriculum Based:** Yes
**Assessment type:** Pool sizing

A pool serves tasks that only do calculations and never wait for anything. The machine has 8 cores.

About how many worker threads make sense?

A. About 80, ten per core
B. About 8, one per core
C. About 800, a hundred per core
D. About 1, a single thread

### 19. What thread-safe means

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A library function is documented as thread-safe.

What does it mean for a library function to be documented as thread-safe?

A. It runs faster the more threads are used with it
B. It cannot be used in any program that uses locks
C. It works correctly when threads call it together
D. It can only ever be called by one thread at all

### 20. A private copy of errno

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Threads & Multithreading
**Subtopic:** threading-issues
**Is Curriculum Based:** Yes
**Assessment type:** Thread-local storage

Two threads each call `open` on different files at the same time, and both calls fail for different reasons. Each thread then reads `errno`.

Why does each of the two threads read its own error number from `errno`?

A. The kernel waits for one thread to finish before the other starts
B. Only the first thread to fail gets an error number
C. `errno` is a global variable shared by all the threads
D. `errno` is thread-local, so each thread has its own copy

---

## Instructor Key

### 1. C

Using separate threads for long work and for the user interface keeps the program responsive. While one thread works, another can answer the button. Option A contradicts the long export. Option B is false, since every button press needs the CPU, and Option D is not how a single app runs.

### 2. A

Two cores can run two tasks at a time, so the four tasks take two rounds of 50 ms, which is 100 ms. Option D would need four cores. Option C is the single-thread time of 200 ms, and Option B would need eight cores.

### 3. B

The global variable is shared by every thread, so thread 2 sees 5. The local variable `temp` lives on each thread's own stack, so thread 1's change does not reach thread 2. The other options swap or mix the two cases.

### 4. A

Open files belong to the process, so a close by one thread affects all of them. Thread B's write gets an error. Option B gives each thread a private table, which they do not have. Option D invents a copy, and Option C is not what an error does.

### 5. D

A stack holds a thread's call history, arguments and locals. Two threads at different points in the code need separate stacks. Option B is wrong, since globals are in shared memory. Option A confuses it with storage, and Option C gives a speed claim with no basis.

### 6. A

A thread needs only its own stack and a small record, whereas a process needs its own address space and tables. That is why threads are cheaper. Option B reverses this. Option C ignores the difference, and Option D is untrue.

### 7. D

Threads share one address space, so passing data is fast and simple, but two threads changing the same data can cause errors. Processes need pipes, shared memory or messages. Option B reverses the rules. Option C ignores that processes are isolated, and Option A is untrue.

### 8. C

A crash in a separate process does not affect the editor's process, but a crash in a thread brings down the whole process. Isolation is the benefit of processes. Option D gets the isolation backwards. Option A ignores the difference, and Option B is untrue.

### 9. D

The kernel sees only one thread, so a blocking call stops it and all the user threads riding on it. Option B assumes a separate kernel thread each. Option A and Option C are not things a library does.

### 10. B

With one kernel thread per user thread, the kernel can block one without touching the rest and can run several on different cores. The cost is that each thread is a bit more expensive. Option A is untrue. Option D describes the many-to-one model, and Option C is untrue.

### 11. A

Only one kernel thread exists, and a kernel thread runs on one core at a time. The other seven cores stay idle for this program. Option C assumes every core is used. Option D counts user threads, and Option B has no basis.

### 12. B

A thread waiting for an event is blocked, one on a core is running, and one ready for a core is runnable. The other options mix the labels.

### 13. C

The TCB holds what is unique to one thread: its registers, stack pointer, state and priority. Open files and memory maps are in the process control block. Option B belongs to the process. Option A is not stored by the kernel for threads, and Option D is unrelated.

### 14. B

A joinable thread keeps its stack and record so that its return value can be collected. Joining it, or creating it as detached, lets the system clean up. Option A describes a detached thread. Option D and Option C invent rules.

### 15. D

Unlike many system calls, the pthread functions return 0 on success and an error number on failure. They do not return -1 or the thread's result. Option C reverses the convention. Option B would need the thread to have finished, and Option A is not what the call reports.

### 16. A

All three threads receive the address of one variable, so each reads whatever it holds when the thread runs. The fix is to pass a separate value to every thread. Option C assumes creation order is run order. Option B assumes the loop always finishes first, and Option D confuses a pointer with a copy.

### 17. C

Creating and destroying threads has a cost, and a pool pays it once. Requests can still wait in the queue when all workers are busy. Option B is not what a pool does. Option D is untrue, and Option A is untrue.

### 18. B

For work that never waits, a thread keeps a core busy by itself. More threads than cores only add switching. Option C is a hundred times too many. Option D would use only one core, and Option A is also too many.

### 19. C

A thread-safe function gives correct results even when many threads use it together, usually by avoiding shared data or by using locks. Option D describes a restriction. Option A is a speed claim, and Option B is untrue.

### 20. D

POSIX systems store `errno` per thread, a use of thread-local storage, so a failure in one thread cannot overwrite the value another thread is about to read. Option C would cause the very problem the design avoids. Option A is untrue, and Option B is untrue.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 5, 19 |
| Speed-up reasoning | 2 |
| Shared versus private | 3 |
| Shared resources | 4 |
| Cost comparison | 6 |
| Communication | 7 |
| Isolation | 8 |
| Model comparison | 9 |
| Model recognition | 10 |
| Parallelism | 11 |
| Thread states | 12 |
| TCB contents | 13 |
| Joinable threads | 14 |
| POSIX threads | 15 |
| Argument passing | 16 |
| Thread pools | 17 |
| Pool sizing | 18 |
| Thread-local storage | 20 |

## Unit 4 Topic Coverage

| Unit 4 topic | Questions |
|---|---|
| 1 Why Threads Exist | 1, 2 |
| 2 Thread Ownership and Resource Sharing | 3, 4, 5, 20 |
| 3 Processes vs Threads | 6, 7, 8 |
| 4 User-Level and Kernel-Level Threads | 9, 10, 11 |
| 5 Thread Lifecycle and the Thread Control Block | 12, 13, 14 |
| 6 POSIX Threads | 14, 15, 16 |
| 7 Thread Pools | 17, 18 |
| 8 Thread Safety, Reentrancy and Thread-Local Storage | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 14 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
