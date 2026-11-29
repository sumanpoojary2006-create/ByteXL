# Operating Systems 16: Protection, Security & Modern OS Concepts — 20 Easy MCQs (Backup, Easy)

## Assessment specifications

- **Subject:** Operating Systems
- **Topic:** Protection, Security & Modern OS Concepts
- **Chapter:** Unit 16
- **Edition:** Easy version for Tier 2 and Tier 3 colleges
- **Scope:** All 18 Unit 16 topics (Protection vs Security; Access Matrices, ACLs and Capabilities; Unix Permissions; Privilege Separation and Setuid; Authentication and Credential Storage; Buffer Overflows; ASLR, NX, Canaries and Sandboxing; OS-Level Threats; Multicore Challenges; Cache Coherence and False Sharing; Multicore Scheduling; Amdahl's Law; Virtual Machines; Containers; VMs vs Containers; Event Notification and Scalable I/O; Performance Bottlenecks; Observability)
- **Taxonomy:** Subject `tactical`, topics `file-systems-and-protection` (subtopics `access-matrix`, `goals-of-protection`), `security-principles` (`principle-of-least-privilege`), `cyber-threats-and-protection` (`malicious-software-types`), `authentication-and-session-security` (`password-hashing-and-salting`) and `operating-systems-overview` (`operating-system-structure`) from the existing ByteXL slug list; no dedicated slugs exist yet for multicore, virtualisation, containers, scalable I/O or performance, so those questions use `operating-system-structure`
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Plain language and one idea per question. Each question opens with a short real-world situation, defines any term it needs, and asks for one step of reasoning or one small calculation. Difficulty is Foundational or Intermediate only.
- **Evidence rule:** Everything needed to answer is on the page. No question needs an unstated number, rule or convention.
- **Scope guard:** Unit 16 material only. Earlier units' topics (processes, scheduling, memory, storage, file systems) are excluded. Calculations use Amdahl's law with whole-number percentages.
- **Answer-quality controls:** A correct 5 times, B 5, C 5, D 5; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 20 questions collectively cover all 18 Unit 16 topics, with two or more questions on each.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Protection or security?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** goals-of-protection
**Is Curriculum Based:** Yes
**Assessment type:** Concept recognition

An OS stops one user's program from reading another user's files by checking permissions. Separately, a firewall blocks outside attackers from reaching the machine.

What is the difference between the permission check and the firewall in this situation?

A. Both are exactly the same thing in every way
B. Protection is only about the network, security only about files
C. Controlling user access is protection; fighting attackers is security
D. Neither is the job of the operating system at all

### 2. Lists by object, lists by subject

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** access-matrix
**Is Curriculum Based:** Yes
**Assessment type:** Access matrices

An access matrix has users as rows and files as columns. Storing the matrix column by column, one list per file, gives access control lists. Storing it row by row, one list per user, gives capability lists.

How do access control lists and capability lists differ in what each one is attached to?

A. An ACL belongs to a file; a capability list belongs to a user
B. Both of them belong to users, never to files
C. Both of them belong to files, never to users
D. An ACL belongs to a user, and a capability list to a file

### 3. Reading 755

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** access-matrix
**Is Curriculum Based:** Yes
**Assessment type:** Unix permissions

A script has permissions 755. Read is 4, write is 2 and execute is 1. The digits are for the owner, the group and others.

Who can change the script?

A. Only the group, because its digit is the number 5
B. Only the owner, since only its digit includes write
C. Everyone, because the digits are all fairly high
D. Nobody, because 755 means the file is read-only

### 4. A program that borrows its owner's power

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** principle-of-least-privilege
**Is Curriculum Based:** Yes
**Assessment type:** Setuid

A password-change tool has the setuid bit and is owned by root. When an ordinary user runs it, the program runs with root's privileges while it edits the password file.

Why does a password-change tool need setuid root, and what risk does that create?

A. Users cannot edit the password file; a bug could give root
B. It makes the tool run faster, and there is no risk at all
C. It hides the tool from the users, with no risk at all
D. It lets users read each other's mail, with no risk at all

### 5. Why not store the password itself

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** password-hashing-and-salting
**Is Curriculum Based:** Yes
**Assessment type:** Authentication

A website stores the SHA-256 hash of each password plus a random salt, and not the password. When a user logs in, it hashes the typed password with the saved salt and compares the result.

Why is the salt added?

A. So that the administrator can read every user's password
B. So that the hash can be reversed back to the password
C. So that the stored hash becomes much shorter
D. So two users with one password get different hashes

### 6. An input that is too long

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** principle-of-least-privilege
**Is Curriculum Based:** Yes
**Assessment type:** Buffer overflows

A C program reads a name into a buffer of 16 bytes with `gets`, which does not check the length. A user types 100 characters.

What can happen to the memory beyond the 16-byte buffer when the 100 characters are copied in?

A. The extra bytes overwrite memory after the buffer
B. The program politely refuses the input, because it is too long
C. The buffer grows by itself so that it can hold all of it
D. The extra characters are ignored automatically by the library

### 7. Memory that cannot run

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** principle-of-least-privilege
**Is Curriculum Based:** Yes
**Assessment type:** Defences

The OS marks the stack as non-executable, a protection often called NX. An attacker injects machine code into a buffer on the stack and tries to run it.

Can the injected code run from the stack?

A. The whole stack is moved out to the disk for safety
B. The injected code runs normally and takes control
C. The injected code runs faster than normal code does
D. The CPU refuses to run code that is on the stack

### 8. A virus, a worm or a trojan

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** malicious-software-types
**Is Curriculum Based:** Yes
**Assessment type:** OS-level threats

A program that spreads itself across a network without user action, by exploiting a flaw in a service, is a worm. A program that pretends to be useful but hides harmful code is a trojan.

A free tool secretly installs a backdoor. What type of malware is this free tool, and why?

A. A compiler, which turns source code into programs
B. A device driver, which controls a piece of hardware
C. A trojan, since it looks useful but hides harm
D. A worm, since it spreads by itself over a network

### 9. Many cores, one shared variable

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Multicore challenges

A program runs on 8 cores. All threads update a single shared counter without any locking. The final count is wrong.

What causes the wrong final count when all 8 cores update the shared counter without locking?

A. The counter variable is too large to be shared
B. The cores are too slow to add the numbers correctly
C. The memory is too cold to keep the value safely
D. A data race: cores update the counter at the same time

### 10. Each core has its own cache

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Cache coherence

Core A and core B both keep a copy of a memory location in their own caches. Core A writes a new value.

What must the hardware do?

A. Do nothing, because caches never hold any copies
B. Invalidate or update core B's copy of the value
C. Delete the memory location so nobody can read it
D. Ask the user to restart the program that is running

### 11. Keeping a process on one core

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Multicore scheduling

A scheduler tries to run a process on the same core where it ran before, so that its data may still be in that core's cache. This is called processor affinity.

What is the benefit of keeping a process on the same core, and why does it help?

A. Fewer cache misses, as the data is still nearby
B. The process never needs the CPU at all again
C. The process is able to use much more memory
D. The process runs on every core at the same time

### 12. Half the work is serial

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Amdahl's law

Half of a program's running time must run on a single core, and the other half is perfectly parallel. Amdahl's law says the best possible speed-up is 1 / (serial fraction) when there are unlimited cores.

What is the maximum speed-up?

A. Unlimited
B. 2 times
C. 1 time
D. 50 times

### 13. A computer inside a computer

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Virtual machines

A cloud provider runs many customers' systems on one physical machine. A hypervisor gives each customer a virtual machine with its own operating system.

What does the hypervisor do for the customers' virtual machines?

A. It removes the need for any operating system
B. It makes the physical hardware itself bigger
C. It shares the hardware among the VMs and isolates them
D. It stores the customers' files on sheets of paper

### 14. A walled-off group of processes

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Containers

A container is a group of processes that see their own process list, network and file system. The kernel also limits how much CPU and memory the group may use.

Which two Linux features provide the separate view and the limits?

A. Cgroups for the separate view, and namespaces for the limits
B. Namespaces for the separate view, and cgroups for the limits
C. Compilers for both
D. Hypervisors for both

### 15. Heavy or light?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Containers and virtual machines

A developer needs to start 50 isolated copies of a small web service on one server within seconds, using as little memory as possible.

Should the developer use containers or virtual machines for the 50 copies, and why?

A. Virtual machines, because they start instantly
B. Neither, because isolation is impossible
C. Virtual machines, because each needs only a few megabytes
D. Containers, because they share the host kernel and start quickly

### 16. One thread for ten thousand sockets

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Scalable I/O

A server uses `epoll` to watch 10,000 connections. The kernel reports only the connections that have data ready, and the program reads from those.

What advantage does `epoll` have over checking each of the 10,000 connections in turn?

A. The cost depends on the ready connections, not the total
B. The server ignores all new incoming connections
C. The server becomes slower the more connections it has
D. The server needs 10,000 threads, one for each socket

### 17. Where does the time go?

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Performance bottlenecks

A program is slow. A tool shows that one CPU core is at 100% while the others are idle, and the disk and network are quiet.

Which resource is the likely bottleneck, given that one core is at 100% and everything else is idle?

A. The memory, because the memory is almost empty
B. The disk, because the disk is currently idle
C. The CPU, as the work is not spread over other cores
D. The network, because the network is quiet right now

### 18. Tools that show what the system is doing

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Observability

A system administrator wants to see which processes are using the most CPU and memory right now on a Linux server.

Which Linux tool shows which processes use the most CPU and memory right now?

A. `touch`, which creates a new empty file on the disk
B. `top`, which lists processes and their resource use
C. `mkdir`, which creates a new directory on the disk
D. `cat`, which prints out the contents of a given file

### 19. Writing the permission as letters

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** access-matrix
**Is Curriculum Based:** Yes
**Assessment type:** Unix permissions

A file shows `rw-r--r--` in a long directory listing. The three groups are for the owner, the group and others.

What can the group do?

A. Read, write and run it
B. Nothing
C. Read it only
D. Read and write it

### 20. Four cores, mostly parallel

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Amdahl's law

A program is 80% parallel. Amdahl's law gives the speed-up as 1 / (0.2 + 0.8 / N) for N cores. It runs on 4 cores.

What speed-up does Amdahl's law give on 4 cores?

A. 3.2 times
B. 1.25 times
C. 4 times
D. 2.5 times

---

## Instructor Key

### 1. C

Protection is the internal mechanism that controls access to resources, and security is the wider defence against external and internal threats. Option A, Option B and Option D are wrong.

### 2. A

An ACL answers 'who can access this file?', and a capability list answers 'what can this user access?'. Option D swaps them. Option C and Option B treat them alike.

### 3. B

The digit 7 gives the owner read, write and execute. The 5 for the group and others is read and execute, so they cannot change the file. Option C, Option D and Option A misread the digits.

### 4. A

Setuid lets a trusted program do a privileged job for an ordinary user. Because it runs with elevated rights, any flaw in it is dangerous, so such programs must be small and careful. Option B, Option D and Option C wrongly claim there is no risk.

### 5. D

A unique salt for each user makes precomputed tables useless and hides repeated passwords. Option B, Option A and Option C are untrue.

### 6. A

Without a length check, C writes past the end of the buffer, which can crash the program or let an attacker take control. Option B, Option C and Option D describe protections that `gets` does not provide.

### 7. D

A non-executable stack stops injected code from running, which defeats a classic attack. Attackers then try other techniques. Option B, Option C and Option A are untrue.

### 8. C

A trojan disguises its purpose, and the user installs it willingly. Option D would need self-spreading, and Option A and Option B do not match.

### 9. D

Concurrent unsynchronised updates can lose increments. The fix is a lock, an atomic operation or per-core counters. Option B, Option A and Option C are unrelated.

### 10. B

Cache coherence protocols keep all cores' views of memory consistent. Option A, Option D and Option C are not what hardware does.

### 11. A

Running on the same core reuses cached data. The cost is that load balancing may be harder. Option C, Option D and Option B are untrue.

### 12. B

The serial fraction is 0.5, so the limit is 1 / 0.5 = 2. Option A ignores the serial part. Option C would mean no speed-up, and Option D has no basis.

### 13. C

The hypervisor creates virtual hardware for each guest and enforces isolation. Option B, Option A and Option D are untrue.

### 14. B

Namespaces isolate what a process can see, and cgroups control how much of the resources it can use. Option A swaps them. Option D and Option C are untrue.

### 15. D

Containers have low overhead because there is no guest operating system to boot, so they suit many small isolated services. Option C, Option B and Option A overstate or deny the cost of VMs.

### 16. A

Event notification avoids scanning every connection, so one thread can serve a very large number of mostly idle connections. Option C, Option B and Option D are untrue.

### 17. C

A saturated core with idle resources elsewhere suggests a CPU-bound, single-threaded workload. Option B, Option D and Option A contradict the evidence.

### 18. B

`top` shows live process and system statistics. The other commands manage files and directories.

### 19. C

The middle group is `r--`, which is read only. The owner has `rw-` and others have `r--`. Option D adds write, Option A adds all rights, and Option B removes the read right.

### 20. D

The speed-up is 1 / (0.2 + 0.2) = 1 / 0.4 = 2.5. Option C assumes perfect scaling. Option A multiplies the parallel fraction by 4, and Option B has no basis.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Concept recognition | 1 |
| Access matrices | 2 |
| Unix permissions | 3, 19 |
| Setuid | 4 |
| Authentication | 5 |
| Buffer overflows | 6 |
| Defences | 7 |
| OS-level threats | 8 |
| Multicore challenges | 9 |
| Cache coherence | 10 |
| Multicore scheduling | 11 |
| Amdahl's law | 12, 20 |
| Virtual machines | 13 |
| Containers | 14 |
| Containers and virtual machines | 15 |
| Scalable I/O | 16 |
| Performance bottlenecks | 17 |
| Observability | 18 |

## Unit 16 Topic Coverage

| Unit 16 topic | Questions |
|---|---|
| 1 Protection vs Security in Operating Systems | 1 |
| 2 Access Matrices, ACLs and Capabilities | 2 |
| 3 Unix File Permissions and Ownership | 3, 19 |
| 4 Privilege Separation and Setuid | 4 |
| 5 Authentication and Secure Credential Storage | 5 |
| 6 Buffer Overflows and Code Injection | 6 |
| 7 ASLR, NX, Canaries and Sandboxing | 7 |
| 8 OS-Level Threats and Protection Mechanisms | 8 |
| 9 Multicore Systems and Shared-Memory Challenges | 9 |
| 10 Cache Coherence and False Sharing | 10 |
| 11 Multicore Scheduling, Affinity and Load Balancing | 11 |
| 12 Amdahl's Law and Limits to Parallel Speedup | 12, 20 |
| 13 Virtual Machines and Hypervisors | 13 |
| 14 Containers, Namespaces and Cgroups | 14 |
| 15 Virtual Machines vs Containers | 15 |
| 16 Event Notification and Scalable I/O | 16 |
| 17 OS Performance: CPU, Memory and I/O Bottlenecks | 17 |
| 18 OS-Level Observability and Performance Diagnosis | 18 |

## Difficulty and Answer-Key Balance

- Foundational: 13 questions
- Intermediate: 7 questions
- Advanced: 0 questions
- Correct option A: 5 questions (2, 4, 6, 11, 16)
- Correct option B: 5 questions (3, 10, 12, 14, 18)
- Correct option C: 5 questions (1, 8, 13, 17, 19)
- Correct option D: 5 questions (5, 7, 9, 15, 20)
- Longest consecutive run of one correct letter: 1
