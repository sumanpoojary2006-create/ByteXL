# Operating Systems 6: Inter-Process Communication — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Inter-Process Communication
- **Chapter:** Unit 6
- **Scope:** All 7 Unit 6 topics (Why Processes Communicate; Shared Memory; Message Passing; Pipes and FIFOs; Signals; Sockets for Process Communication; Choosing an IPC Mechanism)
- **Taxonomy:** Subject `tactical`, topics `processes-and-scheduling` (subtopic `inter-process-communication`) and `inter-process-communication` (subtopics `message-passing`, `producer-consumer-problem`, `semaphores`) from the existing ByteXL slug list; no dedicated slugs exist yet for pipes, signals or sockets, so those questions use `inter-process-communication`
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable systems situation and states what each trace row, register, address or counter represents. Tracing and computation questions give the starting state, the rule being applied and every step in time order.
- **Evidence rule:** Readers never need to invent an unstated buffer size, capacity, rate, address, byte count or copy cost. Everything needed to answer is on the page.
- **Scope guard:** Unit 6 material only. CPU scheduling, mutual-exclusion algorithms, deadlock and memory management are excluded; semaphores appear only as the coordination tool for shared memory; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 7 Unit 6 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Four channels, three families

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Mechanism classification

A smart-warehouse controller uses four ways for its processes to communicate. In the shared-memory model, processes read and write one region of memory. In the message-passing model, the kernel carries the data between them. A signal carries a notification and no data beyond its number.

| # | Mechanism |
|---:|---|
| M1 | A pipe between the barcode reader and the stock updater |
| M2 | A mapped region that the picking planner and the route planner both read and write |
| M3 | `SIGUSR1` sent to the labelling daemon |
| M4 | A queue of discrete job records between the dispatcher and a worker |

How should each of the four mechanisms be classified: shared memory, message passing or notification only?

A. M1 message passing, M2 shared memory, M3 notification only, M4 message passing
B. M1 shared memory, M2 message passing, M3 notification only, M4 shared memory
C. M1 notification only, M2 shared memory, M3 message passing, M4 message passing
D. M1 message passing, M2 shared memory, M3 message passing, M4 notification only

### 2. Six readings into four slots

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** producer-consumer-problem
**Is Curriculum Based:** Yes
**Assessment type:** Uncoordinated buffer tracing

A sensor logger and an analyser share a ring of 4 slots in shared memory, numbered 0 to 3. The logger writes each reading into the next slot, wrapping from slot 3 to slot 0. There is no semaphore, no counter and no check that a slot has been read.

The logger writes readings 1 to 6 in order, before the analyser starts. The analyser then reads slots 0 to 3 in order.

| Step | Logger writes | Into slot |
|---:|---|---:|
| 1 | Reading 1 | 0 |
| 2 | Reading 2 | 1 |
| 3 | Reading 3 | 2 |
| 4 | Reading 4 | 3 |
| 5 | Reading 5 | 0 |
| 6 | Reading 6 | 1 |

Which readings does the analyser read, in order?

A. 5, 6, 1, 2
B. 5, 6, 3, 4
C. 1, 2, 3, 4
D. 3, 4, 5, 6

### 3. Five messages, one slow receiver

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Blocking and buffering analysis

A payment-notification service sends 5 messages in quick succession. The receiver starts 1 second later and reads everything it is able to. Three designs are compared.

| Design | Send | Queue capacity | Sender checks the result? |
|---|---|---:|---|
| D1 | Non-blocking | 2 | No |
| D2 | Blocking | 2 | Not needed |
| D3 | Blocking | 0 | Not needed |

A non-blocking send to a full queue fails immediately. A blocking send waits until the message is accepted. With zero capacity, a send is accepted only when the receiver takes the message.

How many of the 5 messages does the receiver eventually get under each design?

A. D1 gets 5; D2 gets 2; D3 gets 0
B. D1 gets 2 and loses 3; D2 gets 2 and loses 3; D3 gets 5
C. D1 gets 2 and loses 3 without any notice; D2 gets 5; D3 gets 5
D. D1 gets 5; D2 gets 5; D3 gets 5

### 4. The reader that waits for itself

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** End-of-file reasoning

A log forwarder creates a pipe and forks. The parent writes the log lines and the child reads them until it sees end of file. The end of file arrives only when no copy of the write end is open anywhere. The child never closes its inherited copy of the write end.

| Step | Event | Copies of the write end open |
|---:|---|---:|
| 1 | The parent calls `pipe` | 1 |
| 2 | The parent calls `fork` | 2 |
| 3 | The parent closes the read end | 2 |
| 4 | The parent writes the lines and closes its write end | ? |

After step 4, how many copies of the write end are open, and what does the child's `read` do once it has taken all the data?

A. One, the child's own; its read blocks forever
B. Two; its read blocks until the parent exits
C. None; its read returns 0 to report end of file
D. One, the child's own; its read returns -1 with a broken-pipe error

### 5. Four children, one notification

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signal-coalescing analysis

A render-farm manager forks four workers. All four exit at the same instant. Standard signals are not queued, so the kernel records a single pending `SIGCHLD` bit and the handler runs once. Two versions of the handler are compared.

| Version | Handler body |
|---|---|
| V1 | Calls `waitpid` once, then returns |
| V2 | Calls `waitpid` with `WNOHANG` in a loop until it returns 0 |

Each `waitpid` collects one finished child.

How many zombies remain after the handler has run under each version?

A. V1 leaves none; V2 leaves none
B. V1 leaves 4 zombies; V2 leaves none
C. V1 leaves 3 zombies; V2 leaves 3 zombies
D. V1 leaves 3 zombies; V2 leaves none

### 6. Sixty bytes, two ways

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Stream-versus-datagram analysis

An IoT telemetry hub receives three messages from a sensor gateway, of 10, 20 and 30 bytes. All 60 bytes have arrived before the hub makes its first call. The hub calls `recv` with a 40-byte buffer until there is nothing left.

A TCP socket carries a stream of bytes with no boundaries. A datagram socket delivers each send as a separate unit.

What do the successive `recv` calls return over TCP and over a datagram socket?

A. TCP: 40 then 20; datagram: 10, 20, 30
B. TCP: 40 then 20; datagram: 40 then 20
C. TCP: 10, 20, 30; datagram: 10, 20, 30
D. TCP: 10, 20, 30; datagram: 40 then 20

### 7. Five jobs, five mechanisms

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Mechanism selection

A deployment engineer assigns one mechanism to each of five needs.

| Need | Requirement |
|---|---|
| N1 | Stream one command's output into the next command on the same host |
| N2 | Tell a running daemon to re-read its configuration |
| N3 | Let eight workers read one 2 GB lookup table without copying it |
| N4 | Send job records with priorities between two programs on one host |
| N5 | Talk to a service running on another machine |

The five mechanisms are a pipe, a signal, shared memory, a message queue and a network socket.

Which mechanism should each of the five needs use?

A. N1 pipe, N2 message queue, N3 signal, N4 network socket, N5 shared memory
B. N1 signal, N2 pipe, N3 message queue, N4 shared memory, N5 network socket
C. N1 pipe, N2 signal, N3 shared memory, N4 message queue, N5 network socket
D. N1 shared memory, N2 signal, N3 pipe, N4 network socket, N5 message queue

### 8. Hundred megabytes a second

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Copy-cost computation

A video-surveillance recorder moves 100 MB per second of camera frames between two processes on one host. A pipe and a Unix domain socket each copy every byte twice, once from the sender into the kernel and once from the kernel into the receiver, at 5 GB/s per copy. Shared memory maps the same pages into both processes and copies nothing.

| Mechanism | Copies per byte |
|---|---:|
| Pipe | 2 |
| Unix domain socket | 2 |
| Shared memory | 0 |

What share of one CPU does the copying use under each mechanism?

A. Pipe 4%, Unix domain socket 8%, shared memory 0%
B. Pipe 2%, Unix domain socket 2%, shared memory 0%
C. Pipe 4%, Unix domain socket 0%, shared memory 0%
D. Pipe 4%, Unix domain socket 4%, shared memory 0%

### 9. Three writers on one pipe

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Atomic-write analysis

Three producers write to the same pipe at once. A write of up to `PIPE_BUF` bytes, which is 4,096 on Linux, is never interleaved with another process's writes. Larger writes may be split and mixed with other writers' data. Later, the last reader closes the pipe and a producer writes again.

| Writer | Write size |
|---|---:|
| W1 | 100 bytes |
| W2 | 4,096 bytes |
| W3 | 5,000 bytes |

Which writes are guaranteed to arrive whole, and what happens to the producer that writes after the last reader has closed?

A. All three are guaranteed whole; the later write raises `SIGPIPE`
B. W1 and W2 are guaranteed whole; the later write raises `SIGPIPE`
C. W1 and W2 are guaranteed whole; the later write silently succeeds and the data is dropped
D. W1 only is guaranteed whole; the later write raises `SIGPIPE`

### 10. What a handler may call

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Handler-safety analysis

A transaction server's main code can be interrupted at any instruction, including inside `printf` or `malloc`, which keep internal structures that are briefly inconsistent. Five handlers are proposed for `SIGTERM`.

| Handler | Body |
|---|---|
| H1 | Sets a `volatile sig_atomic_t` flag and returns |
| H2 | Calls `write` to print a short message to descriptor 2 |
| H3 | Calls `printf` to report the shutdown |
| H4 | Calls `malloc` to build a status record |
| H5 | Calls `_exit` |

Which handlers are safe?

A. H1 only
B. H1, H4 and H5
C. H1, H2 and H5
D. H1, H2, H3 and H5

---

## Instructor Key

### 1. A

A pipe and a queue both hand data to the kernel, which delivers it, so they are message passing. A mapped region that two processes read and write directly is the shared-memory model. A signal tells the target that something happened and carries nothing else. Option B puts the kernel-carried channels in shared memory and reverses the model of the mapped region. Option D treats a signal as a data-carrying message and a queue as a notification. Option C calls a pipe a notification and a signal a message.

### 2. B

Readings 5 and 6 overwrite readings 1 and 2, which nobody has read. The analyser then reads slot 0 (reading 5), slot 1 (reading 6), slot 2 (reading 3) and slot 3 (reading 4). The kernel sets up the region but does nothing to stop a full ring being overwritten, and no error is reported anywhere. Option C assumes the first four readings are preserved. Option D takes the newest four in arrival order, which a ring without an out pointer cannot deliver. Option A pairs the new readings with the old ones as if the overwritten slots had not been reused.

### 3. C

In D1 the first two messages fit, and the last three sends fail on a full queue. The sender ignores the results, so they vanish without a trace. In D2 the sender simply waits at the third send until the receiver drains the queue, so nothing is lost. In D3 the sender waits for the receiver at the first send, which is the rendezvous, and again loses nothing. Option A reverses the effects of blocking and non-blocking. Option B makes a blocking sender drop messages. Option D forgets that D1 can lose messages.

### 4. A

The parent's close removes one copy, but the child still holds its own, so the count is 1 and not 0. The reader is then waiting for data that only it could write, and the kernel never reports end of file. The fix is for the child to close the unused write end before it reads. Option C assumes the parent's close is enough. Option D confuses the writer's error, which needs the read end closed, with the reader's. Option B miscounts the copies.

### 5. D

Four exits produce one pending bit, so one handler run. V1 collects one child in that run and leaves three zombies, since no further signal will arrive to wake it. V2 loops until there is nothing left to collect, so it clears all four. Signals tell a process that something happened at least once and cannot be used to count events. Option A assumes each exit gets its own delivery. Option B forgets that the handler collects one child. Option C gives V2 the same flaw, which the loop is designed to remove.

### 6. A

A stream has no message boundaries, so the first call fills the buffer with 40 bytes and the second returns the remaining 20. A datagram socket keeps each send separate, and each of the three fits in the buffer, so the calls return 10, 20 and 30. A program that needs messages over TCP must mark them itself. Option D swaps the two protocols. Option B gives datagrams the stream's behaviour. Option C gives TCP boundaries it never promised.

### 7. C

A pipe is the one-way byte stream a shell builds between commands. A reload request is a notification with no data, which is what a signal is for. A large table read by many workers is the case for shared memory, because nothing is copied. Records with priorities fit a message queue, and a different machine needs a network socket, the only mechanism that crosses hosts. Option B swaps the notification and the stream and the two data cases. Option A puts shared memory on the cross-machine need and a signal on the table. Option D puts shared memory on the stream and a message queue on the cross-machine need.

### 8. D

Each second moves 100 MB, and two copies of 100 MB at 5 GB/s take 2 × 20 ms = 40 ms, which is 4% of a CPU. A Unix domain socket copies the same way, so it costs the same. Shared memory copies nothing, though it needs its own coordination. Option B counts one copy. Option C assumes a socket is free of copying, and Option A doubles the socket's cost for no reason that the figures support.

### 9. B

The limit is inclusive: W1 and W2 are no more than 4,096 bytes, so they are atomic, while W3 is larger and may be interleaved. A write to a pipe with no reader gets `SIGPIPE`, whose default action ends the writer. Option A extends atomicity to W3. Option D stops it one size too early. Option C invents a silent drop, though a writer with no reader is always told.

### 10. C

A handler should only set a flag or call functions that are safe in a handler, a short list that includes `write` and `_exit`. `printf` and `malloc` hold buffers and free lists in a half-updated state, so re-entering them from a handler that interrupted the same function corrupts them or waits on a lock held by the interrupted code. Option D trusts `printf`. Option A is too strict, since `write` and `_exit` are on the safe list. Option B trusts `malloc`.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Mechanism classification | 1 |
| Uncoordinated buffer tracing | 2 |
| Blocking and buffering analysis | 3 |
| End-of-file reasoning | 4 |
| Signal-coalescing analysis | 5 |
| Stream-versus-datagram analysis | 6 |
| Mechanism selection | 7 |
| Copy-cost computation | 8 |
| Atomic-write analysis | 9 |
| Handler-safety analysis | 10 |

## Unit 6 Topic Coverage

| Unit 6 topic | Questions |
|---|---|
| 1 Why Processes Communicate | 1, 10 |
| 2 Shared Memory | 2 |
| 3 Message Passing | 3 |
| 4 Pipes and FIFOs | 4, 8, 9 |
| 5 Signals | 5, 10 |
| 6 Sockets for Process Communication | 6 |
| 7 Choosing an IPC Mechanism | 7, 8 |

## Difficulty and Answer-Key Balance

- Foundational: 1 questions
- Intermediate: 5 questions
- Advanced: 4 questions
- Correct option A: 3 questions (1, 4, 6)
- Correct option B: 2 questions (2, 9)
- Correct option C: 3 questions (3, 7, 10)
- Correct option D: 2 questions (5, 8)
- Longest consecutive run of one correct letter: 1
