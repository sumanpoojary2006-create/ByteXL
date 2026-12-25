# CN MCQ Bank: Authoring Spec

Instructions for writing and reviewing the Computer Networking MCQ bank (16 units). Every author and reviewer follows this file. All 16 units are written to these rules.

## 1. Audience and goal

Undergraduate students taking a Computer Networking course for the first time. They know basic programming and use the Internet every day, but they are meeting networking ideas for the first time. Questions must be answerable by a student who has attended the lessons and read the notes once. They should feel fair, not tricky.

The students are also preparing for campus placements and modern SDE interviews, so the bank builds reasoning, not memory of definitions.

## 2. Output

One file per unit: `unit-NN.md` (NN = 01..16). Each file has exactly 40 questions: Set 1 = 10 questions, Set 2 = 30 questions (640 in total once all units are written).

- Each set covers the unit's topics evenly, so Set 1 is not just the first topics.
- Every topic in the unit's topic list appears in at least one question across the 40.
- Set 1 and Set 2 never repeat a question or test the same idea with cosmetic changes.
- A coverage sidecar `coverage/unit-NN.tsv` maps every question to the syllabus topic it best covers (see section 4). It is never shown to students.

Unit list (from the course blueprint; Units 1 to 3 have 11, 8 and 7 topics):

| Unit | Name |
| --- | --- |
| 1 | Networking Fundamentals |
| 2 | Layered Architecture & Internet Model |
| 3 | Physical Layer & Data Transmission |
| 4 | Data Link Layer & Reliable Transmission |
| 5 | Ethernet, MAC & Wireless Networks |
| 6 | Network Layer & IP |
| 7 | IP Addressing, Subnetting & NAT |
| 8 | Routing & Internet Routing |
| 9 | Transport Layer & UDP |
| 10 | TCP & Reliable Transport |
| 11 | Congestion Control & Network Performance |
| 12 | DNS, HTTP & Web Networking |
| 13 | Web, Application Protocols & Network Programming |
| 14 | Internet-Scale & Cloud Networking |
| 15 | Network Security |
| 16 | Networking for Modern Software Systems |

## 3. File format (strict, a script parses it)

```
# Unit N: <Unit name>

## Set 1

### CN - MCQ - 1.1.1
Difficulty: Easy
Topic: Slowest link limits throughput

<question text>

A. <option>
B. <option>
C. <option>
D. <option>

Answer: B

Explanation: <text>

### CN - MCQ - 1.1.2
...

## Set 2

### CN - MCQ - 1.2.1
...
```

- Title line, then straight into `## Set 1`. No metadata block, no front matter.
- Heading is exactly `### CN - MCQ - x.y.z`: x = unit number without a leading zero, y = set number (1 or 2), z = question number within the set (restarts at 1 in Set 2).
- `Difficulty:` (Easy, Medium or Hard) and `Topic:` come directly under the heading, then a blank line, then the question. No Concept line.
- `Topic:` is the actual subject the question tests, in 2 to 6 words (never more than 8), for example `Queue building under heavy load`, `Longest working fibre link`, `Digital file over radio`. It is not the name of a syllabus topic or reading.
- Exactly four options A to D, each on its own line with an `A. ` prefix. `Answer:` has a single letter.

## 4. Coverage sidecar

`coverage/unit-NN.tsv`: one line per question, `x.y.z<TAB><syllabus topic name copied exactly from syllabus.tsv>`. Every topic of the unit must appear at least once. The checker uses this file to verify coverage; Topic lines stay free text.

## 5. Difficulty (4-4-2, same in both sets)

Set 1 = 4 Easy, 4 Medium, 2 Hard. Set 2 = 12 Easy, 12 Medium, 6 Hard. Both sets sit at the same level: an Easy in Set 1 is comparable to an Easy in Set 2, and likewise for Medium and Hard. Labels must be honest.

- Easy: recognise or explain a core concept, say what something is for, one-step reasoning.
- Medium: apply a concept to a short everyday situation, compare two ideas, a simple calculation with small clean numbers (2 to 3 steps).
- Hard: a genuine multi-step reasoning chain or a classic calculation. Still one idea at its core. Never a trick, never fine print.

## 6. Style

1. Stems are short: one or two sentences, plain wording, one idea per question. A situation is fine only when it makes the question clearer. No long stories, no company or industry scenarios.
2. No code and no code snippets of any kind. No fenced code blocks, no packet dumps, no "what is the output". Well-known names may appear inline where the concept needs them (`traceroute`, `ping`), but never ask the student to read or write a program.
3. Prefer conceptual questions: why does the network need, what is the role of, what happens when, which mechanism fits this situation.
4. Avoid fine print: no obscure hardware details, no vendor-specific edge cases, no answers that depend on unstated assumptions. State any assumption in plain words in the stem. Do not require memorised exact numbers.
5. Calculations (delay, bandwidth-delay product, link budget, Nyquist and Shannon capacity, line-code rates, header overhead, subnet sizes, window and throughput, utilisation): small clean numbers, at most 3 to 4 links, packets, hosts or levels, whole-number or one-decimal answers, units given in the stem and in every option. Verify each answer by hand twice.
6. Plain language suited to Indian college students; Indian everyday examples sparingly and only when natural.
7. Conventions used throughout, to be stated in the stem whenever they matter:
   - Signal speed in fibre is 200,000 km per second; in air or vacuum, 300,000 km per second.
   - Mbps and Gbps are powers of ten (1 Mbps = 1,000,000 bits per second); bytes are 8 bits.
   - Signal-to-noise ratio is given as a plain ratio unless the question is about decibels. Decibel questions use only 3 dB = factor 2, 10 dB = factor 10, 20 dB = factor 100, and losses add.
   - Line-code questions say which level means which bit (for example, NRZ-L: high is 1, low is 0; NRZI: a 1 is a change).

## 7. Scope rule (strict)

Every question must be answerable from the concepts of its own unit's topic list in `syllabus.tsv`.

- Nothing from a FUTURE unit (any higher-numbered unit) may be tested, needed to answer, or used as a term in the stem, options or explanation.
- Basic vocabulary from EARLIER units may appear as background, but an earlier unit's topic must never be what the question tests.
- Everyday computing words (computer, network, cable, Wi-Fi, router, phone, app, message, file, server, browser) are always fine.
- If a stem needs a future-unit term, avoid it or reword in plain everyday language.
- Numerical questions use only formulas or ideas from the unit itself or from the stem.
- Before finishing, scan your unit for terms that belong to later units and remove them.

Terms held back from the first three units (the checker flags them):

| Unit | Must not appear |
| --- | --- |
| 1 | OSI, TCP, UDP, MAC, IP, subnet, Ethernet, encapsulation, layer, frame, HTTP, DNS, BGP, handshake, checksum, CRC, NAT, TLS, Nyquist, Shannon, baud, modulation, Manchester |
| 2 | TCP or UDP by name (the phrase "TCP/IP" is allowed), HTTP, DNS, Ethernet, subnet, ARP, DHCP, NAT, TLS, handshake, checksum, CRC, BGP, Nyquist, Shannon, baud, modulation, Manchester |
| 3 | OSI, TCP, UDP, MAC, IP, Ethernet, subnet, HTTP, DNS, frame, checksum, CRC, parity, BGP, NAT, TLS |

From Unit 4 on, a term is held back until the unit that first teaches it:

| First taught in | Terms held back from every earlier unit |
| --- | --- |
| 4 | checksum, CRC, parity, ARQ, NACK, Hamming, framing, stuffing, sliding window, Go-Back-N, selective repeat |
| 5 | Ethernet, CSMA, ALOHA, collision, VLAN, spanning tree, backoff, hidden terminal, handoff, MAC table |
| 6 | IPv4, IPv6, fragmentation, MTU, ICMP, longest prefix, forwarding table, virtual circuit, control plane, data plane |
| 7 | subnet, CIDR, VLSM, NAT, PAT, DHCP, ARP |
| 8 | RIP, OSPF, BGP, Dijkstra, Bellman-Ford, distance vector, link state, autonomous system, count-to-infinity |
| 9 | UDP |
| 10 | TCP (by name), three-way handshake, SYN, FIN, RTO, SACK, fast retransmit, duplicate ACK |
| 11 | congestion window, slow start, AIMD, Reno, Tahoe, CUBIC, BBR, ECN, bufferbloat |
| 12 | DNS, HTTP, resolver, TLD, authoritative, CNAME, DNSSEC |
| 13 | cookie, WebSocket, QUIC, REST, gRPC, SMTP, IMAP, POP3, FTP, SSH |
| 14 | CDN, anycast, VPC, Kubernetes, VXLAN, SDN, spine, VPN |
| 15 | encryption, TLS, certificate, hash, digital signature, Diffie-Hellman, RSA, IPsec, DDoS, IDS |
| 16 | circuit breaker, idempotency, retry storm, p99, Little's law |

The authoritative list is the `TERMS` table in `check.py`.

## 8. Placement and interview readiness

- At most 2 pure-recall questions in Set 1 and 6 in Set 2 ("what is X", "which term means Y").
- Every other question makes the student explain why, predict what happens, choose the right mechanism, compare two ideas, spot what goes wrong, or compute a small value.
- Medium and Hard questions are interview-style: (a) compare two mechanisms and pick one for a situation; (b) diagnose a symptom and name the networking idea behind it; (c) predict what happens next in a classic scenario; (d) explain why a design exists or what it costs; (e) classic counting or calculation problems students really meet in tests (transmission and propagation delay, store-and-forward time, bandwidth-delay product, Nyquist and Shannon capacity, bit rate from baud rate, line-code signalling rate, link budget in decibels, header overhead, mesh link counts, subnet and host counts, window-limited throughput).
- Invented-number timing puzzles are allowed only as classic calculations: at most 1 in Set 1 and 4 in Set 2.
- Fault diagnosis and protocol questions use word scenarios, never packet dumps or configuration files.
- Interview-style means interview-relevant ideas, not harder wording.

## 9. Correctness and quality rules

1. Exactly one defensible correct answer. For every distractor ask: could a student who understands the concept reasonably defend it? If yes, rewrite it.
2. Distractors are believable beginner misconceptions or common calculation slips (forgetting to divide by 8, using the one-way delay for a round trip, forgetting the "minus 1" in Shannon's formula). Not silly, not absolute ("never", "always", "only"), not obviously impossible, and not contradicted by the stem.
3. The correct option is never the longest. Keep options short, parallel in structure and similar in length. No extra qualifiers or more precise wording only on the correct option.
4. Explanations: 1 to 3 plain sentences explaining why the correct answer is correct. Do not discuss, name or rule out the other options. Never write "Option B". Never reference units, chapters, topics, readings or the syllabus. For calculations, show the steps that reach the exact option value.
5. No two or more space-separated integers in an option (spreadsheet date corruption). Use commas: `2, 4, 6`.
6. Options are distinct and of the same kind (all numbers with the same unit, or all short phrases). No "all of the above", "none of the above" or "both A and B". Numeric options are listed in ascending or descending order.
7. No "which of the following is NOT" or "EXCEPT" stems. No double negatives.
8. Answer positions balanced: Set 1 each letter 2 or 3 times; Set 2 each letter 7 or 8 times; no run of 3 or more identical answers; no repeating A,B,C,D cycle.
9. Questions stand alone: no references to other questions, units or readings.

## 10. Weak-question faults to avoid (fix on sight)

- Circular answer: the correct option restates the stem or just repeats the term being asked about.
- A stem that gives the answer away through its own wording.
- Silly or absurd distractors, or distractors that are obviously false to anyone who read the stem.
- Odd or ambiguous wording (a pronoun with no clear referent, an option that does not say whose values or what thing).
- Inflated difficulty label (a one-step lookup marked Hard).
- Near-duplicates: two questions testing the same idea from the same angle, within or across sets.
- A premise that is unrealistic (for example a link with "no propagation delay" at 3,000 km) followed by "what goes wrong".
- A calculation that needs an unstated rate, distance, packet size or header size.

## 11. Review process

1. Author writes the unit and the coverage sidecar, then runs `python3 check.py unit-NN.md` until it shows 0 failures.
2. An independent reviewer solves every question from stem and options alone, before reading the key, and flags key errors, multiple defensible answers, scope violations and the faults in section 10.
3. Fixes are made without breaking the 4-4-2 and 12-12-6 counts, the answer balance or the coverage map.
4. Final run of `check.py` on all files.

`check.py` verifies: structure and numbering, 10 + 30 questions, difficulty counts, answer balance and runs, correct option never the longest, duplicate options, space-separated integers, banned phrases in options and explanations, no code blocks, Topic is not a syllabus name, no Concept line, coverage of every syllabus topic, held-back future-unit terms, and near-duplicate stems.
