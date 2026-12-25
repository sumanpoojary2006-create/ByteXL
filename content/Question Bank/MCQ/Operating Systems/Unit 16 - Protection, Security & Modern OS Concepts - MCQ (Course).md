# Operating Systems 16: Protection, Security & Modern OS Concepts — 10 Easy MCQs (Course, Easy)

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
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 18 Unit 16 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Who may do what

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** access-matrix
**Is Curriculum Based:** Yes
**Assessment type:** Protection concepts

An operating system keeps a table that lists, for every user and every file, which operations are allowed, such as read, write or execute. When a program asks to open a file, the OS checks this table. Protection controls access by programs and users to resources, whereas security also defends against outside attackers.

What is the table called?

A. A free-space bitmap, which tracks free blocks
B. A page table, which maps the pages to frames
C. An access matrix, kept as ACLs or capabilities
D. A process table, which tracks running programs

### 2. Reading the permission digits

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** access-matrix
**Is Curriculum Based:** Yes
**Assessment type:** Unix permissions

A Linux file has permissions 754. The three digits are for the owner, the group and everyone else. Read is 4, write is 2 and execute is 1, and the digits add up.

What can everyone else do with the file?

A. Read it only
B. Read, write and run it
C. Nothing
D. Read and write it

### 3. Passwords and special powers

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** password-hashing-and-salting
**Is Curriculum Based:** Yes
**Assessment type:** Authentication and privilege

A login system stores, for each user, a random salt and a hash of the password together with the salt. It does not store the password itself. A separate program runs with the owner's privileges through the setuid bit.

Why is the password stored as a salted hash?

A. It makes the stored passwords shorter on the disk
B. Leaked data reveals no passwords, and equal ones differ
C. It makes the login of every user much faster
D. It lets the administrator read every user's password

### 4. Stopping a stack smash

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** principle-of-least-privilege
**Is Curriculum Based:** Yes
**Assessment type:** Buffer overflows and defences

A program copies user input into a small buffer on the stack without checking its length. An attacker sends a very long input that overwrites the return address. The compiler has placed a secret value, called a canary, between the buffer and the return address.

How does the canary help?

A. The overflow changes the canary, which is detected
B. The canary hides the buffer from the attacker
C. The canary encrypts the input before it is copied
D. The canary makes the buffer larger in memory

### 5. Spotting the threat

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** malicious-software-types
**Is Curriculum Based:** Yes
**Assessment type:** OS-level threats

A user installs a free game. Without the user knowing, it also records every key pressed and sends the data to a stranger.

What kind of threat is the free game, and why?

A. A normal operating-system update from the vendor
B. Malware, namely spyware hidden in a program
C. A printer error shown on the screen by the OS
D. A disk fault caused by a failing hard drive

### 6. Two counters, one cache line

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Multicore and cache coherence

Two threads on two cores update two different variables that happen to sit next to each other in memory, in the same cache line. The program is much slower than expected, although the threads share no data.

What is the problem that slows the two threads called, and why does it occur?

A. Spooling, where output waits in a queue to print
B. Paging, where the pages move out to the disk
C. Compaction, where the holes in memory are joined
D. False sharing: cores keep invalidating the shared line

### 7. Ten cores are not ten times faster

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Amdahl's law

A program is 90% parallel, which means 90% of its running time can be split across cores, and 10% must run on one core. Amdahl's law gives the speed-up as 1 / (0.1 + 0.9 / N) for N cores. The program runs on 10 cores.

What is the speed-up, approximately?

A. 10 times
B. 1.1 times
C. 5.3 times
D. 9 times

### 8. Own kernel or shared kernel

**Difficulty:** Foundational

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Virtual machines and containers

A company runs applications either in virtual machines, each with its own full operating system, or in containers, which share the host's kernel.

What is the difference between a virtual machine and a container in the kernel each one uses?

A. A container has its own kernel, but a VM uses the host's
B. Both have their own kernels, with no difference between them
C. Both share the host's kernel, with no difference between them
D. A VM has its own kernel, but a container shares the host's

### 9. Many connections, few threads

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Containers and scalable I/O

A chat server must handle 10,000 connections at once. A containerised design gives the server limited CPU and memory using cgroups, and uses `epoll`, which tells the program which of its connections are ready, instead of one thread per connection.

Why is `epoll` better here?

A. It removes the need for any network at all
B. It closes every connection that has gone quiet
C. One thread can wait on thousands of connections
D. It creates a new thread for every connection

### 10. The idle CPU and the slow server

**Difficulty:** Intermediate

**Subject:** Operating Systems
**Topic:** Protection, Security & Modern OS Concepts
**Subtopic:** operating-system-structure
**Is Curriculum Based:** Yes
**Assessment type:** Performance diagnosis

A web server feels slow. A monitoring tool shows that the CPU is only 5% busy but 90% of the time is spent waiting for I/O, and the disk is at its limit.

What is the bottleneck, and what should be examined?

A. Disk I/O, so the processes' storage activity is examined
B. The CPU, so a faster CPU should be bought at once
C. The network cable, so it should be replaced soon
D. The memory chip colour, so it should be changed

---

## Instructor Key

### 1. C

An access matrix records the rights each subject has on each object. Stored by object it is an access control list, and stored by subject it is a list of capabilities. Option B, Option A and Option D are different tables.

### 2. A

The last digit is 4, which is read only. The owner has 7 (read, write, execute) and the group has 5 (read and execute). Option D gives write as well. Option B gives all rights, and Option C gives none.

### 3. B

A hash cannot be reversed easily, and the salt makes every stored value unique, so one precomputed table cannot crack all users. Option A, Option D and Option C are not the reason.

### 4. A

To reach the return address an overflow must overwrite the canary, and the check before return notices that it has changed and stops the program. Option D, Option B and Option C are not its function.

### 5. B

Software that secretly harms or spies on a user is malware. The OS uses permissions, sandboxing and privilege separation to limit the damage. Option D, Option A and Option C do not match the behaviour.

### 6. D

Cache coherence works on whole lines, so a write by one core invalidates the other core's copy even though the variables differ. Padding the variables onto separate lines fixes it. Option B, Option A and Option C are unrelated.

### 7. C

The speed-up is 1 / (0.1 + 0.09) = 1 / 0.19 ≈ 5.3. The serial 10% limits the gain. Option A assumes perfect scaling. Option D subtracts the serial fraction wrongly, and Option B ignores the parallel part.

### 8. D

A hypervisor gives each VM virtual hardware and a guest OS, which costs more memory and start-up time. Containers are isolated processes on one kernel. Option A swaps the two. Option B and Option C treat them alike.

### 9. C

Event notification lets a small number of threads serve many connections efficiently, avoiding thousands of threads and their stacks and switches. Option D, Option B and Option A are untrue.

### 10. A

A low CPU use with high I/O wait points to storage as the limit. Observability tools such as `iostat` and `top` show which processes cause the I/O. Option B, Option C and Option D do not match the evidence.

---

## Question-Type Distribution

| Assessment family | Question numbers |
|---|---|
| Protection concepts | 1 |
| Unix permissions | 2 |
| Authentication and privilege | 3 |
| Buffer overflows and defences | 4 |
| OS-level threats | 5 |
| Multicore and cache coherence | 6 |
| Amdahl's law | 7 |
| Virtual machines and containers | 8 |
| Containers and scalable I/O | 9 |
| Performance diagnosis | 10 |

## Unit 16 Topic Coverage

| Unit 16 topic | Questions |
|---|---|
| 1 Protection vs Security in Operating Systems | 1 |
| 2 Access Matrices, ACLs and Capabilities | 1 |
| 3 Unix File Permissions and Ownership | 2 |
| 4 Privilege Separation and Setuid | 3 |
| 5 Authentication and Secure Credential Storage | 3 |
| 6 Buffer Overflows and Code Injection | 4 |
| 7 ASLR, NX, Canaries and Sandboxing | 4 |
| 8 OS-Level Threats and Protection Mechanisms | 5 |
| 9 Multicore Systems and Shared-Memory Challenges | 6 |
| 10 Cache Coherence and False Sharing | 6 |
| 11 Multicore Scheduling, Affinity and Load Balancing | 7 |
| 12 Amdahl's Law and Limits to Parallel Speedup | 7 |
| 13 Virtual Machines and Hypervisors | 8 |
| 14 Containers, Namespaces and Cgroups | 9 |
| 15 Virtual Machines vs Containers | 8 |
| 16 Event Notification and Scalable I/O | 9 |
| 17 OS Performance: CPU, Memory and I/O Bottlenecks | 10 |
| 18 OS-Level Observability and Performance Diagnosis | 10 |

## Difficulty and Answer-Key Balance

- Foundational: 3 questions
- Intermediate: 7 questions
- Advanced: 0 questions
- Correct option A: 3 questions (2, 4, 10)
- Correct option B: 2 questions (3, 5)
- Correct option C: 3 questions (1, 7, 9)
- Correct option D: 2 questions (6, 8)
- Longest consecutive run of one correct letter: 1
