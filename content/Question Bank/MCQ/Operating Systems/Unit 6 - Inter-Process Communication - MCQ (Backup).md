# Operating Systems 6: Inter-Process Communication — 20 Easy MCQs (Backup, Easy)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 7 Unit 6 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. The wall between programs

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

An operating system gives each running program its own private memory. A developer finds this inconvenient when two programs need to exchange data.

Why does the operating system build this wall around each process?

A. To make the programs use more memory than they need
B. To stop programs from ever running at the same time
C. To protect programs from each other's mistakes
D. To make the CPU run each program a lot more slowly

### 2. Sharing or sending

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Two models

There are two basic ways for processes to communicate. In one, the processes read and write a region of memory that they both can see. In the other, a process hands data to the kernel, which delivers it to the receiver.

Which name belongs to each of the two communication models described?

A. Shared memory, and message passing
B. Signals only, and message passing only
C. Pipes only, and shared memory only
D. Message passing, and shared memory

### 3. Same machine or different machines?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Local versus remote

A company has a web server on one machine and a database server on another machine. The two programs must exchange data.

Which mechanism can the web server and the database server on different machines use?

A. A signal, because signals carry data between machines
B. A network socket, because it works across machines
C. A pipe, because pipes work across any network
D. Shared memory, because memory can be shared across machines

### 4. The copy that never happens

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Copy-count comparison

A medical-imaging program sends a 10 MB scan to a viewer on the same machine. With message passing, the kernel copies the data in and then out, which is two copies. With shared memory, the scan is written once into a region that the viewer reads directly.

How many bytes does the kernel copy for one scan in each approach?

A. Message passing: 20 MB. Shared memory: 0 MB
B. Message passing: 10 MB. Shared memory: 0 MB
C. Message passing: 0 MB. Shared memory: 20 MB
D. Message passing: 20 MB. Shared memory: 10 MB

### 5. Reading a half-written record

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Coordination

A price publisher writes a new record into shared memory while a reader program reads it. The reader sometimes sees part of the new record and part of the old one.

What is the usual fix to stop the reader from seeing a half-written record?

A. Move the record out of memory onto the disk
B. Make the record smaller so it cannot be split
C. Run the writer and reader on different computers
D. Use a semaphore so the reader waits for the writer

### 6. Sharing with a child

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Shared memory setup

A parent creates a shared memory region before it calls `fork`. After the fork, the child process can use the same region.

Why does the child see the same memory?

A. The child inherits the mapping of the shared region from its parent
B. The kernel makes a private copy for the child
C. The child reads the memory of the parent by guessing addresses
D. The shared region is on the disk

### 7. When the receiver is not ready

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Blocking receive

A worker program calls a blocking receive on a message queue. There are no messages in the queue yet.

What does the worker do when it calls a blocking receive on an empty queue?

A. It sends a message to itself
B. It receives an empty message immediately
C. It ends with an error at once
D. It waits until a message arrives

### 8. A full queue

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Non-blocking send

A message queue holds at most 2 messages. A sender uses a non-blocking send and sends three messages without waiting. The receiver has not read anything.

What happens to the third send?

A. It blocks until the receiver reads a message
B. It deletes the first message to make room for it
C. It fails; the sender must check and retry later
D. It succeeds, and the queue grows to hold three

### 9. Urgent messages first

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Priority queue

A hospital alert queue delivers the highest priority first, and messages of equal priority in the order they were sent. A higher number means a higher priority. Three messages are sent: m1 with priority 1, m2 with priority 5, and m3 with priority 3.

In what order does the receiver get them?

A. m3, m2, m1
B. m1, m2, m3
C. m1, m3, m2
D. m2, m3, m1

### 10. Which way does the pipe go?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Pipes

A shell runs `cat notes.txt | sort`. The `cat` command writes into a pipe and `sort` reads from it.

In which direction does data flow through the pipe?

A. Data flows both ways at the same time
B. Data flows one way, from `cat` to `sort`
C. Data is stored permanently in the pipe
D. Data flows from `sort` to `cat`

### 11. A pipe with a name

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** FIFOs

Two unrelated programs, started separately, need a one-way byte channel on the same machine. An ordinary pipe is not possible because the programs share no parent.

Which mechanism fits two unrelated programs that need a one-way byte channel?

A. A named pipe, also called a FIFO file
B. A shared screen shown to both programs
C. An unnamed pipe created in one program
D. A signal that is sent using its number

### 12. Reading an empty pipe

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Pipe behaviour

A reader calls `read` on a pipe that is empty, while a writer process still has the pipe open and has not written anything.

What does the reader do when it reads an empty pipe that a writer still has open?

A. It returns at once with an error message
B. It waits until data comes or the writer quits
C. It ends the writer process straight away
D. It reads nothing but zeros for ever and ever

### 13. The polite request to stop

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signals

An administrator runs `kill 2301` without any options. This sends the `SIGTERM` signal to process 2301, which has no handler for it.

What does the process do when it receives `SIGTERM`?

A. The process is paused until someone resumes it
B. Nothing happens, because `SIGTERM` is always ignored
C. It is ended, because `SIGTERM` terminates by default
D. The process restarts again from the beginning

### 14. The signal that cannot be caught

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signals

A developer tries to install a handler for `SIGKILL` so the program can clean up when it is killed. Later an administrator runs `kill -9` on it.

Can the `SIGKILL` handler be installed, and what happens to the process at `kill -9`?

A. The handler runs and the program then cleans up
B. The handler cannot be installed; the process just ends
C. The process pauses for ten seconds before ending
D. The process simply ignores the `SIGKILL` signal

### 15. Keep the handler small

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Handler safety

A signal handler can interrupt a program at any instruction, even in the middle of `printf` or `malloc`. A senior programmer recommends that the handler only sets a flag and returns.

Why is it safer for the handler to only set a flag and return?

A. The kernel refuses to run handlers that are longer than one line
B. Handlers are never allowed to return to the program
C. Flags are much faster to use than ordinary variables
D. `printf` or `malloc` may be half-updated when the handler runs

### 16. TCP or UDP?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Socket types

A chat client needs a connection that delivers every byte in order. A weather-alert broadcast only needs to send small independent messages and can tolerate occasional losses.

Which socket types fit each need?

A. Chat: TCP, a stream. Alerts: UDP, datagrams
B. Both: TCP
C. Chat: UDP, datagrams. Alerts: TCP, a stream
D. Neither: sockets cannot send text

### 17. Setting up a server

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Socket calls

A server program sets up a TCP socket step by step. The calls are `socket`, `bind`, `listen` and `accept`.

In what order must the server make these calls?

A. `accept`, `socket`, `bind`, `listen`
B. `bind`, `socket`, `listen`, `accept`
C. `socket`, `bind`, `listen`, `accept`
D. `socket`, `listen`, `bind`, `accept`

### 18. Same machine, no network needed

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Unix domain sockets

Two programs on the same machine need a two-way channel. They use a Unix domain socket, which is bound to a path in the file system and not to a network address.

Where can this channel be used, and in which directions can data flow?

A. It works across the internet, and it is two-way
B. It works only on one machine, and it is two-way
C. It works across the internet, and it is one-way
D. It works only on one machine, and it is one-way

### 19. Chaining commands

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Mechanism selection

A system administrator wants the output of one command to become the input of the next command, in a single line, on one machine.

Which IPC mechanism is the natural choice?

A. A signal
B. Shared memory with a semaphore
C. A pipe
D. A network socket to another machine

### 20. Priorities between two programs

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Requirement elimination

Two unrelated programs on one host must exchange separate messages, and some messages must be delivered ahead of others according to a priority.

Which IPC mechanism gives two unrelated programs separate messages that are delivered by priority?

A. A signal
B. A shared screen
C. A pipe
D. A message queue

---

## Instructor Key

### 1. C

Isolation keeps a buggy or hostile program from damaging another, which is why communication needs an approved channel. Option A is not a goal. Option B is untrue, since programs still run together, and Option D is not the purpose.

### 2. A

The first way is the shared-memory model. The second, where the kernel carries the data, is message passing, and pipes, queues and sockets all belong to it. Option D gives the names in reverse. Option C and Option B treat single mechanisms as models.

### 3. B

Only network sockets cross machine boundaries. Pipes, shared memory, queues and signals work within one host. Option C wrongly extends pipes. Option D would need physical memory shared across machines, and Option A wrongly gives signals a data role.

### 4. A

Two copies of 10 MB make 20 MB for message passing. Shared memory is mapped into both processes, so the kernel copies nothing. Option B counts only one copy. Option D charges shared memory for a copy it does not make, and Option C swaps the two.

### 5. D

Shared memory has no built-in waiting, so the processes add their own, such as a semaphore that the writer posts when the record is complete. Option B does not remove the problem. Option A adds delay and does not solve it, and Option C makes sharing memory impossible.

### 6. A

A shared mapping is inherited across `fork`, so both processes use the same pages. A private copy would not be shared. Option B would give separate data. Option C is not allowed, and Option D is not where the region lives.

### 7. D

A blocking receive waits until a message is available. A non-blocking receive would return at once, telling the caller that nothing is there. Option B invents an empty message. Option C is the non-blocking behaviour, and Option A has no basis.

### 8. C

A non-blocking send to a full queue fails at once and reports an error. A sender that ignores the result silently loses the message. Option D gives the queue a size it does not have. Option A describes a blocking send, and Option B loses a message without telling anyone.

### 9. D

The highest priority comes first: m2 (5), then m3 (3), then m1 (1). Option B is the order sent. Option A puts the middle priority first, and Option C is lowest priority first.

### 10. B

An ordinary pipe is a one-way channel. The writer's output becomes the reader's input, and the data is not kept after it has been read. Option A describes a two-way channel such as a socket. Option D reverses the direction, and Option C confuses a pipe with a file.

### 11. A

A FIFO appears as a name in the file system, so unrelated processes can open it. An ordinary pipe is passed only through inheritance. Option C needs a common parent. Option D carries no data, and Option B is not a channel.

### 12. B

A read on an empty pipe blocks while a writer is still around. It returns 0 for the end of the data only when all writers have closed. Option A describes a non-blocking read. Option C is not something a reader does, and Option D is untrue.

### 13. C

`SIGTERM` is the polite request to end, and with no handler its default action terminates the process. A program can catch it to clean up first. Option B is untrue. Option A describes `SIGSTOP`, and Option D is not what the signal does.

### 14. B

`SIGKILL` and `SIGSTOP` can be neither caught nor ignored, so there is always a way to stop a runaway process. Option A is untrue for `SIGKILL`. Option D would also be refused, and Option C is not a rule.

### 15. D

If the interrupted code was inside `printf` or `malloc`, a handler that calls them can corrupt their data or wait on a lock that the interrupted code holds. Setting a flag is safe, and the main code checks it later. Option C is not the reason. Option B is untrue, and Option A is untrue.

### 16. A

TCP gives a reliable ordered byte stream, which suits a chat. UDP sends independent datagrams and suits small messages that can tolerate loss. Option C swaps the types. Option B ignores that UDP suits the second need, and Option D is untrue.

### 17. C

A server creates the socket, binds it to an address, starts listening, and then accepts connections. Each step needs the one before it. The other orders put a call before the thing it depends on.

### 18. B

A Unix domain socket stays on one host and is two-way, unlike a pipe. A network socket crosses machines. Option C wrongly extends it across machines and makes it one-way. Option D gets the direction wrong, and Option A gets the range wrong.

### 19. C

A pipe is the one-way byte stream that a shell builds between commands. It is simple and needs no extra coordination. Option D is meant for other machines. Option A carries no data, and Option B adds work that is not needed.

### 20. D

A message queue keeps messages separate and can deliver them by priority, and unrelated processes can use it by name. A pipe is a byte stream with no priorities. A signal carries no data, and a shared screen is not a mechanism.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Two models | 2 |
| Local versus remote | 3 |
| Copy-count comparison | 4 |
| Coordination | 5 |
| Shared memory setup | 6 |
| Blocking receive | 7 |
| Non-blocking send | 8 |
| Priority queue | 9 |
| Pipes | 10 |
| FIFOs | 11 |
| Pipe behaviour | 12 |
| Signals | 13, 14 |
| Handler safety | 15 |
| Socket types | 16 |
| Socket calls | 17 |
| Unix domain sockets | 18 |
| Mechanism selection | 19 |
| Requirement elimination | 20 |

## Unit 6 Topic Coverage

| Unit 6 topic | Questions |
|---|---|
| 1 Why Processes Communicate | 1, 2, 3, 4 |
| 2 Shared Memory | 4, 5, 6 |
| 3 Message Passing | 7, 8, 9 |
| 4 Pipes and FIFOs | 10, 11, 12 |
| 5 Signals | 13, 14, 15 |
| 6 Sockets for Process Communication | 16, 17, 18 |
| 7 Choosing an IPC Mechanism | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 14 questions
- Intermediate: 6 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
