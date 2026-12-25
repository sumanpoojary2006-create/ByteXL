# Operating Systems 6: Inter-Process Communication — 10 Easy MCQs (Course, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Inter-Process Communication
- **Chapter:** Unit 6
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 7 Unit 6 topics (Why Processes Communicate; Shared Memory; Message Passing; Pipes and FIFOs; Signals; Sockets for Process Communication; Choosing an IPC Mechanism)
- **Taxonomy:** Subject `tactical`, topics `processes-and-scheduling` (subtopic `inter-process-communication`) and `inter-process-communication` (subtopic `message-passing`) from the existing ByteXL slug list; no dedicated slugs exist yet for pipes, signals or sockets, so those questions use `inter-process-communication`
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 6 material only. CPU scheduling, mutual-exclusion algorithms, deadlock and memory management are excluded.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 7 Unit 6 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Why processes cannot just read each other

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A bank runs a fraud-check program and a reporting program as two separate processes. The reporting program cannot read the fraud-check program's variables directly.

Why is that, and what must the two programs use to share data?

A. The operating system deletes any data that is shared between them
B. The programs are far too slow to share anything at all
C. Each process has its own protected memory, so they must use IPC
D. Only programs written in the same language can talk to each other

### 2. Memory that two processes share

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Shared memory

Two processes on one machine map the same region of memory. One writes a value there and the other reads it directly, with no data copied by the kernel.

What must the programmers add themselves?

A. Coordination, such as a semaphore, so reads do not see half-written data
B. A second computer to hold the shared memory for them
C. Nothing, because the kernel makes every access safe automatically
D. A copy of the data saved in a file on the disk

### 3. Messages through the kernel

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

A job dispatcher sends three separate job records, one after another, to a worker through a message queue. The worker receives them one at a time.

What does a message queue keep that a plain stream of bytes does not?

A. The messages are joined into one long continuous piece
B. Each message stays a separate unit with its own boundaries
C. The messages are copied onto the disk as files
D. The messages are deleted from memory after they are sent

### 4. Connecting two commands

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Pipes

A user types `ls | wc -l` in a shell. The output of `ls` is passed straight into `wc`, which counts the lines.

What does the `|` symbol create between the two commands?

A. A pipe, a one-way channel carrying bytes from `ls` to `wc`
B. A shared screen that both of the commands print to
C. A two-way phone line between two separate computers
D. A file on the disk that both commands open and edit

### 5. When does the reader see the end?

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Pipe end of file

A parent writes some text into a pipe and closes its write end. A child process reads from the pipe, but the child also kept its own copy of the write end open.

What does the child's `read` do once all the text has been read?

A. It returns an error at once, without waiting
B. It waits for ever; a write end is still open
C. It reads the same text over again from the start
D. It returns 0 to report the end of the data

### 6. Pressing Ctrl+C

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signals

A user presses Ctrl+C while a program is running in the terminal. The program stops. A signal called `SIGINT` was sent to it.

What is a signal such as `SIGINT`, and what does it carry to the program?

A. A special kind of program that is stored on the disk
B. A large file that is copied between processes
C. A physical cable that joins two computers together
D. A short message telling a process something happened

### 7. Five signals, one run

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signal coalescing

A program blocks `SIGUSR1`, and then receives `SIGUSR1` five times. Afterwards it unblocks the signal. Standard signals are not queued.

How many times does its handler run?

A. Five times
B. Twice
C. Once
D. Never

### 8. Talking across the network

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Sockets

A mobile app on a phone needs to send a request to a server that runs on another machine in a data centre.

Which IPC mechanism is designed for a phone app talking to a server on another machine?

A. A pipe, which connects two commands in a shell
B. Shared memory, which maps the same pages into two processes
C. A signal, which carries only a number
D. A network socket, which connects processes on different machines

### 9. Two sends, one receive

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Stream sockets

A TCP client sends the word `first` and then the word `second`, in two separate sends. The server makes a single receive call with a large buffer and gets `firstsecond`.

Why did the two words arrive together?

A. TCP always refuses to send two messages separately
B. The network lost the gap between the words
C. TCP is a stream of bytes and keeps no message boundaries
D. The server joined the two words together by mistake

### 10. Which tool for which job

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Mechanism selection

A deployment engineer matches three needs to three mechanisms.

| Need | Requirement |
|---|---|
| N1 | Tell a running daemon to reload its configuration |
| N2 | Let several workers read one big table without copying it |
| N3 | Send data between two commands in a shell |

The mechanisms are shared memory, a pipe and a signal.

Which mechanism should each of the three needs use?

A. N1 signal, N2 shared memory, N3 pipe
B. N1 pipe, N2 signal, N3 shared memory
C. N1 shared memory, N2 pipe, N3 signal
D. N1 signal, N2 pipe, N3 shared memory

---

## Instructor Key

### 1. C

The OS gives every process its own address space as a wall for safety. To cooperate, processes use inter-process communication such as pipes, shared memory, messages, signals or sockets. Option B is not the reason. Option A is untrue, and Option D is untrue.

### 2. A

Shared memory is fast because nothing is copied, but the kernel does not control who writes when. Programs must coordinate, for example with a semaphore. Option D would be extra work that is not needed. Option B is not required, and Option C is untrue.

### 3. B

A message queue delivers whole messages, so the receiver can tell where one ends and the next begins. A byte stream gives no such boundaries. Option A is the stream behaviour. Option D would lose the data, and Option C is not what a queue does.

### 4. A

The shell creates a pipe between the two processes. Bytes written by `ls` can be read by `wc`, in one direction only. Option D would need a file. Option B confuses output with the screen, and Option C describes a network.

### 5. B

The reader sees the end of the data only when every copy of the write end is closed. The child's own copy keeps the pipe open, so its read waits for data that only the child itself could write. Option D would need all copies closed. Option A is not what a read does here, and Option C would repeat data.

### 6. D

A signal is a numbered notification. It carries no data except its number. Programs can accept the default action, ignore it or catch it with a handler. Option B describes a file. Option A describes a program, and Option C describes hardware.

### 7. C

The kernel remembers a pending signal with a single bit, so repeats of the same signal merge into one. The handler therefore runs once. Signals tell a process that something happened, and not how many times. Option A counts every arrival. Option D assumes the signals are lost, and Option B has no basis.

### 8. D

A network socket is bound to an address and a port, so two processes can communicate even when they run on different machines. The other mechanisms work only on one host. Option A is local only. Option B needs the same memory, and Option C carries no data.

### 9. C

A TCP socket guarantees that all bytes arrive in order, but it says nothing about how sends line up with receives. The application must mark its own message boundaries. Option D blames the server. Option B blames the network, and Option A is untrue.

### 10. A

A reload request is a notification with no data, which suits a signal. A large table read by many workers is the case for shared memory, because nothing is copied. A stream from one command to another is a pipe. The other options mix them.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1, 3 |
| Shared memory | 2 |
| Pipes | 4 |
| Pipe end of file | 5 |
| Signals | 6 |
| Signal coalescing | 7 |
| Sockets | 8 |
| Stream sockets | 9 |
| Mechanism selection | 10 |

## Unit 6 Topic Coverage

| Unit 6 topic | Questions |
|---|---|
| 1 Why Processes Communicate | 1 |
| 2 Shared Memory | 2 |
| 3 Message Passing | 3 |
| 4 Pipes and FIFOs | 4, 5 |
| 5 Signals | 6, 7 |
| 6 Sockets for Process Communication | 8, 9 |
| 7 Choosing an IPC Mechanism | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 7 questions
- Intermediate: 3 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
