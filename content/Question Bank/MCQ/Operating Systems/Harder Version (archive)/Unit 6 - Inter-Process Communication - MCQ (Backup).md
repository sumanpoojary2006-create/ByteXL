# Operating Systems 6: Inter-Process Communication — 20 Higher-Order MCQs (Backup)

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
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 7 Unit 6 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Ten megabytes, five times

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Copy-count comparison

A medical-imaging pipeline passes five 10 MB scans from a capture process to a viewer on the same host. With message passing, the kernel copies each message into its own buffer and then out to the receiver. With shared memory, the capture process writes into a mapped region and the viewer reads it in place.

How many bytes does the kernel copy in total under each approach?

A. 0 MB with message passing; 100 MB with shared memory
B. 100 MB with message passing; 50 MB with shared memory
C. 100 MB with message passing; 0 MB with shared memory
D. 50 MB with message passing; 0 MB with shared memory

### 2. A service that keeps changing its number

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Naming analysis

A billing daemon is restarted three times during a night. Its process identifiers are 4410, then 4522, then 4601. Two client programs want to reach it.

| Client | How it finds the daemon |
|---|---|
| P | Reads the daemon's process id once at start-up, when it was 4410, and keeps it |
| N | Opens the named FIFO `/run/billing.fifo` each time it needs to send |

After the third restart, which client can still reach the daemon?

A. Only N, because the name stays the same while the process id changes
B. Neither, because a restart always closes every channel
C. Only P, because a process id is unique and never reused
D. Both, because the kernel redirects the old process id to the new process

### 3. Half a record at twenty-five milliseconds

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Coordination timeline

A quote publisher updates a 64-byte record in shared memory in four steps of 16 bytes each, at 10, 20, 30 and 40 ms. A reader copies the whole record at 25 ms with no coordination. In a second design the publisher posts a semaphore after the last step, and the reader waits on it before copying.

How much of the record is new in the first reader's copy, and when does the second reader get a complete record?

A. 16 bytes are new and 48 are old; the second reader gets it at 40 ms
B. 32 bytes are new and 32 are old; the second reader gets it at 40 ms
C. 32 bytes are new and 32 are old; the second reader gets it at 25 ms
D. 64 bytes are new; the second reader gets it at 25 ms

### 4. Which pairs actually share the memory

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Sharing-setup analysis

A telemetry system sets up shared memory in three ways.

| Setup | How it is made |
|---|---|
| S1 | A parent creates an anonymous shared mapping, then forks a child |
| S2 | Two unrelated daemons both attach to a named shared memory object `/feed` |
| S3 | Two unrelated daemons each create their own anonymous mapping |

Which setups give the processes the same memory?

A. S2 and S3
B. S1 only
C. S1 and S2
D. All three

### 5. Five slots, eight items, three taken

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** semaphores
**Is Curriculum Based:** Yes
**Assessment type:** Semaphore-state computation

A telemetry buffer has 5 slots. A semaphore `empty` starts at 5 and a semaphore `full` starts at 0. The producer waits on `empty` and then posts `full`. The consumer waits on `full` and then posts `empty`. The producer makes 8 items and blocks whenever `empty` is 0. The consumer takes exactly 3 items.

What are the values of `empty` and `full` once the producer has finished its 8 items and the consumer has taken 3?

A. `empty` is 5 and `full` is 0
B. `empty` is 2 and `full` is 3
C. `empty` is 3 and `full` is 5
D. `empty` is 0 and `full` is 5

### 6. A pointer that points nowhere in another process

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Address-translation reasoning

A trading engine has two processes sharing a quote cache. Process A maps the region at `0x7f0000000000` and stores a pointer `0x7f0000001000` to a node inside it. Process B maps the same region at `0x7f2000000000`.

What address must B use to reach the same node?

A. `0x7f2000000000`, its own base address
B. `0x7f0000001000`, exactly as A stored it
C. `0x7f2000001000`, its own base plus 0x1000
D. `0xfe2000001000`, the sum of both bases

### 7. The urgent alert goes first

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Priority-queue ordering

A hospital alert queue delivers the highest priority first, and equal priorities in the order they were sent. A higher number is a higher priority. Five messages are sent in this order.

| Order sent | Message | Priority |
|---:|---|---:|
| 1 | m1 | 1 |
| 2 | m2 | 5 |
| 3 | m3 | 5 |
| 4 | m4 | 3 |
| 5 | m5 | 1 |

In what order does the receiver get them?

A. m2, m3, m4, m1, m5
B. m1, m2, m3, m4, m5
C. m3, m2, m4, m5, m1
D. m2, m3, m4, m5, m1

### 8. Polling every ten milliseconds

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Polling-cost computation

A smart-meter collector uses a non-blocking receive in a loop that polls at 0, 10, 20 ms and so on. A message arrives at 95 ms. A second design uses a blocking receive, which sleeps until a message is available.

How many polls return empty before the message is picked up, and how long does the message wait, in the polling design and in the blocking design?

A. Polling: 10 empty polls and a 5 ms wait; blocking: 10 wake-ups and a 5 ms wait
B. Polling: 10 empty polls and a 10 ms wait; blocking: none and no wait
C. Polling: 9 empty polls and a 5 ms wait; blocking: none and no wait
D. Polling: 10 empty polls and a 5 ms wait; blocking: none and no wait

### 9. What the sender has done by 290 milliseconds

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Capacity analysis

An order feed sends one message every 50 ms starting at t = 0, using a blocking send. The receiver starts at t = 300 ms. Three channel designs are compared.

| Design | Capacity |
|---|---|
| X | 0 messages |
| Y | 4 messages |
| Z | Unbounded |

How many sends have completed under each design by t = 290 ms?

A. X 0, Y 4, Z 6
B. X 0, Y 4, Z 7
C. X 1, Y 4, Z 6
D. X 0, Y 5, Z 6

### 10. A three-stage pipeline

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Descriptor counting

A log processor runs `tail | grep | wc`. The shell creates the pipes, starts the three commands and must close every descriptor it holds that the commands do not need, or the last stage never sees end of file.

How many pipes does the shell create, and how many descriptors does it hold open for them before it closes anything?

A. Two pipes and two descriptors, the read ends only
B. Two pipes and four descriptors, which the commands close for it
C. Two pipes and four descriptors, all of which the shell must close
D. Three pipes and six descriptors, all of which the shell must close

### 11. When the pipe finally fills

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Flow-control computation

A video-upload service writes to a pipe that holds 64,000 bytes. The writer produces 150,000 bytes per second and the reader consumes 100,000 bytes per second. The pipe is empty at t = 0, and both run at once.

When does the writer first block, and at what rate does it run from then on?

A. At 0.64 s, and then at 50,000 bytes per second
B. At 0.43 s, and then at 100,000 bytes per second
C. At 1.28 s, and then at 150,000 bytes per second
D. At 1.28 s, and then at 100,000 bytes per second

### 12. Two ends that wait for each other

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** FIFO timeline

A print-job spooler uses a named FIFO. Opening it for reading blocks until a writer has opened it, and a read blocks until data is written.

| Time | Event |
|---:|---|
| 2 s | The reader process calls `open` for reading |
| 5 s | The writer process calls `open` for writing |
| 6 s | The writer writes a job |

When does the reader's `open` return, and when does its first `read` return?

A. `open` returns at 2 s and `read` returns at 2 s with no data
B. `open` returns at 5 s and `read` returns at 6 s
C. `open` returns at 2 s and `read` returns at 6 s
D. `open` returns at 5 s and `read` returns at 5 s

### 13. Five signals, two handlers

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signal-coalescing count

A container orchestrator blocks `SIGUSR1` and `SIGUSR2`, then receives `SIGUSR1` three times and `SIGUSR2` twice before unblocking both. Each signal has its own handler. Standard signals are not queued.

How many times does each handler run after the signals are unblocked?

A. `SIGUSR1`'s handler runs once and `SIGUSR2`'s runs once
B. `SIGUSR1`'s handler runs once and `SIGUSR2`'s runs twice
C. `SIGUSR1`'s handler runs three times and `SIGUSR2`'s runs twice
D. Each handler runs three times, because the kernel replays all five

### 14. Which handlers can be installed

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Uncatchable-signal analysis

A program tries to install a handler for each of five signals.

| Signal | Handler requested |
|---|---|
| `SIGINT` | Yes |
| `SIGTERM` | Yes |
| `SIGKILL` | Yes |
| `SIGSTOP` | Yes |
| `SIGUSR1` | Yes |

Later an administrator runs `kill -9` on the process.

Which installs succeed, and what happens at `kill -9`?

A. Only `SIGUSR1` succeeds; the process ends without running any handler
B. `SIGINT`, `SIGTERM` and `SIGUSR1` succeed; the process ends only after its `SIGTERM` handler finishes
C. All five succeed; the `SIGKILL` handler runs and then the process ends
D. `SIGINT`, `SIGTERM` and `SIGUSR1` succeed; the process ends without running any handler

### 15. A decision that survives exec

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Signal-disposition inheritance

A batch-job runner sets `SIGINT` to be ignored and installs a handler function for `SIGTERM`, and then calls `exec` to start a reporting program. The reporting program does not change either setting. A user presses Ctrl+C, which sends `SIGINT`, and an administrator runs `kill` with no options, which sends `SIGTERM`.

What happens to the reporting program?

A. Ctrl+C ends the program, and `kill` is ignored
B. Ctrl+C is ignored, and `kill` ends the program
C. Both are ignored
D. Both Ctrl+C and `kill` end the program

### 16. A thousand bytes in pieces

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Partial-send analysis

A trading gateway calls `send` to transmit 1,000 bytes. Because of buffer space, each call accepts at most 300 bytes and returns the number it accepted. The code checks only for an error return.

How many calls are needed to send everything, and what happens if the code makes just one call?

A. Four calls; one call would fail with an error
B. Three calls; one call would leave 100 bytes unsent with no error reported
C. Ten calls; one call would leave 700 bytes unsent with no error reported
D. Four calls; one call would leave 700 bytes unsent with no error reported

### 17. Reading a length-prefixed stream

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Framing analysis

A trading gateway frames each message on a TCP stream with a 4-byte length followed by the text. The stream carries `[5]hello` then `[3]abc`, where each bracketed number is a 4-byte length. A receiver makes two `recv` calls that return 6 bytes and then 6 bytes.

| Part | Bytes |
|---|---:|
| First length | 4 |
| `hello` | 5 |
| Second length | 4 |
| `abc` | 3 |

What does the receiver hold after the two calls?

A. No complete message, because each `recv` returned only 6 bytes
B. One complete message, `hello`, and the first 3 bytes of the next length
C. Two complete messages, `hello` and `abc`
D. One complete message, `hello`, and nothing else

### 18. The order of a server's calls

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Sequence reconstruction

A chat server and its client set up a TCP connection. The steps are labelled but listed in no order.

| Label | Step |
|---|---|
| P | The server calls `bind` |
| Q | The server calls `listen` |
| R | The server calls `accept` |
| S | The server calls `socket` |
| T | The client calls `connect` |
| U | The client calls `socket` |

In what order must the server make its calls, and where does the client's `connect` fall?

A. Server: S, Q, P, R; the client's `connect` T comes before the server's `bind`
B. Server: S, P, R, Q; the client's `connect` T comes after the server's `accept` returns
C. Server: S, P, Q, R; client's U first, and T before the server's `accept` returns
D. Server: P, S, Q, R; the client's `connect` T comes before the server's `listen`

### 19. One mechanism for four conditions

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** message-passing
**Is Curriculum Based:** Yes
**Assessment type:** Requirement elimination

A hospital integration team needs a channel with four properties. The two programs are unrelated and run on one host. Each must be able to send and to receive. The data are discrete messages. Some messages must be delivered ahead of others according to a priority.

Which single mechanism meets all four?

A. A pipe
B. A message queue
C. Shared memory
D. A signal

### 20. Thirty frames a second

**Difficulty:** Advanced

**Subject:** Operating Systems
**Topic:** Inter-Process Communication
**Subtopic:** inter-process-communication
**Is Curriculum Based:** Yes
**Assessment type:** Combined-mechanism computation

A video analytics pipeline moves 8 MB frames at 30 frames per second between two processes on one host. A pipe copies each byte twice. A design that combines shared memory with a notification keeps frames in a mapped region and sends one signal or semaphore post per frame.

How many bytes per second does each design copy, and how many notifications per second does the combined design send?

A. Pipe: 480 MB per second copied; combined design: 0 bytes copied and 30 notifications
B. Pipe: 480 MB per second copied; combined design: 240 MB copied and 30 notifications
C. Pipe: 240 MB per second copied; combined design: 0 bytes copied and 30 notifications
D. Pipe: 480 MB per second copied; combined design: 0 bytes copied and 240 notifications

---

## Instructor Key

### 1. C

Each message is copied twice, in and out, so 5 × 10 MB × 2 = 100 MB. Shared memory has no kernel copy, because both processes see the same pages, although the processes must coordinate. Option D counts only one copy per message. Option B charges shared memory for a copy it does not make. Option A swaps the two approaches.

### 2. A

A process identifier belongs to one run of a program, so P's saved 4410 now points at nothing, or at an unrelated process. A name in the file system outlives the processes that use it, so N finds the new daemon through the same path. Option C assumes identifiers are never reused. Option D invents a redirect that the kernel does not offer, and Option B ignores that a named object persists across restarts.

### 3. B

By 25 ms two steps are done, at 10 and 20, so 32 bytes are new and 32 are old, a torn record. The semaphore is posted only after the fourth step at 40 ms, so the waiting reader sees a whole record from then on. The kernel does nothing to prevent the torn read. Option D assumes the record is written atomically. Option C keeps the torn copy and removes the wait. Option A counts only one step.

### 4. C

A mapping made before `fork` is inherited, so parent and child see the same pages. A named object lets unrelated processes find the same region by name. An anonymous mapping created separately by two unrelated processes has no name to meet at, so each gets private memory. Option B forgets that a name allows unrelated processes to share. Option A credits separate anonymous mappings, and Option D does the same.

### 5. D

The buffer holds the items made but not taken, which is 8 − 3 = 5, so `full` is 5 and the 5 slots leave `empty` at 0. The two semaphores always add up to the number of slots. Option B describes a buffer holding only 3 items. Option A is the starting state. Option C sums to 8 and breaks the invariant.

### 6. C

The two processes may map the region at different addresses, so a raw pointer is meaningful only in the process that wrote it. Storing the offset from the start of the region, 0x1000 here, lets each process add its own base. Option B uses A's address, which in B refers to something else or to nothing. Option A points at the start of the region, and Option D adds two bases together.

### 7. A

The two priority-5 messages come first, in the order sent: m2, then m3. Priority 3 is next, which is m4. The two priority-1 messages come last, in send order: m1, then m5. Option B is arrival order. Option C reverses the equal-priority pairs. Option D sends m5 ahead of m1 though they share a priority.

### 8. D

The polls at 0 to 90 ms, ten of them, find nothing. The poll at 100 ms finds the message, which has waited 5 ms. A blocking receive sleeps and is woken when the message arrives, so it spends no empty polls and adds no wait. Option C undercounts the empty polls. Option B makes the wait a full period. Option A gives the blocking receive the cost of polling.

### 9. A

With zero capacity a send completes only when the receiver takes the message, so nothing completes before 300 ms. With capacity 4, the sends at 0, 50, 100 and 150 ms complete, and the fifth, at 200 ms, blocks. With unbounded capacity every send completes immediately, and those at 0, 50, 100, 150, 200 and 250 ms make six. Option C lets a rendezvous finish before its receiver exists. Option D counts the fifth send into a full buffer. Option B counts a send at 300 ms.

### 10. C

Three commands in a line need one pipe between each neighbouring pair, which is two pipes. Each pipe has two ends, so the shell holds four descriptors, and its own copies must all be closed once the children have their ends. Option D counts a pipe per command. Option A forgets the write ends, and Option B assumes the children close descriptors that belong to the shell.

### 11. D

The pipe fills at the difference between the rates, 150,000 − 100,000 = 50,000 bytes per second, so 64,000 / 50,000 = 1.28 s. After that the writer can only add as fast as the reader empties, which is 100,000 bytes per second. The pipe slows the fast writer without any code arranging it. Option B ignores that the reader is draining the pipe. Option C lets the writer keep its own rate. Option A halves the time and gives the writer the difference.

### 12. B

The reader's open waits for a writer, so it returns at 5 s when the writer opens its end. The read then waits for data, which arrives at 6 s. A FIFO gives the two processes a rendezvous at the open as well as at the read. Option C lets the open return with nobody on the other end. Option D lets the read finish before there is data. Option A lets both return at once.

### 13. A

The kernel records one pending bit per signal number, so repeated arrivals of the same signal while it is pending merge into one. Each of the two signals is therefore delivered once. Signals tell a process that something happened and not how many times. Option C counts every arrival. Option D replays arrivals that were never recorded, and Option B merges one signal and not the other.

### 14. D

`SIGKILL` and `SIGSTOP` can be neither caught nor ignored, so installing handlers for them is refused and the other three succeed. `kill -9` is delivered with no chance for the program to react, which is why it always works. Option C lets a handler be installed for `SIGKILL`. Option B routes `kill -9` through the polite termination path. Option A refuses handlers that are allowed.

### 15. B

An ignore setting survives `exec`, so the program inherits the decision to ignore `SIGINT`. A handler is an address in the old program's code, which no longer exists, so `SIGTERM` reverts to its default action, which is to terminate. Option D forgets the inherited ignore. Option C lets the handler survive as well. Option A reverses the two inheritance rules.

### 16. D

The calls accept 300, 300, 300 and 100 bytes, which is four calls. A single call returns 300 and is not an error, so a program that only checks for errors never notices that 700 bytes were not sent. Every send has to loop until nothing is left. Option B undercounts the calls. Option A expects a failure that does not happen, and Option C overcounts.

### 17. B

Twelve bytes have arrived. The first message occupies bytes 1 to 9, so it is complete. Bytes 10 to 12 are the first three bytes of the next 4-byte length, which is not yet readable. TCP does not align receives with sends, so the application must keep partial data until the length is whole. Option C assumes the whole stream has arrived. Option D discards the partial header, and Option A assumes a message cannot span two receives.

### 18. C

A server creates its socket, binds it to an address, listens, and then accepts connections. A client creates a socket and connects, and the connect is what lets the server's accept return. Option A puts `listen` before `bind`. Option D binds before the socket exists. Option B accepts before listening, and makes the accept return before the client has connected.

### 19. B

A message queue is named, so unrelated processes can use it. It keeps messages separate, lets the processes use it in either direction, and delivers by priority. A pipe is one way, needs related processes and carries a byte stream. Shared memory carries raw memory with no priorities or built-in waiting. A signal carries only a number and no data. Options A, C and D each fail at least two of the four conditions.

### 20. A

A frame stream of 8 MB × 30 is 240 MB per second, and two copies per byte give 480 MB per second through the pipe. The combined design shares the pages and sends only a short notification per frame, so 30 per second and no copying. Each mechanism does the job it is good at. Option C counts one copy. Option B charges the shared region for a copy. Option D counts notifications per megabyte and not per frame.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Copy-count comparison | 1 |
| Naming analysis | 2 |
| Coordination timeline | 3 |
| Sharing-setup analysis | 4 |
| Semaphore-state computation | 5 |
| Address-translation reasoning | 6 |
| Priority-queue ordering | 7 |
| Polling-cost computation | 8 |
| Capacity analysis | 9 |
| Descriptor counting | 10 |
| Flow-control computation | 11 |
| FIFO timeline | 12 |
| Signal-coalescing count | 13 |
| Uncatchable-signal analysis | 14 |
| Signal-disposition inheritance | 15 |
| Partial-send analysis | 16 |
| Framing analysis | 17 |
| Sequence reconstruction | 18 |
| Requirement elimination | 19 |
| Combined-mechanism computation | 20 |

## Unit 6 Topic Coverage

| Unit 6 topic | Questions |
|---|---|
| 1 Why Processes Communicate | 1, 2, 3 |
| 2 Shared Memory | 3, 4, 5, 6, 20 |
| 3 Message Passing | 7, 8, 9 |
| 4 Pipes and FIFOs | 10, 11, 12 |
| 5 Signals | 13, 14, 15 |
| 6 Sockets for Process Communication | 16, 17, 18 |
| 7 Choosing an IPC Mechanism | 19, 20 |

## Difficulty and Answer-Key Balance

- Foundational: 1 questions
- Intermediate: 12 questions
- Advanced: 7 questions
- Correct option A: 5 questions (2, 7, 9, 13, 20)
- Correct option B: 5 questions (3, 12, 15, 17, 19)
- Correct option C: 5 questions (1, 4, 6, 10, 18)
- Correct option D: 5 questions (5, 8, 11, 14, 16)
- Longest consecutive run of one correct letter: 1
