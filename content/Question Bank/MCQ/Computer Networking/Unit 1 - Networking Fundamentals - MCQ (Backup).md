# Computer Networking 1: Networking Fundamentals — 20 Higher-Order MCQs (Backup)

## Assessment specifications

- **Subject:** Computer Networking
- **Topic:** Networking Fundamentals
- **Chapter:** Unit 1
- **Scope:** All 11 Unit 1 topics. Every scenario, table and figure here is distinct from the 10 course questions.
- **Taxonomy:** Subject `tactical`; topics and subtopics from the existing ByteXL networking slug list
- **Format:** Four options with exactly one best answer
- **Curriculum flag:** No
- **Design standard:** Every question opens with a recognisable networking situation and states what each table row, hop, device or measurement represents. Quantitative questions show every rate, distance and size the arithmetic needs.
- **Evidence rule:** Students never need to invent an unstated link rate, distance, signal speed, packet size, header size, loss figure or capacity.
- **Conventions:** Signal speed in fibre is 200,000 km per second, as taught in Unit 1.
- **Scope guard:** Unit 1 material only. The OSI and TCP/IP layer models as named models, framing and error control, Ethernet and MAC, IP addressing and subnetting, routing protocols, TCP mechanics and congestion control are excluded.
- **Answer-quality controls:** A/B/C/D each correct exactly 5 times; no letter correct twice consecutively; no correct answer identifiable by length.
- **Coverage rule:** All 11 Unit 1 topics appear; the heavier topics appear two or three times.
- **Student/instructor separation:** Questions appear first; answers and explanations follow in the instructor key.

---

## Questions

### 1. Four machines, three cables, one wrong assumption

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** what-is-a-computer-network
**Is Curriculum Based:** No
**Assessment type:** Reachability reasoning

A veterinary clinic chain has five machines in its new branch and the cable runs below. Nothing else is connected.

| Cable run | Joins |
|---:|---|
| 1 | M1 — M2 |
| 2 | M2 — M3 |
| 3 | M4 — M5 |

A technician says "all five are on the network, so any machine can reach the shared printer on M5". What is actually true?

A. All five can reach M5, because M2 relays between the two groups
B. Only M4 can reach M5; the room is two separate networks, not one
C. All five can reach M5, but M1 and M3 will see much higher latency
D. Nothing can reach M5, because a network needs a central device

### 2. The word is about distance, and only distance

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-classification-by-size
**Is Curriculum Based:** No
**Assessment type:** Misconception correction

A refinery's network lead writes: "our plant network is a MAN, because it carries ten thousand devices on a 100 Gbps core, far more than a LAN could handle." The plant spans 900 metres end to end.

Which correction is right?

A. It is a MAN, because user count above a thousand is the LAN boundary
B. It is a WAN, because a 100 Gbps core is only deployed on wide-area links
C. It is a PAN, because all of it sits inside a single administrative boundary
D. It is a LAN; 900 m is under the 1,000 m boundary, and size and speed do not enter it

### 3. Cheap until the day it is not

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** bus-and-ring-topologies
**Is Curriculum Based:** No
**Assessment type:** Trade-off identification

A warehouse operator is costing two layouts for eight aisle sensors.

| Layout | Cabling | Behaviour on one cable failure |
|---|---|---|
| Bus | One shared backbone | The segment splits; machines on opposite sides cannot reach each other |
| Star | Eight runs to a central device | The affected machine is isolated; the rest are unaffected |

A committee prefers the bus because it needs one cable rather than eight. What is the trade being made?

A. Minimum cabling for a single point of failure affecting many machines at once
B. Minimum cabling for higher latency, since a shared backbone is slower per hop
C. Minimum cabling for a central device that becomes the single point of failure
D. Nothing real; both layouts fail identically, so the cheaper one is strictly better

### 4. Repeating everything to everyone

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** hubs-and-repeaters
**Is Curriculum Based:** No
**Assessment type:** Device behaviour discrimination

A printing press is replacing the shared box in its pre-press room, where eight workstations exchange heavy files between unrelated pairs all day.

| Device | What it does with an incoming frame |
|---|---|
| Hub | Repeats every bit out of every other port |
| Switch | Sends the frame only out of the port where the destination sits |

Why does replacing the hub with a switch raise the usable capacity of the segment, even though both have eight ports at the same speed?

A. The switch runs each port faster, because it is not repeating bits electrically
B. The switch compresses frames, so more of them fit in the same capacity
C. The switch lets unrelated pairs transmit at once; the hub makes them share one domain
D. The switch removes the need for addresses, which shortens every frame it forwards

### 5. Making it official

**Difficulty:** Foundational

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** common-network-protocols
**Is Curriculum Based:** No
**Assessment type:** Purpose identification

Two banks build the ends of a settlement feed independently, each from its own reading of an informal design note circulated by the clearing house. The implementations do not interoperate, though neither contains a bug.

What does this demonstrate about the role of a protocol specification?

A. That specifications matter only when implementations are written in different languages
B. That a protocol is an agreement on message format and order, and without it agreement is accidental
C. That the design note should have included test cases, which is what interoperability requires
D. That one team must publish its implementation so the other can copy its behaviour exactly

### 6. Twenty bytes of reading, forty-six of wrapper

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** session-presentation-and-application-layers
**Is Curriculum Based:** No
**Assessment type:** Encapsulation reasoning

A wind farm's telemetry design sends one 20-byte reading every second from each of 5,000 sensors. Each reading is wrapped by three layers adding 8, 20 and 18 bytes respectively.

| Stage | Bytes |
|---|---:|
| Reading | 20 |
| After the first wrapper | 28 |
| After the second | 48 |
| After the third | 66 |

An engineer proposes batching ten readings into one message instead. What happens to the bytes on the wire per second, and why?

A. They fall from 330,000 to 123,000, because the 46 bytes of wrappers are paid per message, not per reading
B. They fall from 330,000 to 33,000, because batching removes the wrappers entirely
C. They stay at 330,000, because the same readings still have to cross the link
D. They rise, because a batched message needs an extra header to delimit the readings inside it

### 7. Four hundred milliseconds before a single bit moves

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** evolution-of-computer-networks
**Is Curriculum Based:** No
**Assessment type:** Switching-cost comparison

An insurance firm syncs a 5 MB bundle of claim photographs from a surveyor's tablet to head office, three hops away at 100 Mbps.

| Quantity | Value |
|---|---:|
| File size | 5,000,000 bytes |
| Hops | 3 |
| Link rate | 100 Mbps |
| Circuit setup time | 400 ms |
| Payload per packet | 1,000 bytes |
| Header per packet | 40 bytes |

Which approach finishes first, and what is the dominant reason?

A. Circuit switching, at about 400 ms, because it avoids all per-packet headers
B. Circuit switching, at about 800 ms, because packets must be stored at every hop
C. Packet switching, at about 83 ms, because there is no setup and no store-and-forward
D. Packet switching, at about 416 ms against 800 ms, largely because it pays no setup

### 8. The buffer that was never full on the dashboard

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** No
**Assessment type:** Queue behaviour tracing

A concert ticketing site loses bookings in the first seconds of a sale. The interface the traffic funnels through holds at most 3 packets and sends one every 10 ms, and six arrive in a burst, one per millisecond.

| Arrival | Time |
|---:|---:|
| 1 | 0 ms |
| 2 | 1 ms |
| 3 | 2 ms |
| 4 | 3 ms |
| 5 | 4 ms |
| 6 | 5 ms |

How many packets does the interface accept, and how many does it discard?

A. Six accepted and none discarded; the burst is absorbed and drains over 60 ms
B. One accepted and five discarded; the interface can hold only the packet in service
C. Three accepted and three discarded; the buffer fills before the first packet leaves
D. Four accepted and two discarded; one packet departs at 10 ms, freeing a slot

### 9. Two gigabytes in two hundred seconds

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-monitoring-and-performance
**Is Curriculum Based:** No
**Assessment type:** Rate computation

A municipal records office runs a nightly backup that moves 2 GB across a dedicated 1 Gbps link in 200 seconds. There is no other traffic on the link, and the vendor has proposed an upgrade.

| Quantity | Value |
|---|---:|
| Data moved | 2,000,000,000 bytes |
| Elapsed time | 200 s |
| Link rate | 1 Gbps |

What rate did the backup achieve, and what share of the link did it use?

A. 80 Mbps, which is 8 per cent of the link
B. 10 Mbps, which is 1 per cent of the link
C. 80 MBps, which is 64 per cent of the link
D. 800 Mbps, which is 80 per cent of the link

### 10. Three thousand kilometres, and a very small packet

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** No
**Assessment type:** Delay attribution

An airline's reservation system sends 1,500-byte packets over a single 1 Gbps link 3,000 km long between Delhi and Frankfurt. There is no queue and processing is negligible. Signal speed in fibre is 200,000 km per second.

| Component | Depends on |
|---|---|
| Transmission | Packet size and link rate |
| Propagation | Distance and signal speed |

Which component dominates, and what would upgrading the link to 10 Gbps achieve?

A. Transmission, at 12 ms; the upgrade would cut the delay by about 90 per cent
B. Propagation, at 15 ms; the upgrade saves about 0.011 ms and changes nothing useful
C. Propagation, at 15 ms; the upgrade cuts it proportionally, to about 1.5 ms
D. Transmission, at 15 ms; the upgrade cuts it to 1.5 ms, a large improvement

### 11. Nobody owns the path

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-addressing-and-tcp-ip-scheme
**Is Curriculum Based:** No
**Assessment type:** Internetworking concept identification

A datagram from a television broadcaster to its cloud transcoding provider crosses the chain below. Each organisation runs its own network with its own equipment and policies.

| Step | Network | Operated by |
|---:|---|---|
| 1 | Broadcaster | The television network |
| 2 | Regional ISP | A commercial provider |
| 3 | Internet exchange | A neutral exchange operator |
| 4 | Cloud provider network | The cloud company |

What makes this chain work, given that no single organisation controls it end to end?

A. The exchange operator holds authority over the whole chain and enforces delivery
B. The broadcaster negotiates a dedicated circuit reserved across all four networks
C. Every network implements the same agreed protocols, so each can hand a datagram on
D. The cloud provider polls each upstream network in turn until the datagram appears

### 12. Adding the ninth machine

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** mesh-and-hybrid-topologies
**Is Curriculum Based:** No
**Assessment type:** Scaling analysis

An outside-broadcast truck wires its cameras in a full mesh, every unit connected directly to every other. It runs eight today and the producer wants a ninth added for the next fixture.

| Machines | Links in a full mesh |
|---:|---:|
| 4 | 6 |
| 8 | 28 |
| 9 | 36 |

How many new links does the ninth machine require, and what does the table say about the approach?

A. One, since the new machine joins the existing mesh at any convenient point
B. Nine, one to each machine including a spare, and growth is therefore linear
C. Four, half the existing machines, because each link serves two endpoints
D. Eight, one to every existing machine, and each addition costs more than the last

### 13. The broadcast that would not stop

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** bridges-and-switches
**Is Curriculum Based:** No
**Assessment type:** Containment reasoning

A department store's stock terminal starts flooding broadcasts. Every till on the first floor is affected; the tills upstairs are untouched.

| Device between the two floors | Type |
|---|---|
| `fl1-sw` | Switch |
| `fl2-sw` | Switch |
| `core-rtr` | Router |

What contained the flood, and what would happen if the router were replaced with another switch?

A. The switches contained it by learning addresses; replacing the router changes nothing
B. The router contained it, because it does not forward broadcasts; a switch would let it through
C. The distance contained it; a switch upstairs would still be too far to be affected
D. Nothing contained it; the upstairs machines simply had the application disabled

### 14. One path for the file, another for the click

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-monitoring-and-performance
**Is Curriculum Based:** No
**Assessment type:** Latency versus bandwidth judgment

A chemical plant in Dahej has two carriers under contract between the plant and its head office. Signal speed in fibre is 200,000 km per second.

| Path | Rate | Length | Propagation |
|---|---:|---:|---:|
| A | 10 Mbps | 10 km | 0.05 ms |
| B | 1 Gbps | 4,000 km | 20 ms |

Which path should carry a 1 KB request, and which should carry a 1 GB transfer?

A. A for the 1 KB request and B for the 1 GB transfer
B. B for both, because its rate is a hundred times higher
C. A for both, because its propagation delay is four hundred times lower
D. B for the 1 KB request and A for the 1 GB transfer

### 15. The average was fine

**Difficulty:** Intermediate

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-monitoring-and-performance
**Is Curriculum Based:** No
**Assessment type:** Metric selection

A taxi fleet runs dispatch radio over IP, playing one packet every 20 ms. Two links are measured over the same period.

| Link | Mean one-way delay | Gaps between arrivals |
|---|---:|---|
| P | 40 ms | every gap between 19 and 21 ms |
| Q | 40 ms | gaps ranging from 2 ms to 90 ms |

Both report the same mean delay. Which link will sound worse, and what is the measurement that shows it?

A. Neither; identical mean delay means identical call quality on both links
B. Link P, because a narrow spread means packets arrive in bursts the player cannot use
C. Link Q, because its higher mean delay makes conversation harder to sustain
D. Link Q, whose 88 ms spread between gaps is jitter; packets arrive too late for their slot

### 16. Four healthy links

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-performance
**Is Curriculum Based:** No
**Assessment type:** Loss compounding computation

A pipeline monitoring network reaches its control room over four links, each independently losing 2 per cent of packets. Every operator reports their own segment inside tolerance.

| Link | Loss |
|---|---:|
| 1 | 2% |
| 2 | 2% |
| 3 | 2% |
| 4 | 2% |

What is the end-to-end loss, and what is the shape of the relationship?

A. 8.00 per cent; individual link losses add along a path
B. 2.00 per cent; the path is only as lossy as its worst single link
C. 7.76 per cent; survival probabilities multiply, so the total is slightly under the sum
D. 0.16 per cent; the losses multiply, so the total is far below any single link

### 17. A hundred and twenty-five megabytes in the air

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-and-transport-layers
**Is Curriculum Based:** No
**Assessment type:** Bandwidth-delay product reasoning

A genome sequencing centre has a 10 Gbps intercontinental path to a collaborator and gets 80 Mbps on a single transfer. There is no loss and no queuing.

| Quantity | Value |
|---|---:|
| Path rate | 10 Gbps |
| Round-trip time | 100 ms |
| Sender's window | 1,000,000 bytes |

What explains the 80 Mbps, and what does the path actually hold?

A. The 100 ms round trip caps any single transfer at about 80 Mbps regardless of window
B. The provider is shaping the transfer to 80 Mbps; the path holds 1 MB in flight
C. The window is larger than the path can hold, so the surplus is discarded at the receiver
D. The window covers 1 MB of the 125 MB the path holds, so the sender stalls waiting

### 18. Four packets, three hops, and the answer is not twelve by accident

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-architecture-and-design
**Is Curriculum Based:** No
**Assessment type:** Pipelining computation

A toll plaza uploads four number-plate images across three hops to a central enforcement system. Each hop must receive a packet completely before forwarding it, and each takes 2 ms to send one. Propagation is negligible.

| Quantity | Value |
|---:|---:|
| Packets | 4 |
| Hops | 3 |
| Time per packet per hop | 2 ms |

When does the last packet finish arriving, and what principle sets that figure?

A. 12 ms; the first packet takes 3 hops and the remaining 3 follow one behind the other
B. 24 ms; every packet must independently cross every hop, so the times multiply out
C. 8 ms; all three hops work in parallel, so only the packet count matters
D. 6 ms; the hops pipeline perfectly, so only the first packet's journey is visible

### 19. Twenty-five megabits on a hundred-megabit link

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** network-monitoring-and-performance
**Is Curriculum Based:** No
**Assessment type:** Bottleneck identification

A hotel chain has complained to its provider that a nightly transfer runs at 25 Mbps. Its path crosses two links, and the shares below assume every flow on a link gets an equal part of it.

| Link | Capacity | Flows crossing it | Share per flow |
|---|---:|---:|---:|
| X | 100 Mbps | 4 | 25 Mbps |
| Y | 40 Mbps | 1 | 40 Mbps |

Which link is the bottleneck, and what should be done for this customer?

A. Y, because 40 Mbps is the lower capacity, so it must be the real constraint
B. Neither; 25 Mbps is below both capacities, so the limit is at an endpoint
C. X, because its share per flow is the smallest; reduce its flows or raise capacity
D. Both equally, because a path is limited by the sum of the shares along it

### 20. What the network is actually for

**Difficulty:** Advanced

**Subject:** Computer Networking
**Topic:** Networking Fundamentals
**Subtopic:** what-is-a-computer-network
**Is Curriculum Based:** No
**Assessment type:** Synthesis across the unit

An architecture practice in Ahmedabad costs two ways of giving 40 staff access to one high-end plotter and one shared model dataset.

| Option | What it requires | What it delivers |
|---|---|---|
| Standalone | 40 machines, one plotter moved between desks, dataset copied by hand | Each copy diverges; the plotter is idle most of the day and queued the rest |
| Networked | 40 machines, one plotter on the network, one dataset on a server | One authoritative copy; the plotter is reachable from every desk |

Both options buy the same 40 machines and the same one plotter. What does the network add, in the terms this unit uses?

A. Higher performance, since networked machines execute shared workloads faster than standalone ones
B. Resource sharing and a single authoritative copy, which is what a network exists to provide
C. Protection, since a server can restrict who reaches the dataset and the plotter
D. Nothing measurable; the hardware is identical, so the difference is purely administrative

---

## Instructor Key

### 1. B

Cable runs 1 and 2 join M1, M2 and M3; run 3 joins M4 and M5. Nothing joins the two groups, so only M4 can reach M5. Option A is the tempting one because M2 does sit between two cables and relaying is exactly what an intermediate machine appears to do — but M2's two cables both lead into the same group, and being connected to two things is not the same as bridging two networks. "On the network" is the phrase doing the damage: five machines in one room with cables is not automatically one network.

### 2. D

Only distance decides the class, and 900 m is inside the LAN boundary. The reasoning substitutes scale and speed for span, which is the single most common error with these four words. The classes exist because distance decides who owns the cable and whose permission is needed to change it — a plant fits inside one owner's fence line, which is why it stays a LAN no matter how many devices or how fast the core. Option A invents a user-count boundary that does not exist in any of the definitions.

### 3. A

A bus is one cable, and one cut separates the machines on either side of it — so the saving buys a failure that takes out many machines at once rather than one. Option C is the trap, and a good one: a star genuinely does concentrate risk in its central device, which is a real criticism of star topologies. But the question asks what the *bus* is trading, and the bus has no central device at all. Its single point of failure is the cable itself, which is exactly what the committee is proposing to buy less of.

### 4. C

A hub repeats every bit everywhere, so all eight ports share one collision domain and only one pair can transmit at a time. A switch gives each port its own domain, so four unrelated pairs can transmit simultaneously. The usable capacity rises because of that concurrency, not because any single port got faster — and option A is the tempting misreading, since "faster" is how the improvement feels to users. Switches do not compress frames or remove addresses; addresses are precisely what lets a switch forward selectively.

### 5. B

Both implementations are internally correct and still cannot talk, which isolates the variable: what was missing was not code quality but a shared, precise agreement on message format and ordering. That agreement is the protocol, and an informal design note is not one because it leaves room for two reasonable readings. Option D describes a workaround that sometimes happens in practice — one implementation becomes the de facto reference — but it produces a protocol nobody wrote down, which is how the problem recurs at the next revision.

### 6. A

The wrappers total 46 bytes and are paid once per message, not once per reading. Sending individually: 5,000 × 66 = 330,000 bytes per second. Batching ten readings: 500 messages of 200 + 46 = 246 bytes, which is 123,000 bytes per second. Option B is the tempting one for anyone who sees the saving and assumes the overhead disappears — it does not, it is amortised. The readings themselves still cost 100,000 bytes either way, and that floor is what makes the remaining 23,000 bytes the real overhead.

### 7. D

Circuit switching pays 400 ms of setup then 40,000,000 bits at 100 Mbps, another 400 ms: 800 ms. Packet switching sends 5,000 packets of 1,040 bytes, which with pipelining across three hops is about 416 ms. Option B correctly computes the circuit figure and then picks the wrong winner, which is the discrimination being tested. Option C quotes a figure from a shorter path and attributes the win partly to "no store-and-forward", but packet switching does store and forward at every hop — that cost is real and is already inside the 416 ms.

### 8. C

The first packet is accepted at 0 ms and begins sending, leaving at 10 ms. Packets 2 and 3 arrive at 1 and 2 ms and join the buffer, filling it to its capacity of 3. Packets 4, 5 and 6 arrive at 3, 4 and 5 ms, all before anything has departed, so all three are discarded. Option D is the near-miss for a student who reasons that a slot must free up during the burst — but the first departure is at 10 ms and the burst is over at 5 ms. The whole point is that the interface was never over-subscribed on average; it was over-subscribed for five milliseconds.

### 9. A

Two billion bytes is 16 billion bits, which over 200 seconds is 80 million bits per second, or 80 Mbps — 8 per cent of a 1 Gbps link. Option C quotes 80 in the right magnitude but in megabytes per second, and then computes a share against the link as though the units matched, which is the factor-of-eight error that produces most complaints about broadband. The link is quoted in bits and the backup in bytes, and the conversion has to happen before any share is computed.

### 10. B

Transmission is 1,500 × 8 bits at 1 Gbps, which is 0.012 ms. Propagation is 3,000 ÷ 200,000 seconds, which is 15 ms — more than a thousand times larger. Upgrading to 10 Gbps reduces the 0.012 to 0.0012, saving about 0.011 ms out of 15. Option C is the trap: it correctly identifies propagation as dominant and then applies the link upgrade to it anyway. Propagation is distance divided by the speed of light in glass, and the link rate appears in neither term.

### 11. C

No organisation controls the chain, and none needs to. Each network implements the same agreed protocols, so each one knows how to accept a datagram and hand it onward — which is precisely what "internetworking" names. Option B is the tempting one because a reserved end-to-end path is intuitively how you would guarantee delivery across four strangers, but that is circuit switching, and the internet deliberately does not work that way: no reservation is made and no organisation is asked for permission per transfer.

### 12. D

The ninth machine needs a link to each of the eight already present, and the table shows the cost curve: 6 links for 4 machines, 28 for 8, 36 for 9. Each addition costs more than the last because the new machine must reach everyone already there. Option C is the tempting one — links genuinely do serve two endpoints, and that factor of two is why the total is n(n−1)/2 rather than n(n−1). But it applies to the total, not to the marginal cost of one new machine, which is simply eight.

### 13. B

A router does not forward broadcasts; that is the property that makes it the boundary of a broadcast domain, and it is why the upstairs machines are untouched. Switches flood broadcasts out of every port, so `fl1-sw` and `fl2-sw` spread the flood rather than containing it. Replacing the router with a switch would let the flood through to the whole building. Option A is the trap: switches do learn addresses, and that learning genuinely reduces *unicast* flooding — but a broadcast has no specific destination to learn, so learning cannot help.

### 14. A

For the 1 KB request, path A takes 0.05 + 0.87 ms while path B takes 20 + 0.008 ms — A wins because almost all of B's time is propagation that the small request cannot amortise. For the 1 GB transfer, A takes about 800 seconds and B about 8 seconds, because now the rate is paid per byte and the 20 ms of propagation is paid once. Option B is the tempting one since B's rate is a hundred times higher, but a hundred times the rate does not help a transfer whose entire cost is the time to cross 4,000 km.

### 15. D

The means are identical, which is what makes the question worth asking: the mean is the statistic that hides this. Link Q's gaps range from 2 to 90 ms, an 88 ms spread, so packets regularly miss their 20 ms playout slot and are discarded as late. Option B has the right instinct about bursts but attaches it to the wrong link — P's gaps are all within 2 ms of the 20 ms ideal, which is as even as a network gets. Option C asserts a higher mean delay for Q that the table plainly contradicts.

### 16. C

Survival is 0.98 to the fourth power, which is 0.92237, so end-to-end loss is 7.76 per cent. Option A, the straight sum, is the intuitive answer and it is close — which is exactly why it is dangerous, because the approximation degrades as losses grow and nobody notices when it does. Option D applies multiplication to the losses rather than to the survival probabilities, inverting the relationship. The correct shape is that survivals multiply, so the total sits slightly below the sum for small losses and far below it for large ones.

### 17. D

The path holds 10 Gbps × 0.1 s ÷ 8, which is 125 MB in flight when fully occupied. A 1 MB window is under one per cent of that, so the sender exhausts its permission and waits 100 ms for an acknowledgement — giving 1,000,000 × 8 ÷ 0.1, exactly 80 Mbps. Option C inverts the relationship, treating the window as too large when it is far too small. Option A concedes the round trip as an unavoidable cap, which is the resigned conclusion this arithmetic exists to refute: a larger window fixes it entirely.

### 18. A

The first packet crosses three hops at 2 ms each, finishing at 6 ms. The remaining three follow one hop behind, each finishing 2 ms after the one before, so the last arrives at 12 ms — that is (4 + 3 − 1) × 2. Option B is the trap: 4 × 3 × 2 also equals 24 and follows from assuming each packet crosses the whole path alone, which is message switching, not packet switching. The overlap between packets is the entire advantage, and it is what turns a product into a sum.

### 19. C

The bottleneck is where this flow's share is smallest, not where the capacity is lowest. Link X has four times the capacity of Y but four flows on it, giving 25 Mbps per flow against Y's 40 — so X is the constraint even though it is the bigger link. Option A is the trap and it catches most people, because "bottleneck" and "slowest link" are used interchangeably in conversation. The fix follows from the diagnosis: reduce the number of flows on X or raise X's capacity. Upgrading Y would change nothing.

### 20. B

Both options buy identical hardware, which isolates what the network contributes: one plotter becomes reachable from forty desks instead of one at a time, and one dataset stays authoritative instead of splintering into forty diverging copies. That is resource sharing, and it is the reason networks are built. Option C names something a network does genuinely enable, and enables well — but protection is a consequence of having put the resource somewhere shared, not the reason for doing so. Option A claims a speed benefit the scenario does not contain; the machines run no faster for being connected.

---

## Question-Type Distribution

| Higher-order assessment family | Question numbers |
|---|---|
| Quantitative computation from a stated table | 6, 7, 9, 16, 17, 18 |
| Attribution of an effect to the right cause | 10, 13, 19 |
| Trade-off and selection judgment | 3, 14, 15 |
| Device and concept discrimination | 4, 11, 12 |
| Misconception correction | 1, 2 |
| Purpose and synthesis reasoning | 5, 8, 20 |

## Unit 1 Topic Coverage

| Unit 1 topic | Question numbers |
|---|---|
| 1 What a Computer Network Is and Why We Build Them | 1, 20 |
| 2 How Two Machines Exchange Information | 6, 20 |
| 3 Network Types — PAN, LAN, MAN and WAN | 2 |
| 4 Network Topologies and Their Trade-offs | 3, 12 |
| 5 Network Elements and Their Roles | 4, 13 |
| 6 Circuit, Message and Packet Switching | 7, 18 |
| 7 Packet-Switched Networks and Queues | 8, 18 |
| 8 Protocols, Standards and Internet Organizations | 5 |
| 9 The Internet and Internetworking | 11, 19 |
| 10 Network Performance Fundamentals | 9, 14, 19 |
| 11 Delay, Jitter, Loss and Bandwidth-Delay Product | 10, 15, 16, 17 |

## Difficulty and Answer-Key Balance

- Foundational: 5 questions (1–5)
- Intermediate: 10 questions (6–15)
- Advanced: 5 questions (16–20)
- Correct option A: 5 questions (3, 6, 9, 14, 18)
- Correct option B: 5 questions (1, 5, 10, 13, 20)
- Correct option C: 5 questions (4, 8, 11, 16, 19)
- Correct option D: 5 questions (2, 7, 12, 15, 17)
- Longest consecutive run of one correct letter: 1
