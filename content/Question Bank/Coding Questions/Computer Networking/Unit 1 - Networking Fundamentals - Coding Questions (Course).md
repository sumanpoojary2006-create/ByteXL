# Computer Networking - Unit 1 - Networking Fundamentals - Coding Questions (Course)

## Assessment specifications

- **Subject:** Computer Networking · Unit 1 · Networking Fundamentals
- **Taxonomy:** Subject `tactical`; topics and subtopics from the existing ByteXL networking slug list
- **Scope:** All 11 Unit 1 topics, covered across 10 evaluated programming questions
- **Design standard:** Every question gives the student a tool to build for a named situation, and the input is the data that situation produces — a hop table, a device chain, an arrival trace, a link list. No question asks for a bare formula applied to bare integers.
- **Evidence rule:** Every rate, distance, signal speed, header size, MTU and threshold needed to answer is stated in the question. Nothing has to be assumed.
- **Conventions:** Signal speed in fibre is 200,000 km per second, as taught in Unit 1. Transmission delay is packet size divided by link rate; propagation delay is distance divided by signal speed; queuing delay is the time to clear the packets already waiting.
- **Scope guard:** Unit 1 material only. The OSI and TCP/IP layer models, framing and error control, Ethernet and MAC, IP addressing and subnetting, routing, TCP mechanics and congestion control are excluded; they belong to later units.
- **Output policy:** Plain space-separated values and newlines. Real numbers carry a stated number of decimal places. Non-numeric tokens appear only where selecting or classifying is itself the concept being tested, and are named exactly in the Output Format.
- **Verification:** Every expected output below was produced by executing the reference solution, not written by hand.

| # | Question | Difficulty | Unit 1 topic | Taxonomy |
| - | -------- | ---------- | ------------ | -------- |
| 1 | Compare Topologies for Cost and Resilience | easy | 4 Network Topologies | `network-topologies-and-media` / `physical-vs-logical-topologies` |
| 2 | Classify Networks by the Distance They Span | easy | 1 What a Network Is · 3 PAN, LAN, MAN, WAN | `networking-fundamentals` / `network-classification-by-size` |
| 3 | Break a Path Down Into Its Four Delays | medium | 11 Delay, Jitter, Loss and BDP | `networking-fundamentals` / `network-architecture-and-design` |
| 4 | Settle the Circuit Versus Packet Argument | medium | 6 Circuit, Message and Packet Switching | `networking-fundamentals` / `evolution-of-computer-networks` |
| 5 | Find Where a Router Queue Starts Dropping | medium | 7 Packet-Switched Networks and Queues | `networking-fundamentals` / `network-architecture-and-design` |
| 6 | Separate Throughput From Goodput | medium | 10 Network Performance Fundamentals | `networking-fundamentals` / `network-architecture-and-design` |
| 7 | Count Collision and Broadcast Domains | medium | 5 Network Elements and Their Roles | `network-devices-and-infrastructure` / `bridges-and-switches` |
| 8 | Size the Window a Long Path Needs | hard | 11 Delay, Jitter, Loss and BDP | `networking-fundamentals` / `network-and-transport-layers` |
| 9 | Account for Every Byte of Encapsulation | hard | 2 How Machines Exchange Information · 8 Protocols and Standards | `networking-fundamentals` / `session-presentation-and-application-layers` |
| 10 | Fragment a Datagram Across an Internetwork | hard | 9 The Internet and Internetworking | `networking-fundamentals` / `network-and-transport-layers` |

---

## Question 1 - Compare Topologies for Cost and Resilience (easy)

A grape cold-storage in Nashik is wiring temperature sensors into its chambers, and the contractor and the operations manager have been arguing for a week. The contractor wants the least cable. The manager wants the monitoring to keep working when a rodent chews through one run, which has happened twice this season. Neither has put a number on either position.

Both arguments are really about the same two figures.

For `n` nodes the cabling cost is the number of links the topology needs, and the resilience is how many single link failures the topology can absorb while every node can still reach every other node.

| Topology | Links needed | Single link failures survived |
| -------- | ------------ | ----------------------------- |
| `bus` | 1 shared backbone | 0 — the cut splits the segment |
| `ring` | `n` | 1 — the ring becomes a line |
| `star` | `n - 1` | 0 — the cut isolates one node |
| `mesh` | `n * (n - 1) / 2` | `n - 2` — every node has `n - 1` neighbours |

Write the tool that prices the options and names the cheapest one that survives a cut.

### Input Format
- Line 1: an integer `n`, the number of nodes
- Line 2: a count followed by that many topology names to compare, each one of `bus`, `ring`, `star`, `mesh`

### Output Format
- One line per topology, in input order: the topology name, the links it needs, and the single link failures it survives
- A final line: the name of the cheapest topology that survives at least one link failure, or `NONE` if none of those compared does

### Constraints
- `2 <= n <= 1000`
- Between `1` and `4` topologies are compared, each named at most once

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `6 / 4 bus ring star mesh` | `bus 1 0 / ring 6 1 / star 5 0 / mesh 15 4 / ring` |
| 2 | `2 / 1 ring` | `ring 2 1 / ring` |
| 3 | `3 / 1 mesh` | `mesh 3 1 / mesh` |
| 4 | `5 / 2 bus star` | `bus 1 0 / star 4 0 / NONE` |
| 5 | `4 / 4 mesh ring star bus` | `mesh 6 2 / ring 4 1 / star 3 0 / bus 1 0 / ring` |
| 6 | `10 / 3 ring mesh star` | `ring 10 1 / mesh 45 8 / star 9 0 / ring` |
| 7 | `50 / 4 bus star ring mesh` | `bus 1 0 / star 49 0 / ring 50 1 / mesh 1225 48 / ring` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(n, topologies):
    rows = []
    for t in topologies:
        if t == "bus":
            links, tol = 1, 0
        elif t == "ring":
            links, tol = n, 1
        elif t == "star":
            links, tol = n - 1, 0
        else:
            links, tol = n * (n - 1) // 2, n - 2
        rows.append((t, links, tol))
    resilient = [r for r in rows if r[2] >= 1]
    best = min(resilient, key=lambda r: r[1])[0] if resilient else "NONE"
    return rows, best


n = int(input())
topologies = input().split()[1:]
rows, best = solution(n, topologies)
for name, links, tol in rows:
    print(name, links, tol)
print(best)
```

---

## Question 2 - Classify Networks by the Distance They Span (easy)

A logistics operator in Bhiwandi is renewing its insurance, and the underwriter will not quote until every network on the books is classified by the distance it spans. The reason is not technical: distance decides whether the operator owns the cable outright, rents it from a city carrier, or leases it from a national one — and each carries a different liability when it fails.

The classes are defined purely by distance. Neither the number of machines nor the link rate enters into it.

| Class | Greatest distance spanned |
| ----- | ------------------------- |
| `PAN` | up to and including 10 metres |
| `LAN` | more than 10 and up to 1,000 metres |
| `MAN` | more than 1,000 and up to 50,000 metres |
| `WAN` | more than 50,000 metres |

Write the classifier.

### Input Format
- Line 1: an integer `n`, the number of networks
- Next `n` lines: a network name and the greatest distance it spans, in metres

### Output Format
- One line per network, in input order: the network name and its class
- A final line: four integers — how many networks fell into `PAN`, `LAN`, `MAN` and `WAN`, in that order

### Constraints
- `1 <= n <= 10000`
- `0 <= distance <= 40000000`
- Network names are lowercase letters, digits and underscores, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / scanner_pan 3 / depot_wifi 400 / city_metro 32000 / national_ring 1800000` | `scanner_pan PAN / depot_wifi LAN / city_metro MAN / national_ring WAN / 1 1 1 1` |
| 2 | `1 / solo 1` | `solo PAN / 1 0 0 0` |
| 3 | `1 / solo 10` | `solo PAN / 1 0 0 0` |
| 4 | `1 / solo 11` | `solo LAN / 0 1 0 0` |
| 5 | `4 / a 1000 / b 1001 / c 50000 / d 50001` | `a LAN / b MAN / c MAN / d WAN / 0 1 2 1` |
| 6 | `6 / handheld 2 / dock 250 / yard 900 / township 12000 / state_ring 480000 / subsea 9000000` | `handheld PAN / dock LAN / yard LAN / township MAN / state_ring WAN / subsea WAN / 1 2 1 2` |
| 7 | `5 / p 0 / q 10 / r 1000 / s 50000 / t 1000000` | `p PAN / q PAN / r LAN / s MAN / t WAN / 2 1 1 1` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(nets):
    out = []
    counts = {"PAN": 0, "LAN": 0, "MAN": 0, "WAN": 0}
    for name, span in nets:
        if span <= 10:
            c = "PAN"
        elif span <= 1000:
            c = "LAN"
        elif span <= 50000:
            c = "MAN"
        else:
            c = "WAN"
        counts[c] += 1
        out.append((name, c))
    return out, counts


n = int(input())
nets = []
for _ in range(n):
    name, span = input().split()
    nets.append((name, int(span)))
rows, counts = solution(nets)
for name, c in rows:
    print(name, c)
print(counts["PAN"], counts["LAN"], counts["MAN"], counts["WAN"])
```

---

## Question 3 - Break a Path Down Into Its Four Delays (medium)

Traders at a Mumbai brokerage report that order confirmations arrive late, and the network team's dashboard shows every link on the path under 30 per cent utilised. A vendor has offered to sell them a faster link. Before anyone signs, somebody has to say where the milliseconds are actually going.

A packet crossing one hop spends time in four separate ways, and each is fixed by a different thing — packet size, distance, the router's own work, and how many packets were already waiting. Upgrading the wrong one changes nothing. The queuing figure matters separately, because it is the part that varies packet to packet, and that variation is jitter.

```text
transmission delay = packet bits / link rate
propagation delay  = distance / 200,000 km per second
processing delay   = given per hop
queuing delay      = packets already waiting * transmission delay of one packet

hop total = transmission + propagation + processing + queuing
```

Write the breakdown tool.

### Input Format
- Line 1: an integer, the packet size in bytes
- Line 2: an integer `n`, the number of hops
- Next `n` lines: the hop name, its link rate in Mbps, its length in kilometres, its processing delay in microseconds, and the number of packets already waiting in its queue

### Output Format
- Line 1: the total delay at each hop in milliseconds, in input order, each to exactly 3 decimal places
- Line 2: the one-way total, the round-trip total, and the part of the one-way total that was queuing, each in milliseconds to exactly 3 decimal places

### Constraints
- `1 <= n <= 100`
- `1 <= packet size <= 65535` bytes
- `0.001 <= link rate <= 400000` Mbps, `0 <= length <= 40000` km
- `0 <= processing delay <= 100000` microseconds, `0 <= packets waiting <= 1000`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1500 / 4 / wifi 100 0.02 50 0 / router 1000 0.01 10 0 / isp 100 15 20 3 / core 10000 840 100 12` | `0.170 0.022 0.575 4.316 / 5.083 10.165 0.374` |
| 2 | `1500 / 1 / only 100 0 0 0` | `0.120 / 0.120 0.240 0.000` |
| 3 | `64 / 1 / short 1000 1 0 0` | `0.006 / 0.006 0.011 0.000` |
| 4 | `1500 / 2 / a 100 0 0 0 / b 100 0 0 1` | `0.120 0.240 / 0.360 0.720 0.120` |
| 5 | `1500 / 1 / long 10 2000 0 0` | `11.200 / 11.200 22.400 0.000` |
| 6 | `9000 / 3 / edge 1000 0.5 5 2 / metro 10000 45 15 1 / subsea 100000 11000 200 0` | `0.224 0.254 55.201 / 55.679 111.357 0.151` |
| 7 | `40 / 5 / h1 1 1 1 1 / h2 1 1 1 1 / h3 1 1 1 1 / h4 1 1 1 1 / h5 1 1 1 1` | `0.646 0.646 0.646 0.646 0.646 / 3.230 6.460 1.600` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
SPEED = 200_000  # km per second in fibre


def solution(packet_bytes, hops):
    bits = packet_bytes * 8
    totals = []
    queue_total = 0.0
    for _name, mbps, km, proc_us, queued in hops:
        transmit = bits / (mbps * 1_000_000) * 1000
        propagate = km / SPEED * 1000
        process = proc_us / 1000
        queue = queued * transmit
        queue_total += queue
        totals.append(transmit + propagate + process + queue)
    one_way = sum(totals)
    return totals, one_way, 2 * one_way, queue_total


packet_bytes = int(input())
n = int(input())
hops = []
for _ in range(n):
    p = input().split()
    hops.append((p[0], float(p[1]), float(p[2]), float(p[3]), int(p[4])))
totals, one_way, rtt, queued = solution(packet_bytes, hops)
print(" ".join(f"{t:.3f}" for t in totals))
print(f"{one_way:.3f} {rtt:.3f} {queued:.3f}")
```

---

## Question 4 - Settle the Circuit Versus Packet Argument (medium)

A diagnostics chain moves MRI studies from its scanning centres to a central reporting unit every night, and the carrier has quoted two products: a circuit reserved before each transfer, or ordinary packet delivery over the link already installed. The contract runs three years and nobody has costed either option against the studies actually being sent.

The argument is really about two costs — the setup paid once, and the store-and-forward paid at every hop.

Under circuit switching the path is reserved first, then the whole message flows end to end at the link rate with no per-hop delay. Under packet switching there is no setup, but every hop must receive a packet completely before forwarding it, so the first packet's journey and the remaining packets overlap.

```text
circuit time = setup time + (message bits / link rate)

packets      = ceil(message bytes / payload bytes)
one packet   = (payload + header) bits / link rate
packet time  = (packets + hops - 1) * one packet
```

Write the tool that reports both and names the winner.

### Input Format
- One line with six values: the message size in bytes, the number of hops, the link rate in Mbps, the circuit setup time in milliseconds, the payload bytes per packet, and the header bytes per packet

### Output Format
- Line 1: the circuit-switched time and the packet-switched time in milliseconds, each to exactly 3 decimal places
- Line 2: the number of packets the message becomes, then `CIRCUIT` if circuit switching is faster, `PACKET` if packet switching is, or `TIE` if the two are equal

### Constraints
- `1 <= message size <= 100000000` bytes
- `1 <= hops <= 64`
- `0.001 <= link rate <= 100000` Mbps
- `0 <= setup time <= 100000` ms
- `1 <= payload <= 65535` bytes, `0 <= header <= 128` bytes

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1000000 4 100 250 1000 40` | `330.000 83.450 / 1000 PACKET` |
| 2 | `1000 1 10 0 1000 0` | `0.800 0.800 / 1 TIE` |
| 3 | `1000 1 10 5 1000 0` | `5.800 0.800 / 1 PACKET` |
| 4 | `500000 3 10 100 500 20` | `500.000 416.832 / 1000 PACKET` |
| 5 | `100 10 100 0 10 0` | `0.008 0.015 / 10 CIRCUIT` |
| 6 | `10000000 6 1000 500 1460 40` | `580.000 82.260 / 6850 PACKET` |
| 7 | `1024 2 1 1000 128 8` | `1008.192 9.792 / 8 PACKET` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <math.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
import math


def solution(msg_bytes, hops, mbps, setup_ms, payload, header):
    rate = mbps * 1_000_000
    circuit = setup_ms + (msg_bytes * 8) / rate * 1000
    packets = math.ceil(msg_bytes / payload)
    one_packet = ((payload + header) * 8) / rate * 1000
    packet = (packets + hops - 1) * one_packet
    if circuit < packet:
        verdict = "CIRCUIT"
    elif packet < circuit:
        verdict = "PACKET"
    else:
        verdict = "TIE"
    return circuit, packet, packets, verdict


values = input().split()
msg_bytes, hops = int(values[0]), int(values[1])
mbps, setup_ms = float(values[2]), float(values[3])
payload, header = int(values[4]), int(values[5])
circuit, packet, packets, verdict = solution(msg_bytes, hops, mbps, setup_ms, payload, header)
print(f"{circuit:.3f} {packet:.3f}")
print(packets, verdict)
```

---

## Question 5 - Find Where a Router Queue Starts Dropping (medium)

A payment gateway fails a run of transactions in the first ninety seconds of every flash sale, and the operations team cannot find a saturated link anywhere — every interface graph shows headroom for the whole window. They have a capture of arrival times at the one interface the traffic funnels through.

A buffer that is full does not delay the next packet; it discards it. That is what packet loss is on a link that looks uncongested on a five-minute average, and it is why "the link was only 40 per cent utilised" is not a defence.

The interface sends one packet every `S` milliseconds and can hold `C` packets that are waiting or in service. When a packet arrives, any packet whose departure time has already passed is gone. If `C` packets are still in the system, the arriving packet is dropped; otherwise it is accepted and leaves `S` milliseconds after the interface becomes free.

Write the analysis tool.

### Input Format
- Line 1: three integers — the buffer capacity in packets, the service time per packet in milliseconds, and the number of arrivals
- Line 2: that many integers, the arrival times in milliseconds, in non-decreasing order

### Output Format
- Line 1: three integers — packets accepted, packets dropped, and the greatest number of packets in the system at any moment
- Line 2: the time in milliseconds at which the last accepted packet finished being sent, to exactly 1 decimal place

### Constraints
- `1 <= capacity <= 1000`
- `1 <= service time <= 1000` ms
- `1 <= arrivals <= 10000`
- `0 <= arrival time <= 1000000` ms, given in non-decreasing order

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 10 6 / 0 1 2 3 4 5` | `3 3 3 / 30.0` |
| 2 | `1 5 1 / 0` | `1 0 1 / 5.0` |
| 3 | `1 5 3 / 0 1 2` | `1 2 1 / 5.0` |
| 4 | `2 10 4 / 0 0 0 0` | `2 2 2 / 20.0` |
| 5 | `5 10 5 / 0 100 200 300 400` | `5 0 1 / 410.0` |
| 6 | `2 4 8 / 0 1 2 3 20 21 22 23` | `4 4 2 / 28.0` |
| 7 | `4 1 10 / 0 0 0 0 0 0 0 0 0 0` | `4 6 4 / 4.0` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(capacity, service_ms, arrivals):
    in_system = []
    accepted = dropped = peak = 0
    next_free = 0.0
    last_departure = 0.0
    for t in arrivals:
        in_system = [d for d in in_system if d > t]
        if len(in_system) >= capacity:
            dropped += 1
            continue
        start = max(t, next_free)
        depart = start + service_ms
        next_free = depart
        in_system.append(depart)
        accepted += 1
        peak = max(peak, len(in_system))
        last_departure = max(last_departure, depart)
    return accepted, dropped, peak, last_departure


capacity, service_ms, n = map(int, input().split())
arrivals = list(map(int, input().split()))
accepted, dropped, peak, last = solution(capacity, service_ms, arrivals)
print(accepted, dropped, peak)
print(f"{last:.1f}")
```

---

## Question 6 - Separate Throughput From Goodput (medium)

A post-production house in Chennai ships the day's rushes to a grading suite every evening, and three different numbers are in play: the rate the link was sold at, the rate the engineers see on the dashboard, and the rate the client's own download manager reports. The client has started quoting the third one in emails.

Bandwidth is what the link can carry, throughput is what actually crossed it, and goodput is the part of that the application asked for. The gap has two causes and they compound: every packet carries headers nobody asked for, and every retransmitted packet carries its payload across the link a second time.

```text
packets        = ceil(file bytes / payload bytes)
packets sent   = packets + retransmitted packets
bytes on wire  = packets sent * (payload + header)

throughput Mbps = bytes on wire * 8 / seconds / 1,000,000
goodput Mbps    = file bytes    * 8 / seconds / 1,000,000
utilisation %   = throughput / link rate * 100
```

Write the reporting tool.

### Input Format
- One line with six values: the link rate in Mbps, the file size in bytes, the payload bytes per packet, the header bytes per packet, the number of packets that had to be retransmitted, and the elapsed time in seconds

### Output Format
- Line 1: the number of packets the file becomes
- Line 2: the throughput and goodput in Mbps, each to exactly 3 decimal places, then the link utilisation as a percentage to exactly 2 decimal places

### Constraints
- `0.001 <= link rate <= 100000` Mbps
- `1 <= file size <= 1000000000` bytes
- `1 <= payload <= 65535` bytes, `0 <= header <= 128` bytes
- `0 <= retransmitted <= 1000000`
- `0.001 <= elapsed <= 100000` seconds
- The file size is a whole multiple of the payload size, so every packet is full

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `100 10000000 1460 40 500 1.0` | `6850 / 88.200 80.000 88.20` |
| 2 | `10 1000 1000 0 0 1.0` | `1 / 0.008 0.008 0.08` |
| 3 | `10 1000 1000 0 1 1.0` | `1 / 0.016 0.008 0.16` |
| 4 | `1000 100000000 1460 40 0 1.0` | `68494 / 821.928 800.000 82.19` |
| 5 | `100 10000000 1460 40 0 2.0` | `6850 / 41.100 40.000 41.10` |
| 6 | `50 5000000 500 60 2000 1.5` | `10000 / 35.840 26.667 71.68` |
| 7 | `1 125000 1000 24 0 1.024` | `125 / 1.000 0.977 100.00` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <math.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
import math


def solution(link_mbps, file_bytes, payload, header, retransmits, seconds):
    packets = math.ceil(file_bytes / payload)
    sent = packets + retransmits
    wire_bytes = sent * (payload + header)
    throughput = wire_bytes * 8 / seconds / 1_000_000
    goodput = file_bytes * 8 / seconds / 1_000_000
    utilisation = throughput / link_mbps * 100
    return packets, throughput, goodput, utilisation


v = input().split()
link_mbps, file_bytes = float(v[0]), int(v[1])
payload, header = int(v[2]), int(v[3])
retransmits, seconds = int(v[4]), float(v[5])
packets, throughput, goodput, utilisation = solution(
    link_mbps, file_bytes, payload, header, retransmits, seconds)
print(packets)
print(f"{throughput:.3f} {goodput:.3f} {utilisation:.2f}")
```

---

## Question 7 - Count Collision and Broadcast Domains (medium)

A textile mill in Tiruppur has loom controllers wired through whatever was cheapest across thirty years of expansion, and a diagnostic laptop plugged in at the wrong end of the floor can stall a shift. The plant engineer has the chain of boxes sitting between the two ends and needs to know what is genuinely shared with what.

A hub repeats every bit out of every port, so the segments on either side of it are one shared collision domain. A switch gives each port its own collision domain but still floods a broadcast to all of them. A router does not forward broadcasts at all, so it is the only one of the three that splits a broadcast domain.

```text
links in the chain  = number of devices + 1
collision domains   = links - number of hubs
broadcast domains   = number of routers + 1
```

Write the audit tool.

### Input Format
- Line 1: an integer `n`, the number of devices in the chain between the two hosts
- Next `n` lines: a device name and its type, one of `hub`, `switch`, `router`, in the order the chain runs

### Output Format
- One line: two integers — the number of collision domains and the number of broadcast domains.

### Constraints
- `1 <= n <= 1000`
- Device names are lowercase letters and digits, at most 20 characters
- Every device sits between exactly two links in the chain

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / h1 hub / s1 switch / r1 router` | `3 2` |
| 2 | `1 / s1 switch` | `2 1` |
| 3 | `1 / h1 hub` | `1 1` |
| 4 | `1 / r1 router` | `2 2` |
| 5 | `4 / h1 hub / h2 hub / h3 hub / h4 hub` | `1 1` |
| 6 | `5 / s1 switch / r1 router / s2 switch / r2 router / s3 switch` | `6 3` |
| 7 | `6 / h1 hub / s1 switch / h2 hub / r1 router / h3 hub / s2 switch` | `4 2` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(devices):
    links = len(devices) + 1
    hubs = sum(1 for _name, t in devices if t == "hub")
    routers = sum(1 for _name, t in devices if t == "router")
    return links - hubs, routers + 1


n = int(input())
devices = []
for _ in range(n):
    name, kind = input().split()
    devices.append((name, kind))
print(*solution(devices))
```

---

## Question 8 - Size the Window a Long Path Needs (hard)

A seismic survey company pulls recorded data from vessels off three coasts back to its processing centre. Every link is a gigabit, the invoices confirm it, and every transfer runs at a few megabits. There is no packet loss on any of them, and the provider has offered to sell more bandwidth.

A sender does not stop after each packet to wait for an acknowledgement — it keeps sending — so the amount it will leave unacknowledged decides how much of the path it can keep occupied. That amount is the window; the amount the path can hold is the bandwidth-delay product, the rate multiplied by the round-trip time. When the window is the smaller of the two, the sender runs out of permission before the first acknowledgement returns and the link sits idle no matter how fast it is.

```text
bandwidth-delay product (bytes) = link rate * round-trip time / 8

achieved rate = min(window bytes * 8 / round-trip time, link rate)
utilisation % = achieved rate / link rate * 100
```

Write the planning tool.

### Input Format
- Line 1: three values — the link rate in Mbps, the sender's window in bytes, and an integer `n`, the number of destinations
- Next `n` lines: a destination name and its round-trip time in milliseconds

### Output Format
- One line per destination, in input order: the name, the bandwidth-delay product in bytes rounded to the nearest whole byte, the achieved rate in Mbps to exactly 3 decimal places, and the link utilisation as a percentage to exactly 2 decimal places
- A final line: the name of the destination with the lowest utilisation. If two tie, report the one that is alphabetically first.

### Constraints
- `0.001 <= link rate <= 100000` Mbps
- `1 <= window <= 1000000000` bytes
- `1 <= n <= 1000`
- `0.001 <= round-trip time <= 100000` ms
- Destination names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1000 65536 3 / mumbai 2 / london 140 / sydney 280` | `mumbai 250000 262.144 26.21 / london 17500000 3.745 0.37 / sydney 35000000 1.872 0.19 / sydney` |
| 2 | `10 1250 1 / local 1` | `local 1250 10.000 100.00 / local` |
| 3 | `100 1000000 1 / near 1` | `near 12500 100.000 100.00 / near` |
| 4 | `1000 65536 2 / a 140 / b 140` | `a 17500000 3.745 0.37 / b 17500000 3.745 0.37 / a` |
| 5 | `100 12500 3 / p 1 / q 10 / r 100` | `p 12500 100.000 100.00 / q 125000 10.000 10.00 / r 1250000 1.000 1.00 / r` |
| 6 | `10000 1048576 3 / edge 1 / region 30 / global 300` | `edge 1250000 8388.608 83.89 / region 37500000 279.620 2.80 / global 375000000 27.962 0.28 / global` |
| 7 | `1 125000 2 / slow 1000 / fast 1` | `slow 125000 1.000 100.00 / fast 125 1.000 100.00 / fast` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(link_mbps, window_bytes, dests):
    rate = link_mbps * 1_000_000
    rows = []
    for name, rtt_ms in dests:
        rtt_s = rtt_ms / 1000
        bdp = rate * rtt_s / 8
        achieved = min(window_bytes * 8 / rtt_s, rate) / 1_000_000
        util = achieved / link_mbps * 100
        rows.append((name, bdp, achieved, util))
    worst = min(rows, key=lambda r: (r[3], r[0]))[0]
    return rows, worst


header = input().split()
link_mbps = float(header[0])
window_bytes = int(header[1])
n = int(header[2])
dests = []
for _ in range(n):
    name, rtt = input().split()
    dests.append((name, float(rtt)))
rows, worst = solution(link_mbps, window_bytes, dests)
for name, bdp, achieved, util in rows:
    print(f"{name} {bdp:.0f} {achieved:.3f} {util:.2f}")
print(worst)
```

---

## Question 9 - Account for Every Byte of Encapsulation (hard)

A water utility is billed by its telemetry provider on bytes delivered, and the invoice for 30,000 smart meters reporting one reading each is several times what the readings themselves amount to. Nobody disputes the meter count, and the provider will not itemise further.

Two machines do not exchange application data; they exchange frames containing that data wrapped in layer after layer of headers, each added by a protocol that needs somewhere to write what it knows. On small messages those headers can be most of what crosses the link. What the utility needs is the size after each layer, the share of the final frame that is actually a reading, and the first layer at which the frame stops fitting the link it has to cross.

```text
size after a layer = size before it + that layer's header + that layer's trailer
efficiency %       = original payload / final size * 100
```

A layer whose resulting size exceeds its own maximum transmission unit cannot send the frame as one piece.

Write the accounting tool.

### Input Format
- Line 1: an integer, the application payload in bytes
- Line 2: an integer `n`, the number of layers
- Next `n` lines: the layer name, its header bytes, its trailer bytes, and its maximum transmission unit in bytes, ordered from the topmost layer downward

### Output Format
- Line 1: the size in bytes after each layer has been added, in input order
- Line 2: the efficiency as a percentage to exactly 2 decimal places, then the name of the first layer whose size exceeds its own maximum transmission unit, or `NONE` if every layer fits

### Constraints
- `1 <= payload <= 100000` bytes
- `1 <= n <= 10`
- `0 <= header, trailer <= 1000` bytes
- `1 <= maximum transmission unit <= 100000` bytes
- Layer names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1400 / 3 / tcp 20 0 65535 / ip 20 0 65535 / ethernet 14 4 1518` | `1420 1440 1458 / 96.02 NONE` |
| 2 | `100 / 1 / ethernet 14 4 1518` | `118 / 84.75 NONE` |
| 3 | `1500 / 1 / ethernet 14 4 1518` | `1518 / 98.81 NONE` |
| 4 | `1000 / 4 / http 200 0 100000 / tcp 20 0 65535 / ip 20 0 65535 / ethernet 14 4 1518` | `1200 1220 1240 1258 / 79.49 NONE` |
| 5 | `1 / 3 / a 0 0 1 / b 0 0 1 / c 0 0 1` | `1 1 1 / 100.00 NONE` |
| 6 | `1480 / 3 / udp 8 0 65535 / ip 20 0 65535 / ethernet 14 4 1518` | `1488 1508 1526 / 96.99 ethernet` |
| 7 | `9000 / 3 / tcp 20 0 65535 / ip 20 0 65535 / ethernet 14 4 1518` | `9020 9040 9058 / 99.36 ethernet` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(payload, layers):
    size = payload
    sizes = []
    first_over = "NONE"
    for name, hdr, trl, mtu in layers:
        size = size + hdr + trl
        sizes.append(size)
        if size > mtu and first_over == "NONE":
            first_over = name
    return sizes, payload / size * 100, first_over


payload = int(input())
n = int(input())
layers = []
for _ in range(n):
    p = input().split()
    layers.append((p[0], int(p[1]), int(p[2]), int(p[3])))
sizes, efficiency, over = solution(payload, layers)
print(" ".join(map(str, sizes)))
print(f"{efficiency:.2f} {over}")
```

---

## Question 10 - Fragment a Datagram Across an Internetwork (hard)

A bank put an encrypted tunnel between its branch routers and head office over a weekend, and the packet counters at head office roughly doubled by Monday. The volume of business did not change. The security team wants to know whether the tunnel accounts for it before anyone rolls the change back.

An internetwork is many networks, built by different people at different times, and they do not agree on how large a datagram may be. A link that cannot carry one whole splits it, and the pieces are not reassembled until they reach the destination — so crossing a second, narrower link splits the pieces again. Each fragment carries a full header of its own, and the payload each one carries must be a multiple of 8 bytes except for the last piece of a split.

```text
room for payload on a link = floor((link MTU - header) / 8) * 8

a fragment larger than that room splits into pieces of exactly that size,
plus a final smaller piece if anything is left over

fragments are never reassembled in transit, so later links split the pieces again
```

Write the tool.

### Input Format
- Line 1: three integers — the original datagram size in bytes including its header, the header size in bytes, and the number of links on the path
- Next `n` lines: a link name and its maximum transmission unit in bytes, in the order the path crosses them

### Output Format
- One line: two integers — the number of fragments that arrive at the destination, and the total bytes transmitted on the final link including every fragment's header.

### Constraints
- `21 <= datagram size <= 65535` bytes
- `20 <= header <= 60` bytes
- `1 <= number of links <= 20`
- `header + 8 <= maximum transmission unit <= 65535` bytes

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4000 20 2 / ethernet 1500 / tunnel 576` | `8 4140` |
| 2 | `100 20 1 / ethernet 1500` | `1 100` |
| 3 | `1500 20 1 / ethernet 1500` | `1 1500` |
| 4 | `1501 20 1 / ethernet 1500` | `2 1521` |
| 5 | `4000 20 1 / ethernet 1500` | `3 4040` |
| 6 | `9000 20 3 / jumbo 9000 / ethernet 1500 / pppoe 1492` | `14 9260` |
| 7 | `65535 20 2 / ethernet 1500 / tunnel 1400` | `89 67295` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(total_bytes, header, links):
    payloads = [total_bytes - header]
    for _name, mtu in links:
        room = ((mtu - header) // 8) * 8
        nxt = []
        for p in payloads:
            if p <= room:
                nxt.append(p)
            else:
                whole, rest = divmod(p, room)
                nxt.extend([room] * whole)
                if rest:
                    nxt.append(rest)
        payloads = nxt
    return len(payloads), sum(payloads) + len(payloads) * header


total_bytes, header, n = map(int, input().split())
links = []
for _ in range(n):
    name, mtu = input().split()
    links.append((name, int(mtu)))
print(*solution(total_bytes, header, links))
```
