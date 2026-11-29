# Computer Networking 1: Networking Fundamentals — 10 Higher-Order MCQs (Course)

## Assessment specifications

- **Subject:** Computer Networking
- **Topic:** Networking Fundamentals
- **Chapter:** Unit 1
- **Scope:** All 11 Unit 1 topics (What a Network Is; How Machines Exchange Information; PAN, LAN, MAN and WAN; Topologies; Network Elements; Circuit, Message and Packet Switching; Packet-Switched Networks and Queues; Protocols, Standards and Organizations; The Internet and Internetworking; Network Performance Fundamentals; Delay, Jitter, Loss and Bandwidth-Delay Product)
- **Taxonomy:** Subject `tactical`; topics and subtopics from the existing ByteXL networking slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** Yes
- **Design standard:** Every question opens with a recognisable networking situation and states what each table row, hop, device or measurement represents. Quantitative questions show every rate, distance and size the arithmetic needs.
- **Evidence rule:** Students never need to invent an unstated link rate, distance, signal speed, packet size, header size or utilisation figure. Everything needed is on the page.
- **Conventions:** Signal speed in fibre is 200,000 km per second, as taught in Unit 1.
- **Scope guard:** Unit 1 material only. The OSI and TCP/IP layer models as named models, framing and error control, Ethernet and MAC, IP addressing and subnetting, routing protocols, TCP mechanics and congestion control are excluded; they belong to later units.
- **Answer-quality controls:** A correct 3 times, B 2, C 3, D 2; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** The 10 questions collectively cover all 11 Unit 1 topics.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. One cut, four different Mondays

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** physical-vs-logical-topologies
**Is Curriculum Based:** Yes
**Assessment type:** Resilience comparison

A poultry farm in Namakkal is wiring climate controllers into six sheds. The contractor has costed four layouts and the owner is about to sign for the cheapest.

| Topology | Links needed | What one cut link does |
|---|---:|---|
| Bus | 1 | Splits the shared segment in two |
| Star | 5 | Isolates the machine on that spoke |
| Ring | 6 | Leaves a line; every machine still reachable |
| Mesh | 15 | Removes one of fifteen paths |

The requirement is that a single cable failure must not disconnect any machine, at the lowest cabling cost. Which layout meets it?

A. Bus, because one backbone is cheapest and a cut only slows the segment
B. Star, because the switch at the centre reroutes around the failed spoke
C. Ring, because traffic reverses direction and every machine stays reachable
D. Mesh, because only a layout with redundant paths can survive any failure

### 2. The word depends on the distance, not the speed

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-classification-by-size
**Is Curriculum Based:** Yes
**Assessment type:** Classification against a stated rule

A jewellery retailer is preparing for a card-industry audit, which requires every network it runs to be declared with the distance it spans. The classes are defined purely by distance: up to 10 m is a PAN, more than 10 up to 1,000 m is a LAN, more than 1,000 up to 50,000 m is a MAN, and beyond that a WAN.

| Network | Greatest distance spanned | Link rate |
|---|---:|---:|
| `counter_pan` | 3 m | 2 Mbps |
| `store_wifi` | 400 m | 600 Mbps |
| `city_metro` | 32,000 m | 10 Gbps |
| `vault_core` | 900 m | 100 Gbps |

How do these four classify?

A. PAN, LAN, MAN, LAN
B. PAN, LAN, WAN, MAN
C. LAN, LAN, MAN, MAN
D. PAN, MAN, WAN, LAN

### 3. Three boxes that are not interchangeable

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** bridges-and-switches
**Is Curriculum Based:** Yes
**Assessment type:** Device behaviour discrimination

A hotel's booking terminal sends a broadcast frame from a guest floor. The chain of devices between that floor and the rest of the property is below, in order.

| Position | Device | Type |
|---:|---|---|
| 1 | `h1` | Hub |
| 2 | `s1` | Switch |
| 3 | `r1` | Router |

A hub repeats every bit out of every port. A switch gives each port its own collision domain but still floods a broadcast out of all of them. A router does not forward broadcasts at all.

How far does the broadcast frame travel, and how many collision domains does this chain contain?

A. Past all three devices; 4 collision domains, since every device separates them
B. As far as `s1`, which absorbs broadcasts; 3 collision domains
C. As far as `h1`, since a hub cannot forward a frame it did not address; 1 domain
D. As far as `r1` but no further; 3 collision domains, because the hub merges two

### 4. The four milliseconds nobody can buy back

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** Yes
**Assessment type:** Delay attribution

A weather radar on the Odisha coast sends 1,500-byte packets to a forecasting centre over the four-hop path below. Signal speed in fibre is 200,000 km per second. The centre has budget to upgrade exactly one hop and wants the largest cut in one-way delay.

| Hop | Link rate | Length | Processing | Packets queued ahead |
|---|---:|---:|---:|---:|
| Wi-Fi | 100 Mbps | 0.02 km | 50 µs | 0 |
| Home router | 1 Gbps | 0.01 km | 10 µs | 0 |
| ISP link | 100 Mbps | 15 km | 20 µs | 3 |
| Core to data centre | 10 Gbps | 840 km | 100 µs | 12 |

On the core hop, which delay component dominates, and what does that mean for the upgrade?

A. Queuing, at about 0.014 ms; adding buffer capacity to that hop will help most
B. Propagation, at 4.2 ms; no equipment upgrade on that hop can reduce it
C. Transmission, at about 1.2 ms; a faster link on that hop is the right purchase
D. Processing, at 0.1 ms; a faster forwarding engine is the right purchase

### 5. Reserving the road versus sending the cars

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** evolution-of-computer-networks
**Is Curriculum Based:** Yes
**Assessment type:** Switching-cost comparison

A film distributor ships a one-megabyte trailer manifest to each cinema in a chain, four hops away at 100 Mbps. The carrier offers a reserved circuit or ordinary packet delivery. Under circuit switching the path is reserved first, then the whole file flows end to end with no per-hop wait; under packet switching there is no reservation, but each hop must receive a packet completely before forwarding it.

| Quantity | Value |
|---|---:|
| File size | 1,000,000 bytes |
| Hops | 4 |
| Link rate | 100 Mbps |
| Circuit setup time | 250 ms |
| Payload per packet | 1,000 bytes |
| Header per packet | 40 bytes |

Which approach delivers the file sooner, and by roughly how much?

A. Packet switching, in about 83 ms against 330 ms, a saving of about 247 ms
B. Circuit switching, in about 330 ms against 413 ms, because it avoids headers
C. Packet switching, in about 80 ms against 250 ms, because setup is the only cost
D. Neither; both take about 330 ms, since the same bits cross the same links

### 6. The last nineteen per cent

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** Yes
**Assessment type:** Queueing behaviour analysis

An airline's check-in network is measured at several loads through a morning peak. Utilisation is the fraction of the link's capacity in use; the delay figure is the mean time a packet spends waiting, expressed in multiples of the time to send one packet.

| Utilisation | Mean queuing delay |
|---:|---:|
| 0.50 | 1.0 |
| 0.80 | 4.0 |
| 0.90 | 9.0 |
| 0.95 | 19.0 |

A capacity planner proposes letting the link run at 0.95 instead of 0.80, arguing that the link is still not full. What does the table say about that?

A. It is sound; at 0.95 the link still has 5 per cent headroom for bursts
B. It is sound; delay rises by 15 units, which is small next to propagation
C. It is not; carrying 19 per cent more traffic multiplies queuing delay by about five
D. It is not; at 0.95 utilisation the interface begins dropping every fifth packet

### 7. Three numbers, and the user only feels the smallest

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** Yes
**Assessment type:** Throughput and goodput computation

A satellite imagery reseller delivers a 10 MB tile to a customer over a 100 Mbps link in one second, and the customer has queried the invoice. Every packet carries a 1,460-byte payload behind a 40-byte header, and 500 packets had to be sent a second time.

| Quantity | Value |
|---|---:|
| Link rate | 100 Mbps |
| File size | 10,000,000 bytes |
| Payload per packet | 1,460 bytes |
| Header per packet | 40 bytes |
| Packets retransmitted | 500 |
| Elapsed time | 1.0 s |

What are the throughput and the goodput, and what accounts for the difference?

A. 80.0 Mbps and 80.0 Mbps; throughput and goodput are the same measurement
B. 88.2 Mbps and 80.0 Mbps; headers and the retransmitted packets account for the gap
C. 100.0 Mbps and 88.2 Mbps; the link ran full and headers account for the gap
D. 88.2 Mbps and 88.2 Mbps; retransmissions are counted in neither figure

### 8. Who actually decides

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** evolution-of-computer-networks
**Is Curriculum Based:** Yes
**Assessment type:** Standards-body role identification

An EV charging network has designed an extension it wants every charger vendor to implement, and has been told to "make it official" before anyone will build against it.

| Body | What it produces |
|---|---|
| IETF | Internet protocol specifications, published as RFCs |
| IEEE | Standards for LAN and physical-layer technologies |
| ICANN | Coordination of names and numbers, including the root of DNS |
| ISO | The OSI reference model and a broad range of other standards |

The extension changes how two hosts negotiate an option inside an existing internet transport protocol. Which body is the right one, and why that one?

A. IEEE, because the extension will ultimately run over Ethernet links
B. ISO, because the OSI model defines the layer the extension belongs to
C. ICANN, because interoperable extensions must be registered centrally
D. IETF, because internet protocol behaviour is specified in its RFC series

### 9. A gigabit link doing three megabits, with nothing broken

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-and-transport-layers
**Is Curriculum Based:** Yes
**Assessment type:** Bandwidth-delay product reasoning

A newspaper group sends finished page files from Mumbai to its London print site over a 1 Gbps path, and the transfer runs at about 3.7 Mbps. There is no packet loss, no queuing, and both endpoints are idle. The sending software will not leave more than 65,536 bytes unacknowledged at a time.

| Quantity | Value |
|---|---:|
| Path rate | 1 Gbps |
| Round-trip time | 140 ms |
| Sender's window | 65,536 bytes |

What is happening, and what is the smallest change that fixes it?

A. The window covers far less than the 17.5 MB the path holds; raise the window
B. The path is congested somewhere invisible to the endpoints; reduce the send rate
C. The 140 ms round trip caps any connection at a few Mbps; open parallel transfers
D. The link is provisioned at 1 Gbps but delivering 3.7; raise it with the provider

### 10. What the user asked for, and what crossed the wire

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** session-presentation-and-application-layers
**Is Curriculum Based:** Yes
**Assessment type:** Encapsulation accounting

A cold-chain operator fits 5,000 reefer containers with trackers, each sending one 20-byte temperature reading at a time, and is billed on bytes delivered. Each layer wraps what it was given and adds its own bytes; the link carries frames up to 1,518 bytes.

| Layer | Header | Trailer | Size after this layer |
|---|---:|---:|---:|
| Application payload | — | — | 20 |
| UDP | 8 | 0 | 28 |
| IP | 20 | 0 | 48 |
| Ethernet | 14 | 4 | 66 |

The team is billed on bytes crossing the link and is surprised by the figure. What share of the frame is the reading, and what follows for a design that sends many small readings?

A. About 70 per cent; the overhead is modest and batching would not repay the effort
B. About 42 per cent; batching readings into one frame would cut the overhead share
C. About 30 per cent; batching readings into one frame would cut the overhead share
D. About 30 per cent; the overhead is fixed per byte, so batching changes nothing

---

## Instructor Key

### 1. C

Ring is the only layout in the table that keeps every machine reachable after one cut, and at six links it is cheaper than the fifteen a mesh needs. Mesh is the tempting answer because redundancy is the obvious cure and a mesh certainly survives the failure — but the requirement was the lowest cost that survives, and mesh costs two and a half times as much for resilience the ring already provides. Star fails despite having a central device: the switch cannot reroute around a spoke because the spoke is the only path to that machine.

### 2. A

Only distance decides the class, and the link-rate column is there to be ignored. 3 m is a PAN, 400 m and 900 m are both LANs, and 32,000 m is a MAN. Option C is the tempting one: `vault_core` runs at 100 Gbps and carries the most valuable traffic in the business, which invites a grander label than the shop-floor Wi-Fi beside it. But 900 m is under the 1,000 m boundary, and a fast network is not a bigger one. The classes exist because distance decides who owns the cable and who must be asked for permission — not because of throughput.

### 3. D

A broadcast is flooded by the hub and by the switch, so it reaches `r1`; the router does not forward it, so it stops there. For collision domains, count the links in the chain — there are four, one on each side of each device plus the ends — and then note the hub merges the two links either side of it into one shared segment, leaving three. Option A is the trap: it is true that switches and routers separate collision domains, but applying that to the hub as well is exactly the mistake, because repeating every bit out of every port is what makes a hub one domain rather than two.

### 4. B

Transmission on the core hop is 1,500 × 8 bits at 10 Gbps, which is 0.0012 ms, and queuing is twelve times that, about 0.014 ms. Propagation is 840 ÷ 200,000 seconds, which is 4.2 ms — three hundred times the transmission delay and utterly unaffected by a faster link or a bigger buffer. Option C is the tempting one because a faster link is the reflexive fix and the hop is the slowest on the path, but the hop is slow because of its length, not its rate. Propagation is distance divided by the speed of light in glass, and no purchase changes either term.

### 5. A

Circuit switching pays 250 ms of setup, then 8,000,000 bits at 100 Mbps, which is 80 ms: 330 ms in total. Packet switching sends 1,000 packets of 1,040 bytes each, and because the packets pipeline across the hops the total is (1000 + 4 − 1) transmissions of one packet, roughly 83 ms. Option D is the trap, and a well-constructed one: the same bits really do cross the same links at the same rate, so it feels as though the totals must match. What that reasoning misses is the 250 ms spent reserving a path before a single bit moves.

### 6. C

Between 0.80 and 0.95 the offered traffic rises by about 19 per cent while mean queuing delay goes from 4.0 to 19.0, a factor of nearly five. That disproportion is the whole point of the table: queuing delay does not rise in step with load, it rises sharply as utilisation approaches one. Option A is the tempting one because 5 per cent headroom sounds like a safety margin and the link genuinely is not full — but headroom measured in capacity says nothing about headroom measured in delay, and it is delay the users experience.

### 7. B

Ten million bytes at 1,460 per packet is 6,850 packets; 500 retransmissions makes 7,350 packets of 1,500 bytes each on the wire, which is 11,025,000 bytes, or 88.2 Mbps in one second. The goodput is only the file itself: 80.0 Mbps. Option A is the trap for anyone who treats the two words as synonyms — and they are close enough in casual use that the habit is easy to form. The gap is the point: the operations dashboard sees 88.2 and the user feels 80.0, and neither number is wrong.

### 8. D

The change is to the behaviour of an internet transport protocol, and internet protocol behaviour is specified by the IETF and published as RFCs. IEEE is the tempting answer because the extension will indeed travel over Ethernet at some point in its life — but IEEE standardises the LAN and physical technologies themselves, not what a transport protocol does above them. ISO owns the OSI reference model, which is a teaching and architectural framework rather than the specification internet implementations are written against, and ICANN coordinates names and numbers rather than protocol mechanics.

### 9. A

The path holds 1 Gbps × 0.14 s ÷ 8, which is 17.5 MB in flight when fully occupied. A 65,536-byte window is under half a per cent of that, so the sender exhausts its permission almost immediately and then waits 140 ms for an acknowledgement — giving 65,536 × 8 ÷ 0.14, about 3.7 Mbps. The congestion answer is the tempting one, because a transfer far below the link rate is normally a congestion symptom, but congestion shows as loss and variable delay and the stem states there is neither. Option C is half right, in that the round trip is the cause, but a larger window removes the cap without opening a single extra connection.

### 10. C

Twenty bytes of reading inside a 66-byte frame is about 30 per cent, so roughly seven of every ten bytes billed are headers. Batching helps precisely because the overhead is per frame and not per byte: putting fifty readings in one frame costs the same 46 bytes of headers once instead of fifty times. Option D states the right share and then draws the wrong conclusion from it, which is the discrimination being tested — the number alone does not settle the design question, and a student who computes 30 per cent and stops has done half the work.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Quantitative computation from a stated table | 5, 7, 9, 10 |
| Attribution of an effect to the right cause | 4, 6 |
| Classification against a stated rule | 2, 3 |
| Design and trade-off judgment | 1 |
| Role and responsibility identification | 8 |

## Unit 1 Topic Coverage

| Unit 1 topic | Question |
|---|---|
| 1 What a Computer Network Is and Why We Build Them | 10 |
| 2 How Two Machines Exchange Information | 10 |
| 3 Network Types — PAN, LAN, MAN and WAN | 2 |
| 4 Network Topologies and Their Trade-offs | 1 |
| 5 Network Elements and Their Roles | 3 |
| 6 Circuit, Message and Packet Switching | 5 |
| 7 Packet-Switched Networks and Queues | 6 |
| 8 Protocols, Standards and Internet Organizations | 8 |
| 9 The Internet and Internetworking | 8 |
| 10 Network Performance Fundamentals | 7 |
| 11 Delay, Jitter, Loss and Bandwidth-Delay Product | 4, 9 |

## Difficulty and Answer-Key Balance

- Foundational: 3 questions (1, 2, 3)
- Intermediate: 5 questions (4, 5, 6, 7, 8)
- Advanced: 2 questions (9, 10)
- Correct option A: 3 questions (2, 5, 9)
- Correct option B: 2 questions (4, 7)
- Correct option C: 3 questions (1, 6, 10)
- Correct option D: 2 questions (3, 8)
- Longest consecutive run of one correct letter: 1
