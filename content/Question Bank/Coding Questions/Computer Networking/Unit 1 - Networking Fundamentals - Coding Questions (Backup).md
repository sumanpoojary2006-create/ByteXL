# Computer Networking - Unit 1 - Networking Fundamentals - Coding Questions (Backup)

## Assessment specifications

- **Subject:** Computer Networking · Unit 1 · Networking Fundamentals
- **Taxonomy:** Subject `tactical`; topics and subtopics from the existing ByteXL networking slug list
- **Scope:** All 11 Unit 1 topics across 20 questions. Every computational pattern is distinct from the 10 course questions and from every other question here.
- **Design standard:** Every question gives the student a tool to build for a named situation, and the input is the data that situation produces — a link list, an arrival trace, a forwarding table, a capability table, a path graph.
- **Evidence rule:** Every rate, distance, signal speed, threshold, loss figure and capacity needed to answer is stated in the question.
- **Conventions:** Signal speed in fibre is 200,000 km per second, as taught in Unit 1.
- **Scope guard:** Unit 1 material only. The OSI and TCP/IP layer models, framing and error control, Ethernet and MAC, IP addressing and subnetting, routing protocols, TCP mechanics and congestion control are excluded.
- **Output policy:** Plain space-separated values and newlines. Real numbers carry a stated number of decimal places. Non-numeric tokens appear only where selecting or validating is itself the concept, and are named exactly in the Output Format.
- **Verification:** Every expected output below was produced by executing the reference solution.

### Starter code shown to students

The same four-language block is attached to every question in this file.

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

| # | Question | Difficulty | Unit 1 topic | Pattern |
| - | -------- | ---------- | ------------ | ------- |
| 1 | Count the Pairs That Can Actually Talk | easy | 1 What a Network Is | connected components |
| 2 | Price a Link by the Distance It Spans | easy | 3 PAN, LAN, MAN, WAN | tiered rate lookup |
| 3 | Negotiate the Speed of Every Link | easy | 5 Network Elements | set intersection and maximum |
| 4 | Convert Between Link Rate and Download Time | easy | 10 Performance Fundamentals | unit conversion |
| 5 | Measure Jitter From Arrival Timestamps | easy | 11 Delay, Jitter, Loss and BDP | inter-arrival spread |
| 6 | Find the Diameter of a Topology | medium | 4 Network Topologies | breadth-first eccentricity |
| 7 | Validate a Handshake Against Its Specification | medium | 2 How Machines Exchange Information | sequence validation |
| 8 | Time a Message Across Uneven Hops | medium | 6 Circuit, Message and Packet Switching | store-and-forward summation |
| 9 | Apply Little's Law to a Set of Interfaces | medium | 7 Packet-Switched Networks and Queues | queueing relationship |
| 10 | Compound the Loss Along a Path | medium | 11 Delay, Jitter, Loss and BDP | probability product |
| 11 | Choose the Lowest Protocol Version That Works | medium | 8 Protocols, Standards and Organizations | capability subset search |
| 12 | Count the Networks a Datagram Crosses | medium | 9 The Internet and Internetworking | shortest path in a graph |
| 13 | Report Latency Percentiles, Not the Average | medium | 10 Performance Fundamentals | order statistics |
| 14 | Watch a Switch Learn Its Forwarding Table | medium | 5 Network Elements | table learning simulation |
| 15 | Divide an Uplink Between Sites | medium | 3 PAN, LAN, MAN, WAN | per-site then per-user division |
| 16 | Size a Jitter Buffer for a Voice Stream | hard | 11 Delay, Jitter, Loss and BDP | lateness against a playout schedule |
| 17 | Police a Burst With a Token Bucket | hard | 7 Packet-Switched Networks and Queues | token accumulation |
| 18 | Pipeline Packets Across Uneven Hops | hard | 6 Switching · 7 Queues | two-dimensional store-and-forward |
| 19 | Find Each Flow's Bottleneck Link | hard | 10 Performance Fundamentals | per-link fair share and minimum |
| 20 | Pick a Path for Latency, and One for Throughput | hard | 9 Internetworking · 11 Delay and BDP | two-objective path comparison |

---

## Question 1 - Count the Pairs That Can Actually Talk (easy)

A district co-operative bank moved its back office over a weekend, and on Monday two branch terminals could not reach the shared printer while the rest could. The cabling contractor insists everything is "on the network". The IT officer has the list of cable runs and nothing else.

A network exists so that machines can share what they have. A room full of computers with no cable between them is not a network, and a room with cables between only some of them is several networks pretending to be one.

An administrator inheriting an undocumented lab has a list of the direct cable runs and wants to know what the room actually adds up to: how many separate islands there are, how big the largest one is, and how many pairs of machines can reach each other at all — because that last number is the only one that measures what the network is for.

Write the audit tool. A machine can reach another if a chain of cables connects them, however long.

### Input Format
- Line 1: two integers — the number of machines, numbered 1 upward, and the number of cable runs
- Next lines: two machine numbers joined by one cable run

### Output Format
- One line: three integers — the number of separate islands, the number of machines in the largest island, and the number of machine pairs that can reach each other.

### Constraints
- `1 <= machines <= 100000`, `0 <= cable runs <= 200000`
- A cable run may be listed more than once, and both ends are always valid machine numbers

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `5 3 / 1 2 / 2 3 / 4 5` | `2 3 4` |
| 2 | `1 0` | `1 1 0` |
| 3 | `2 0` | `2 1 0` |
| 4 | `2 1 / 1 2` | `1 2 1` |
| 5 | `6 3 / 1 2 / 3 4 / 5 6` | `3 2 3` |
| 6 | `4 6 / 1 2 / 1 3 / 1 4 / 2 3 / 2 4 / 3 4` | `1 4 6` |
| 7 | `8 4 / 1 2 / 2 3 / 3 1 / 7 8` | `5 3 4` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(n, edges):
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    sizes = {}
    for m in range(1, n + 1):
        r = find(m)
        sizes[r] = sizes.get(r, 0) + 1
    pairs = sum(s * (s - 1) // 2 for s in sizes.values())
    return len(sizes), max(sizes.values()), pairs


n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
print(*solution(n, edges))
```

---

## Question 2 - Price a Link by the Distance It Spans (easy)

A sugar mill group is budgeting links to its cane collection centres for the coming season, and the quotes came back with three different per-kilometre rates and no explanation of which applies where.

The reason PAN, LAN, MAN and WAN are different words is not technical elegance — it is who owns the cable. Inside a building you lay your own and the cost is one-off. Across a city you are renting from somebody, and across the country you are renting from somebody much more expensive. The per-kilometre rate changes as the distance crosses each boundary.

A procurement team has a list of links to budget for and three quoted rates.

| Distance | Rate that applies |
| -------- | ----------------- |
| up to and including 1 km | the in-building rate |
| more than 1 and up to 50 km | the metropolitan rate |
| more than 50 km | the long-haul rate |

Write the costing tool. A link is charged its full length at the single rate its distance falls into.

### Input Format
- Line 1: three real numbers — the in-building, metropolitan and long-haul rates, each in rupees per kilometre
- Line 2: an integer `n`, the number of links
- Next `n` lines: a link name and its length in kilometres

### Output Format
- One line per link, in input order: the link name and its cost to exactly 2 decimal places
- A final line: the total cost across all links to exactly 2 decimal places

### Constraints
- `1 <= n <= 10000`
- `0 < rate <= 100000`, `0 < length <= 20000` km
- Link names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `100 40 15 / 3 / mill 0.8 / metro 30 / state 400` | `mill 80.00 / metro 1200.00 / state 6000.00 / 7280.00` |
| 2 | `10 10 10 / 1 / solo 1` | `solo 10.00 / 10.00` |
| 3 | `10 20 30 / 1 / solo 1.0` | `solo 10.00 / 10.00` |
| 4 | `10 20 30 / 2 / a 1 / b 1.001` | `a 10.00 / b 20.02 / 30.02` |
| 5 | `10 20 30 / 2 / c 50 / d 50.5` | `c 1000.00 / d 1515.00 / 2515.00` |
| 6 | `250 75 12.5 / 4 / p 0.05 / q 1 / r 49 / s 1200` | `p 12.50 / q 250.00 / r 3675.00 / s 15000.00 / 18937.50` |
| 7 | `1 1 1 / 5 / v 0.1 / w 1 / x 2 / y 50 / z 51` | `v 0.10 / w 1.00 / x 2.00 / y 50.00 / z 51.00 / 104.10` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(rates, links):
    near, mid, far = rates
    rows = []
    total = 0.0
    for name, km in links:
        rate = near if km <= 1 else mid if km <= 50 else far
        cost = km * rate
        total += cost
        rows.append((name, cost))
    return rows, total


rates = tuple(map(float, input().split()))
n = int(input())
links = []
for _ in range(n):
    name, km = input().split()
    links.append((name, float(km)))
rows, total = solution(rates, links)
for name, cost in rows:
    print(f"{name} {cost:.2f}")
print(f"{total:.2f}")
```

---

## Question 3 - Negotiate the Speed of Every Link (easy)

A newspaper press hall replaced its switches with gigabit models and saw no improvement on two of the runs. The invoices confirm gigabit ports at both ends of everything, and the cable tester reports no faults.

Plugging a cable in does not decide how fast a link runs. Both ends advertise the speeds they support and the link settles on the fastest both agree to — which means one elderly device can hold an expensive switch port down to a tenth of its rating, and nothing in the wiring looks wrong.

A team auditing a building wants the negotiated speed of every link and a count of how many are running below a gigabit, because those are the ones worth investigating.

Write the negotiation tool. If the two ends share no speed at all the link does not come up, and its speed is reported as `0`.

### Input Format
- Line 1: an integer `n`, the number of links
- Next `n` lines: the link name, then a count and that many speeds in Mbps supported by one end, then a count and that many speeds supported by the other end

### Output Format
- One line per link, in input order: the link name and the negotiated speed in Mbps, or `0` if the link cannot come up
- A final line: the number of links running below 1000 Mbps, counting links that did not come up

### Constraints
- `1 <= n <= 10000`
- Each end lists between `1` and `8` speeds, each from `10` to `400000` Mbps
- Link names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 / uplink 3 10 100 1000 2 100 1000 / lab 2 10 100 1 10` | `uplink 1000 / lab 10 / 1` |
| 2 | `1 / solo 1 1000 1 1000` | `solo 1000 / 0` |
| 3 | `1 / solo 1 10 1 1000` | `solo 0 / 1` |
| 4 | `1 / solo 3 10 100 1000 3 10 100 1000` | `solo 1000 / 0` |
| 5 | `3 / a 2 100 1000 1 100 / b 1 10 2 10 100 / c 1 1000 1 1000` | `a 100 / b 10 / c 1000 / 2` |
| 6 | `4 / w 4 10 100 1000 10000 1 10000 / x 1 10 1 10 / y 2 100 1000 2 100 1000 / z 1 1000 1 10` | `w 10000 / x 10 / y 1000 / z 0 / 2` |
| 7 | `2 / p 2 10 100 1 1000 / q 1 10000 1 10000` | `p 0 / q 10000 / 1` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(links):
    rows = []
    slow = 0
    for name, a, b in links:
        common = sorted(set(a) & set(b))
        speed = common[-1] if common else 0
        if speed < 1000:
            slow += 1
        rows.append((name, speed))
    return rows, slow


n = int(input())
links = []
for _ in range(n):
    p = input().split()
    name = p[0]
    k = int(p[1])
    a = list(map(int, p[2:2 + k]))
    j = int(p[2 + k])
    b = list(map(int, p[3 + k:3 + k + j]))
    links.append((name, a, b))
rows, slow = solution(links)
for name, speed in rows:
    print(name, speed)
print(slow)
```

---

## Question 4 - Convert Between Link Rate and Download Time (easy)

A broadband provider's call centre gets the same complaint every day: the connection is sold as 100 Mbps but the customer's download manager never shows anything near 100. The agents need a script that answers it in one line.

A connection sold as 100 Mbps does not deliver 100 megabytes a second, and the factor of eight between the two is behind a large share of all complaints about broadband. Link rates are quoted in bits per second; file sizes are quoted in bytes.

A help-desk tool needs to answer the two questions users actually ask: how long this file will take, and what the connection is worth in the units they see in their download manager.

```text
seconds       = file megabytes * 8 / link Mbps
megabytes/sec = link Mbps / 8
```

Write the converter.

### Input Format
- One line: two real numbers — the file size in megabytes and the link rate in Mbps

### Output Format
- One line: the transfer time in seconds and the link rate expressed in megabytes per second, each to exactly 2 decimal places.

### Constraints
- `0.001 <= file size <= 1000000` megabytes
- `0.001 <= link rate <= 400000` Mbps

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `700 100` | `56.00 12.50` |
| 2 | `1 8` | `1.00 1.00` |
| 3 | `1 1` | `8.00 0.12` |
| 4 | `4000 40` | `800.00 5.00` |
| 5 | `0.5 100` | `0.04 12.50` |
| 6 | `25000 940` | `212.77 117.50` |
| 7 | `5000 10000` | `4.00 1250.00` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(file_mb, link_mbps):
    return file_mb * 8 / link_mbps, link_mbps / 8


file_mb, link_mbps = map(float, input().split())
seconds, mbytes_per_s = solution(file_mb, link_mbps)
print(f"{seconds:.2f} {mbytes_per_s:.2f}")
```

---

## Question 5 - Measure Jitter From Arrival Timestamps (easy)

A temple trust streams live darshan audio to devotees abroad, and complaints about broken sound arrive on days when the monitoring dashboard reports a perfectly normal average delay.

A voice call does not care what the average delay was. It cares whether packets arrive evenly, because a player that has to produce sound every 20 milliseconds cannot use a packet that turns up late, however good the average looks. That variation is jitter, and it is the part of delay that queuing causes.

A monitoring tool has the arrival timestamps of one stream and needs the spread between the closest and furthest apart arrivals.

Write the measurement tool.

### Input Format
- Line 1: an integer `n`, the number of arrivals
- Line 2: `n` real numbers, the arrival timestamps in milliseconds, in non-decreasing order

### Output Format
- One line: the smallest gap between consecutive arrivals, the largest gap, the jitter which is the difference between those two, and the mean gap — each in milliseconds to exactly 3 decimal places.

### Constraints
- `2 <= n <= 100000`
- `0 <= timestamp <= 1000000` ms, given in non-decreasing order

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `5 / 0 20 41 59 80` | `18.000 21.000 3.000 20.000` |
| 2 | `2 / 0 20` | `20.000 20.000 0.000 20.000` |
| 3 | `3 / 0 20 40` | `20.000 20.000 0.000 20.000` |
| 4 | `4 / 0 20 20 40` | `0.000 20.000 20.000 13.333` |
| 5 | `6 / 0 20 40 100 120 140` | `20.000 60.000 40.000 28.000` |
| 6 | `5 / 0 19.5 40.25 59.75 80` | `19.500 20.750 1.250 20.000` |
| 7 | `8 / 0 20 40 60 80 100 120 400` | `20.000 280.000 260.000 57.143` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(times):
    gaps = [times[i] - times[i - 1] for i in range(1, len(times))]
    return min(gaps), max(gaps), max(gaps) - min(gaps), sum(gaps) / len(gaps)


n = int(input())
times = list(map(float, input().split()))
lo, hi, jitter, mean = solution(times)
print(f"{lo:.3f} {hi:.3f} {jitter:.3f} {mean:.3f}")
```

---

## Question 6 - Find the Diameter of a Topology (medium)

A metro rail operator is reviewing a proposed signalling ring before it is built. The safety case needs the worst case, not the typical one: the two furthest-apart nodes and how many hops a message between them must survive.

A topology diagram tells you what is connected. What it does not tell you, until somebody counts, is the worst case: the two machines furthest apart, and how many hops a frame between them has to survive. That number bounds the latency of the whole network and it is what a ring quietly costs you as it grows.

A team evaluating a proposed layout needs the diameter and how many pairs actually sit at that distance, because one unlucky pair is a different problem from half the network.

Write the analysis tool. If the layout is not fully connected there is no diameter, and the tool must say so.

### Input Format
- Line 1: two integers — the number of nodes, numbered 1 upward, and the number of links
- Next lines: two node numbers joined by a link

### Output Format
- One line: two integers — the diameter in hops and the number of node pairs separated by exactly that many hops. If the layout is not fully connected, report `-1 0`.

### Constraints
- `2 <= nodes <= 500`, `0 <= links <= 20000`
- Links are undirected and both ends are valid node numbers

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 3 / 1 2 / 2 3 / 3 4` | `3 1` |
| 2 | `2 1 / 1 2` | `1 1` |
| 3 | `3 3 / 1 2 / 2 3 / 3 1` | `1 3` |
| 4 | `4 2 / 1 2 / 3 4` | `-1 0` |
| 5 | `5 4 / 1 2 / 1 3 / 1 4 / 1 5` | `2 6` |
| 6 | `6 6 / 1 2 / 2 3 / 3 4 / 4 5 / 5 6 / 6 1` | `3 3` |
| 7 | `7 6 / 1 2 / 2 3 / 3 4 / 4 5 / 5 6 / 6 7` | `6 1` |

### Reference solution

**python** - verified on all 7 testcases

```python
from collections import deque


def solution(n, edges):
    adj = {i: [] for i in range(1, n + 1)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    diameter = 0
    pairs = 0
    for s in range(1, n + 1):
        dist = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        if len(dist) != n:
            return -1, 0
        for t, d in dist.items():
            if t > s:
                if d > diameter:
                    diameter, pairs = d, 1
                elif d == diameter:
                    pairs += 1
    return diameter, pairs


n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
print(*solution(n, edges))
```

---

## Question 7 - Validate a Handshake Against Its Specification (medium)

A fuel pump vendor is certifying card readers for a national rollout. One reader passes every message-format check and still fails interoperability, and the logs show nothing malformed.

Two machines exchange information by agreeing in advance on what may be said and in what order. That agreement is the protocol, and it is worth nothing unless both sides keep to it. A message that is perfectly well formed but arrives out of turn is as fatal as one that is corrupt, and the failure is much harder to see.

A conformance tester has the message order the specification requires and the order a device actually produced. It needs to report the first step at which the device deviated, and whether the exchange completed at all.

Write the tester. An exchange completes only if the device produced every required step in order and stopped there.

### Input Format
- Line 1: a count followed by that many message names, the sequence the specification requires
- Line 2: a count followed by that many message names, the sequence the device actually produced

### Output Format
- One line: two integers — the 1-based position of the first step that deviated from the specification, or `0` if no step deviated, and `1` if the exchange completed correctly or `0` if it did not.

### Constraints
- Each sequence holds between `1` and `1000` message names
- Message names are uppercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 SYN SYNACK ACK / 3 SYN SYNACK ACK` | `0 1` |
| 2 | `1 HELLO / 1 HELLO` | `0 1` |
| 3 | `1 HELLO / 1 BYE` | `1 0` |
| 4 | `3 SYN SYNACK ACK / 2 SYN SYNACK` | `0 0` |
| 5 | `3 SYN SYNACK ACK / 3 SYN ACK SYNACK` | `2 0` |
| 6 | `4 HELLO CERT KEY DONE / 4 HELLO CERT KEY DONE` | `0 1` |
| 7 | `2 SYN ACK / 3 SYN ACK ACK` | `3 0` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(expected, actual):
    for i, step in enumerate(actual, 1):
        if i > len(expected) or step != expected[i - 1]:
            return i, 0
    return 0, 1 if len(actual) == len(expected) else 0


expected = input().split()[1:]
actual = input().split()[1:]
print(*solution(expected, actual))
```

---

## Question 8 - Time a Message Across Uneven Hops (medium)

A shipping line still moves cargo manifests between port offices over a legacy store-and-forward system, and the Colombo leg is blamed for the overnight delay. The links on the path run at very different speeds.

Message switching sits between circuit and packet switching, and it is the one students skip. The whole message is sent to the first router, stored there completely, then forwarded to the next — no reservation, but no splitting either. The consequence is that every hop pays the full transmission time of the entire message, so one slow hop is paid for in full rather than being pipelined around.

A team modelling a legacy store-and-forward system with links of very different speeds needs the total and, more usefully, which hop is doing the damage.

```text
hop time  = message bits / that hop's rate  +  that hop's length / 200,000 km per second
total     = the sum over every hop
```

Write the model.

### Input Format
- Line 1: an integer, the message size in bytes
- Line 2: an integer `n`, the number of hops
- Next `n` lines: the hop name, its link rate in Mbps, and its length in kilometres

### Output Format
- Line 1: the total time in milliseconds to exactly 3 decimal places
- Line 2: the name of the hop with the largest transmission time, and that transmission time in milliseconds to exactly 3 decimal places. If two hops tie, report the one appearing first.

### Constraints
- `1 <= n <= 100`
- `1 <= message size <= 100000000` bytes
- `0.001 <= link rate <= 400000` Mbps, `0 <= length <= 40000` km
- Hop names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1000000 / 3 / access 100 2 / metro 1000 40 / core 10000 800` | `93.010 / access 80.000` |
| 2 | `1000 / 1 / only 10 0` | `0.800 / only 0.800` |
| 3 | `1000 / 1 / only 10 1000` | `5.800 / only 0.800` |
| 4 | `125000 / 2 / a 10 0 / b 100 0` | `110.000 / a 100.000` |
| 5 | `1000000 / 4 / w 1000 1 / x 1000 1 / y 1000 1 / z 1000 1` | `32.020 / w 8.000` |
| 6 | `50000000 / 3 / edge 100 5 / region 1000 150 / global 10000 12000` | `4500.775 / edge 4000.000` |
| 7 | `64 / 5 / v 1 1 / w 2 2 / x 4 4 / y 8 8 / z 16 16` | `1.147 / v 0.512` |

### Reference solution

**python** - verified on all 7 testcases

```python
SPEED = 200_000


def solution(msg_bytes, hops):
    bits = msg_bytes * 8
    total = 0.0
    slowest = None
    worst = -1.0
    for name, mbps, km in hops:
        transmit = bits / (mbps * 1_000_000) * 1000
        propagate = km / SPEED * 1000
        total += transmit + propagate
        if transmit > worst:
            worst, slowest = transmit, name
    return total, slowest, worst


msg_bytes = int(input())
n = int(input())
hops = []
for _ in range(n):
    p = input().split()
    hops.append((p[0], float(p[1]), float(p[2])))
total, slowest, worst = solution(msg_bytes, hops)
print(f"{total:.3f}")
print(f"{slowest} {worst:.3f}")
```

---

## Question 9 - Apply Little's Law to a Set of Interfaces (medium)

A courier hub's parcel scanners feed a central system, and one of the four interfaces is suspected of holding up the morning sort. The routers report arrival rates and mean occupancy but not waiting time.

There is one relationship that holds for any queue, whatever the traffic looks like: the mean number of items in the system equals the arrival rate multiplied by the mean time each one spends there. Rearranged, it turns two numbers a router already reports into the one number nobody measures directly — how long a packet waits.

A monitoring team has the arrival rate and the mean occupancy of each interface and wants the wait, so it can find the interface that is actually hurting.

```text
mean wait = mean number in the system / arrival rate
```

Write the tool. Report the wait in milliseconds.

### Input Format
- Line 1: an integer `n`, the number of interfaces
- Next `n` lines: the interface name, its arrival rate in packets per second, and the mean number of packets in the system

### Output Format
- One line per interface, in input order: the name and the mean wait in milliseconds to exactly 3 decimal places
- A final line: the name of the interface with the longest mean wait. If two tie, report the one that is alphabetically first.

### Constraints
- `1 <= n <= 10000`
- `0.001 <= arrival rate <= 10000000` packets per second
- `0 <= mean number in system <= 1000000`
- Interface names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / edge 1000 5 / core 50000 40 / upstream 200 6` | `edge 5.000 / core 0.800 / upstream 30.000 / upstream` |
| 2 | `1 / solo 1000 1` | `solo 1.000 / solo` |
| 3 | `1 / solo 1 1` | `solo 1000.000 / solo` |
| 4 | `2 / a 1000 10 / b 1000 10` | `a 10.000 / b 10.000 / a` |
| 5 | `3 / p 10000 1 / q 10000 10 / r 10000 100` | `p 0.100 / q 1.000 / r 10.000 / r` |
| 6 | `4 / w 250 2 / x 2500 20 / y 25000 200 / z 250000 2000` | `w 8.000 / x 8.000 / y 8.000 / z 8.000 / w` |
| 7 | `2 / fast 1000000 1 / slow 10 1` | `fast 0.001 / slow 100.000 / slow` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(rows):
    out = []
    worst = None
    for name, rate, occupancy in rows:
        wait = occupancy / rate * 1000
        out.append((name, wait))
        if worst is None or wait > worst[1] or (wait == worst[1] and name < worst[0]):
            worst = (name, wait)
    return out, worst[0]


n = int(input())
rows = []
for _ in range(n):
    p = input().split()
    rows.append((p[0], float(p[1]), float(p[2])))
out, worst = solution(rows)
for name, wait in out:
    print(f"{name} {wait:.3f}")
print(worst)
```

---

## Question 10 - Compound the Loss Along a Path (medium)

A mining company's remote site link crosses five operators, each of whom produces a report showing their own segment comfortably inside tolerance. The site still cannot hold a video call.

A link losing one per cent of packets sounds harmless. Five of them in a row do not lose five per cent — they lose rather less than that, and the arithmetic is not addition. A packet survives the path only if it survives every link, so the survival probabilities multiply and the loss is what is left over.

A team debugging a path where every individual link looks healthy needs the end-to-end figure and what it costs on a real transfer.

```text
survival  = product over links of (1 - link loss)
end-to-end loss % = (1 - survival) * 100
delivered = survival * packets sent
```

Write the tool.

### Input Format
- Line 1: two integers — the number of links on the path and the number of packets sent
- Next lines: a link name and its loss rate as a percentage

### Output Format
- One line: the end-to-end loss as a percentage to exactly 4 decimal places, then the expected number of packets delivered to exactly 2 decimal places.

### Constraints
- `1 <= links <= 64`, `1 <= packets sent <= 100000000`
- `0 <= loss rate <= 100` per cent, given with at most 4 decimal places
- Link names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 10000 / wifi 1 / isp 0.5 / core 0.1` | `1.5935 9840.65` |
| 2 | `1 100 / only 0` | `0.0000 100.00` |
| 3 | `1 100 / only 100` | `100.0000 0.00` |
| 4 | `2 1000 / a 50 / b 50` | `75.0000 250.00` |
| 5 | `4 1000000 / w 0.01 / x 0.01 / y 0.01 / z 0.01` | `0.0400 999600.06` |
| 6 | `3 500 / p 10 / q 20 / r 30` | `49.6000 252.00` |
| 7 | `5 10000 / a 1 / b 1 / c 1 / d 1 / e 1` | `4.9010 9509.90` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(links, sent):
    survival = 1.0
    for _name, loss in links:
        survival *= (1 - loss / 100)
    return (1 - survival) * 100, survival * sent


n, sent = map(int, input().split())
links = []
for _ in range(n):
    name, loss = input().split()
    links.append((name, float(loss)))
loss, delivered = solution(links, sent)
print(f"{loss:.4f} {delivered:.2f}")
```

---

## Question 11 - Choose the Lowest Protocol Version That Works (medium)

A hospital group is standardising the imaging protocol across forty centres. The newest version supports everything, but every centre that cannot speak it needs replacement equipment, so the finance director wants the oldest version that still does the job.

A protocol is a written agreement, and agreements get revised. Each revision adds capabilities, and a deployment has to pick a version every participant can actually speak. Picking the newest is not free — it narrows who can join — so the right choice is the oldest version that carries everything the deployment needs.

A team standardising an internal service has the capability table and its own requirements.

Write the selection tool. Versions are listed oldest first, and the tool must report the first one that covers every requirement.

### Input Format
- Line 1: an integer `n`, the number of versions, listed oldest first
- Next `n` lines: the version name, then a count and that many capability names it supports
- Last line: a count followed by that many capability names the deployment requires

### Output Format
- One line: the name of the oldest version supporting every required capability, or `NONE` if no listed version does.

### Constraints
- `1 <= n <= 100`
- Each version lists between `0` and `50` capabilities; the requirement list holds between `1` and `50`
- Version and capability names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / v1 1 plain / v2 2 plain keepalive / v3 4 plain keepalive multiplex push / 2 plain keepalive` | `v2` |
| 2 | `1 / v1 1 plain / 1 plain` | `v1` |
| 3 | `1 / v1 1 plain / 1 secure` | `NONE` |
| 4 | `2 / v1 1 a / v2 2 a b / 2 a b` | `v2` |
| 5 | `3 / v1 2 a b / v2 2 a c / v3 3 a b c / 2 b c` | `v3` |
| 6 | `4 / h10 1 text / h11 2 text keepalive / h2 3 text keepalive multiplex / h3 4 text keepalive multiplex quic / 1 quic` | `h3` |
| 7 | `2 / v1 3 x y z / v2 1 x / 3 x y z` | `v1` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(versions, required):
    for name, feats in versions:
        if all(r in feats for r in required):
            return name
    return "NONE"


n = int(input())
versions = []
for _ in range(n):
    p = input().split()
    versions.append((p[0], set(p[2:])))
required = input().split()[1:]
print(solution(versions, required))
```

---

## Question 12 - Count the Networks a Datagram Crosses (medium)

A game studio is negotiating a peering arrangement and has to show how many other people's networks a player's traffic currently crosses to reach its servers — because every handover is a place where policy, cost and blame change hands.

The internet is not a network. It is an agreement between networks, each run by somebody else, and a datagram gets from one edge to another by being handed across that chain. How many networks it crosses is not a detail — every handover is a place where policy, cost and blame change hands.

A team documenting a path for a peering negotiation needs the fewest networks a datagram must cross and the actual chain, so it can see whether adding one direct arrangement would shorten it.

Write the tool. Where several chains are equally short, report the one that is alphabetically smallest at the first point they differ.

### Input Format
- Line 1: an integer `m`, the number of adjacencies
- Next `m` lines: two network names that hand traffic directly to each other
- Last line: the source network and the destination network

### Output Format
- Line 1: the number of handovers on the shortest chain, or `-1` if the destination cannot be reached
- Line 2: the chain of network names from source to destination separated by spaces, or `UNREACHABLE` if there is none

### Constraints
- `1 <= m <= 20000`
- Network names are lowercase letters and digits, at most 20 characters
- Adjacencies are mutual; the source and destination may be the same network

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / studio isp1 / isp1 ixp / ixp isp2 / isp2 cloud / studio cloud` | `4 / studio isp1 ixp isp2 cloud` |
| 2 | `1 / a b / a b` | `1 / a b` |
| 3 | `1 / a b / a a` | `0 / a` |
| 4 | `2 / a b / c d / a d` | `-1 / UNREACHABLE` |
| 5 | `5 / a b / b c / c d / a e / e d / a d` | `2 / a e d` |
| 6 | `6 / home cpe / cpe isp / isp ixp / ixp cdn / isp cdn / cdn origin / home origin` | `4 / home cpe isp cdn origin` |
| 7 | `3 / x y / y z / z x / x z` | `1 / x z` |

### Reference solution

**python** - verified on all 7 testcases

```python
from collections import deque


def solution(edges, src, dst):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    if src == dst:
        return 0, [src]
    prev = {src: None}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in sorted(adj.get(u, [])):
            if v not in prev:
                prev[v] = u
                q.append(v)
                if v == dst:
                    path = [v]
                    while prev[path[-1]] is not None:
                        path.append(prev[path[-1]])
                    return len(path) - 1, path[::-1]
    return -1, []


m = int(input())
edges = [tuple(input().split()) for _ in range(m)]
src, dst = input().split()
hops, path = solution(edges, src, dst)
print(hops)
print(" ".join(path) if path else "UNREACHABLE")
```

---

## Question 13 - Report Latency Percentiles, Not the Average (medium)

An online grocer is about to publish a delivery-tracking service level and the draft quotes a mean response time. The engineer who ran the numbers wants that removed before it is signed.

A mean latency of 50 ms can describe a network nobody complains about and a network everybody complains about. The difference is in the tail, and the mean is the one statistic guaranteed to hide it — a single very slow sample moves the mean a little and moves the experience of that user entirely.

An operations team publishing a service level needs the percentiles. The rank of a percentile is the smallest number of samples covering that share of them, so the 95th percentile of 100 samples is the 95th value when sorted.

Write the reporting tool.

### Input Format
- Line 1: an integer `n`, the number of latency samples
- Line 2: `n` real numbers, the samples in milliseconds, in any order

### Output Format
- One line: the 50th, 95th and 99th percentiles and the mean, each in milliseconds to exactly 2 decimal places.

### Constraints
- `1 <= n <= 100000`
- `0 <= sample <= 1000000` ms

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `10 / 10 12 11 13 10 12 11 400 12 11` | `11.00 400.00 400.00 50.20` |
| 2 | `1 / 5` | `5.00 5.00 5.00 5.00` |
| 3 | `2 / 1 100` | `1.00 100.00 100.00 50.50` |
| 4 | `4 / 1 2 3 4` | `2.00 4.00 4.00 2.50` |
| 5 | `5 / 50 50 50 50 50` | `50.00 50.00 50.00 50.00` |
| 6 | `8 / 1 2 3 4 5 6 7 800` | `4.00 800.00 800.00 103.50` |
| 7 | `6 / 20 20 20 20 20 620` | `20.00 620.00 620.00 120.00` |

### Reference solution

**python** - verified on all 7 testcases

```python
import math


def solution(samples):
    s = sorted(samples)
    n = len(s)

    def pct(p):
        k = math.ceil(p / 100 * n)
        return s[max(0, k - 1)]

    return pct(50), pct(95), pct(99), sum(s) / n


n = int(input())
samples = list(map(float, input().split()))
p50, p95, p99, mean = solution(samples)
print(f"{p50:.2f} {p95:.2f} {p99:.2f} {mean:.2f}")
```

---

## Question 14 - Watch a Switch Learn Its Forwarding Table (medium)

A convention centre reconfigured its halls overnight and the first session of the morning ran badly for about a minute before settling. The network team suspects the switches rather than the application.

A switch is not configured with a map of the network; it builds one by watching. Every frame that arrives tells it which port a sender is on, and it remembers. Until it has heard from a destination it has no choice but to flood the frame out of every port and hope — which is why a freshly powered switch behaves briefly like a hub.

A team explaining a burst of flooding after a maintenance window needs the counts from a captured frame sequence.

Write the simulation. For each frame the switch first records the sender's port, then either forwards the frame to a known port or floods it.

### Input Format
- Line 1: an integer `n`, the number of frames
- Next `n` lines: the source address, the destination address, and the port the frame arrived on

### Output Format
- One line: three integers — frames forwarded to a known port, frames flooded, and the number of entries in the table at the end.

### Constraints
- `1 <= n <= 100000`
- Addresses are lowercase letters and digits, at most 20 characters
- `1 <= port <= 64`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / a b 1 / b a 2 / a b 1 / c a 3` | `3 1 3` |
| 2 | `1 / a b 1` | `0 1 1` |
| 3 | `2 / a b 1 / b a 2` | `1 1 2` |
| 4 | `3 / a a 1 / a a 1 / a a 1` | `3 0 1` |
| 5 | `5 / a b 1 / c d 2 / b a 3 / d c 4 / a c 1` | `3 2 4` |
| 6 | `6 / x y 1 / y x 2 / z x 3 / x z 1 / y z 2 / z y 3` | `5 1 3` |
| 7 | `4 / p q 1 / r s 2 / t u 3 / v w 4` | `0 4 4` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(frames):
    table = {}
    forwards = floods = 0
    for src, dst, port in frames:
        table[src] = port
        if dst in table:
            forwards += 1
        else:
            floods += 1
    return forwards, floods, len(table)


n = int(input())
frames = []
for _ in range(n):
    p = input().split()
    frames.append((p[0], p[1], int(p[2])))
print(*solution(frames))
```

---

## Question 15 - Divide an Uplink Between Sites (medium)

A retail chain buys one uplink and splits it equally between three warehouses. The largest warehouse has filed a complaint that its staff get a fraction of what the smallest one enjoys, and the contract says every site is treated identically.

When one uplink is divided equally between sites, what any individual gets depends on how many people share their site's slice — so a warehouse of four hundred staff on the same slice as a depot of a hundred is not being treated equally at all, whatever the contract says.

A network office defending a complaint needs the per-user figure for every site and the name of the site that comes off worst.

```text
per-site share = uplink / number of sites
per-user share = per-site share / users at that site
```

Write the tool.

### Input Format
- Line 1: a real number, the total uplink in Mbps
- Line 2: an integer `n`, the number of sites
- Next `n` lines: a site name and the number of users at it

### Output Format
- One line per site, in input order: the site name and its per-user share in Mbps to exactly 3 decimal places
- A final line: the total number of users across all sites, then the name of the site with the smallest per-user share. If two tie, report the one that is alphabetically first.

### Constraints
- `0.001 <= uplink <= 1000000` Mbps
- `1 <= n <= 10000`, `1 <= users per site <= 1000000`
- Site names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `1000 / 3 / bhiwandi 400 / kochi 100 / guwahati 500` | `bhiwandi 0.833 / kochi 3.333 / guwahati 0.667 / 1000 guwahati` |
| 2 | `100 / 1 / solo 1` | `solo 100.000 / 1 solo` |
| 3 | `100 / 1 / solo 100` | `solo 1.000 / 100 solo` |
| 4 | `1000 / 2 / a 500 / b 500` | `a 1.000 / b 1.000 / 1000 a` |
| 5 | `500 / 4 / w 100 / x 200 / y 300 / z 400` | `w 1.250 / x 0.625 / y 0.417 / z 0.312 / 1000 z` |
| 6 | `10000 / 3 / blockA 1250 / blockB 2500 / blockC 6250` | `blockA 2.667 / blockB 1.333 / blockC 0.533 / 10000 blockC` |
| 7 | `1 / 2 / tiny 1 / huge 999` | `tiny 0.500 / huge 0.001 / 1000 huge` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(uplink_mbps, sites):
    total = sum(u for _name, u in sites)
    rows = []
    for name, users in sites:
        rows.append((name, uplink_mbps / len(sites) / users))
    worst = min(rows, key=lambda r: (r[1], r[0]))[0]
    return rows, total, worst


uplink = float(input())
n = int(input())
sites = []
for _ in range(n):
    name, users = input().split()
    sites.append((name, int(users)))
rows, total, worst = solution(uplink, sites)
for name, share in rows:
    print(f"{name} {share:.3f}")
print(total, worst)
```

---

## Question 16 - Size a Jitter Buffer for a Voice Stream (hard)

A stadium runs its public address over the venue network, and announcements break up during crowd surges. The audio vendor will set a buffer to whatever the network team specifies, but too much of it and the announcer hears their own delayed voice.

A voice player has to produce sound on a fixed schedule: one packet every 20 milliseconds, whatever the network did. A packet that arrives after its slot has passed is useless — it is not late audio, it is silence the listener already heard. The cure is to hold packets back deliberately, adding delay so that variation has somewhere to absorb into.

The size of that buffer is the whole design decision. Too small and packets are discarded as late; too large and the conversation gains a delay people can hear.

A team tuning a deployment has a captured arrival trace and needs both numbers: how much buffer would have been enough, and how many packets the buffer they configured would have thrown away.

```text
packet i is due for playout at  i * interval      (counting from zero)
its lateness                  = arrival time - due time
buffer needed                 = the largest lateness over the whole trace, never below zero
a packet is discarded when      its lateness exceeds the configured buffer
```

Write the tuning tool.

### Input Format
- Line 1: three integers — the playout interval in milliseconds, the configured buffer in milliseconds, and the number of packets
- Line 2: that many integers, the arrival time of each packet in milliseconds, in the order the packets were sent

### Output Format
- One line: two integers — the buffer in milliseconds that would have been just enough, and the number of packets the configured buffer discards as late.

### Constraints
- `1 <= playout interval <= 1000` ms
- `0 <= configured buffer <= 100000` ms
- `1 <= packets <= 100000`
- `0 <= arrival time <= 10000000` ms; arrivals may be out of order, because packets can overtake each other

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `20 30 5 / 0 25 40 75 80` | `15 0` |
| 2 | `20 0 1 / 0` | `0 0` |
| 3 | `20 0 2 / 0 21` | `1 1` |
| 4 | `20 20 3 / 0 20 40` | `0 0` |
| 5 | `20 10 4 / 0 35 40 60` | `15 1` |
| 6 | `10 50 6 / 0 60 20 30 95 50` | `55 1` |
| 7 | `20 5 5 / 0 20 40 60 80` | `0 0` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(interval, buffer_ms, arrivals):
    late = 0
    needed = 0
    for i, arrival in enumerate(arrivals):
        lateness = arrival - i * interval
        needed = max(needed, lateness)
        if lateness > buffer_ms:
            late += 1
    return max(0, needed), late


interval, buffer_ms, n = map(int, input().split())
arrivals = list(map(int, input().split()))
print(*solution(interval, buffer_ms, arrivals))
```

---

## Question 17 - Police a Burst With a Token Bucket (hard)

A stock exchange polices each member firm's order gateway. A firm has complained that its opening burst is being rejected even though its average rate is well inside the agreed limit.

A packet-switched network cannot reserve capacity, so it needs another way to stop one sender flooding a shared link. A token bucket is the usual answer, and it is deliberately not a speed limit: tokens accumulate while a sender is quiet, so a sender that has been idle may burst, and only a sender that stays above its rate is eventually held to it.

That distinction is the point. A flat rate limit punishes bursts that cost the network nothing; a token bucket does not.

A team tuning a policer has a capture of arrivals and needs to know what the configuration would actually have done.

```text
tokens accumulate at the fill rate, never exceeding the bucket size
on an arrival of size s:
    first add (time since last arrival) * fill rate, capped at the bucket size
    if tokens >= s, the packet conforms and s tokens are spent
    otherwise the packet is dropped and no tokens are spent
```

Write the policer.

### Input Format
- Line 1: three numbers — the fill rate in tokens per millisecond, the bucket size in tokens, and the number of arrivals
- Next lines: the arrival time in milliseconds and the packet size in tokens

### Output Format
- Line 1: two integers — packets that conformed and packets that were dropped
- Line 2: the tokens left in the bucket at the end, to exactly 2 decimal places

### Constraints
- `0 <= fill rate <= 100000` tokens per millisecond
- `1 <= bucket size <= 1000000` tokens
- `1 <= arrivals <= 100000`
- Arrival times are non-decreasing, from `0` to `10000000` ms; `1 <= packet size <= 1000000` tokens
- The bucket starts full

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `10 100 4 / 0 50 / 0 50 / 0 50 / 10 100` | `3 1 / 0.00` |
| 2 | `1 1 1 / 0 1` | `1 0 / 0.00` |
| 3 | `1 1 1 / 0 2` | `0 1 / 1.00` |
| 4 | `0 10 3 / 0 5 / 0 5 / 0 5` | `2 1 / 0.00` |
| 5 | `5 20 4 / 0 20 / 1 5 / 2 5 / 10 20` | `4 0 / 0.00` |
| 6 | `100 1000 5 / 0 1000 / 1 100 / 2 100 / 3 100 / 20 1000` | `5 0 / 0.00` |
| 7 | `2 10 6 / 0 10 / 1 2 / 2 2 / 3 2 / 4 2 / 5 2` | `6 0 / 0.00` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(rate, bucket, arrivals):
    tokens = float(bucket)
    last = 0
    ok = dropped = 0
    for t, size in arrivals:
        tokens = min(bucket, tokens + (t - last) * rate)
        last = t
        if tokens >= size:
            tokens -= size
            ok += 1
        else:
            dropped += 1
    return ok, dropped, tokens


rate, bucket, n = map(float, input().split())
arrivals = []
for _ in range(int(n)):
    t, size = map(int, input().split())
    arrivals.append((t, size))
ok, dropped, tokens = solution(rate, int(bucket), arrivals)
print(ok, dropped)
print(f"{tokens:.2f}")
```

---

## Question 18 - Pipeline Packets Across Uneven Hops (hard)

A satellite ground station has one pass to downlink a batch of images, and the path to the archive runs through links of very different speeds. The pass window is fixed and the textbook formula gave an answer the last attempt missed.

Splitting a message into packets lets a path work on several of them at once: while hop two forwards the first packet, hop one is already receiving the second. That overlap is why packet switching beats message switching, and it is also why the arithmetic stops being a simple product the moment the hops run at different speeds.

With uneven hops the fast ones spend time waiting. Every packet at every hop starts at the later of two moments — when it finished arriving, and when that hop finished with the previous packet — and the slowest hop ends up setting the pace for everything behind it.

A team sizing a transfer across a path with one weak link needs the true total, not the textbook formula.

```text
finish(packet p, hop h) = max( finish(p, h-1), finish(p-1, h) ) + time for one packet on hop h
```

Write the model. Propagation is ignored; only transmission and waiting matter here.

### Input Format
- Line 1: two integers — the number of packets and the number of hops
- Next lines: the hop name and the time in milliseconds to send one packet on that hop

### Output Format
- Line 1: the time in milliseconds at which the last packet finishes arriving, to exactly 3 decimal places
- Line 2: the name of the hop that takes longest to send one packet. If two tie, report the one appearing first.

### Constraints
- `1 <= packets <= 1000`, `1 <= hops <= 100`
- `0.001 <= time per packet <= 10000` ms
- Hop names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 3 / a 1 / b 1 / c 1` | `5.000 / a` |
| 2 | `1 1 / only 5` | `5.000 / only` |
| 3 | `5 1 / only 2` | `10.000 / only` |
| 4 | `1 3 / a 1 / b 2 / c 3` | `6.000 / c` |
| 5 | `4 3 / fast 1 / slow 10 / fast2 1` | `42.000 / slow` |
| 6 | `10 4 / w 2 / x 2 / y 2 / z 2` | `26.000 / w` |
| 7 | `2 5 / a 1 / b 5 / c 1 / d 5 / e 1` | `18.000 / b` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(packets, hops):
    H = len(hops)
    hop_free = [0.0] * H
    arrive = 0.0
    for _p in range(packets):
        arrive = 0.0
        for h in range(H):
            start = max(arrive, hop_free[h])
            arrive = start + hops[h][1]
            hop_free[h] = arrive
    best = 0
    for i in range(H):
        if hops[i][1] > hops[best][1]:
            best = i
    return arrive, hops[best][0]


packets, n = map(int, input().split())
hops = []
for _ in range(n):
    name, t = input().split()
    hops.append((name, float(t)))
total, bottleneck = solution(packets, hops)
print(f"{total:.3f}")
print(bottleneck)
```

---

## Question 19 - Find Each Flow's Bottleneck Link (hard)

An internet provider has one business customer reporting 25 Mbps on a path where no link is rated below 40. The account manager needs to know which link to escalate before promising an upgrade.

A transfer runs at the speed of the worst link on its path, and the worst link is not always the slowest one — it is the one where this flow's share is smallest, which depends on how many other flows are crossing it. A fast link carrying twenty flows can be a tighter constraint than a slow link carrying one.

A capacity team investigating why one customer is slow needs, for every flow, the rate it can expect and the specific link responsible — because that link is the only thing worth upgrading for that customer.

```text
on each link, every flow crossing it gets an equal share: link capacity / flows on that link
a flow's rate is the smallest share it receives anywhere along its path
its bottleneck is the link where that smallest share occurs
```

Write the diagnosis tool.

### Input Format
- Line 1: an integer, the number of links
- Next lines: a link name and its capacity in Mbps
- Next line: an integer, the number of flows
- Next lines: a flow name, then a count and that many link names giving the flow's path in order

### Output Format
- One line per flow, in input order: the flow name, the rate it can expect in Mbps to exactly 3 decimal places, and the name of its bottleneck link. If two links tie for the smallest share, report the one that is alphabetically first.

### Constraints
- `1 <= links <= 1000`, `1 <= flows <= 1000`
- `0.001 <= capacity <= 1000000` Mbps
- A flow's path holds between `1` and `100` links, all of which exist
- Link and flow names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / l1 100 / l2 50 / l3 100 / 2 / f1 3 l1 l2 l3 / f2 1 l2` | `f1 25.000 l2 / f2 25.000 l2` |
| 2 | `1 / l1 10 / 1 / f1 1 l1` | `f1 10.000 l1` |
| 3 | `1 / l1 10 / 2 / f1 1 l1 / f2 1 l1` | `f1 5.000 l1 / f2 5.000 l1` |
| 4 | `2 / l1 100 / l2 100 / 2 / f1 1 l1 / f2 1 l2` | `f1 100.000 l1 / f2 100.000 l2` |
| 5 | `3 / a 30 / b 30 / c 30 / 3 / f1 2 a b / f2 2 b c / f3 2 a c` | `f1 15.000 a / f2 15.000 b / f3 15.000 a` |
| 6 | `4 / w 1000 / x 100 / y 1000 / z 10 / 2 / f1 4 w x y z / f2 2 w y` | `f1 10.000 z / f2 500.000 w` |
| 7 | `2 / p 90 / q 90 / 3 / f1 1 p / f2 1 p / f3 2 p q` | `f1 30.000 p / f2 30.000 p / f3 30.000 p` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(links, flows):
    cap = {name: [c, 0] for name, c in links}
    for _name, path in flows:
        for link in path:
            cap[link][1] += 1
    rows = []
    for name, path in flows:
        best = None
        for link in path:
            c, k = cap[link]
            share = c / k
            if best is None or share < best[1] or (share == best[1] and link < best[0]):
                best = (link, share)
        rows.append((name, best[1], best[0]))
    return rows


nl = int(input())
links = []
for _ in range(nl):
    name, c = input().split()
    links.append((name, float(c)))
nf = int(input())
flows = []
for _ in range(nf):
    p = input().split()
    flows.append((p[0], p[2:]))
for name, rate, bottleneck in solution(links, flows):
    print(f"{name} {rate:.3f} {bottleneck}")
```

---

## Question 20 - Pick a Path for Latency, and One for Throughput (hard)

A trading firm has two carriers under contract and currently sends everything down the faster one. Its traffic is a mix of tiny order messages and overnight bulk files, and nobody has checked whether one route suits both.

There is no such thing as the best path, only the best path for a particular transfer. A short path over modest links wins for a small request, because almost all of the time is propagation and there is barely anything to push. A long path over fat links wins for a large one, because propagation is paid once and the rate is paid per byte. Choosing on the wrong criterion is the reason so many "optimised" routes make the common case worse.

A traffic engineering team has candidate paths and wants both winners, so it can steer small requests and bulk transfers differently.

```text
path propagation = the sum over its hops of (hop length / 200,000 km per second)
path rate        = the slowest hop rate on that path
time(size)       = propagation + size in bits / path rate
```

Write the comparison tool.

### Input Format
- Line 1: three integers — the small transfer size in bytes, the large transfer size in bytes, and the number of candidate paths
- Next lines: the path name, then a count and that many hop pairs, each pair being a rate in Mbps followed by a length in kilometres

### Output Format
- One line per path, in input order: the path name, its time for the small transfer, and its time for the large transfer, each in milliseconds to exactly 3 decimal places
- A final line: the name of the best path for the small transfer and the best for the large one. If two tie, report the one that is alphabetically first.

### Constraints
- `1 <= small transfer <= large transfer <= 1000000000` bytes
- `1 <= paths <= 100`, each path has between `1` and `50` hops
- `0.001 <= hop rate <= 400000` Mbps, `0 <= hop length <= 40000` km
- Path names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `100 10000000 2 / short 1 100 500 / fat 2 10000 2000 10000 2000` | `short 2.508 802.500 / fat 20.000 28.000 / short fat` |
| 2 | `100 1000 1 / only 1 100 10` | `only 0.058 0.130 / only only` |
| 3 | `100 1000 2 / a 1 100 10 / b 1 100 10` | `a 0.058 0.130 / b 0.058 0.130 / a a` |
| 4 | `64 100000000 2 / low 1 1000 50 / high 1 10000 5000` | `low 0.251 800.250 / high 25.000 105.000 / low high` |
| 5 | `1500 50000000 3 / p 1 100 10 / q 1 1000 100 / r 1 10000 1000` | `p 0.170 4000.050 / q 0.512 400.500 / r 5.001 45.000 / p r` |
| 6 | `40 1000000000 2 / direct 2 1000 800 1000 800 / via 3 10000 300 10000 300 10000 300` | `direct 8.000 8008.000 / via 4.500 804.500 / via via` |
| 7 | `1000 1000000 2 / x 2 100 5 1000 5 / y 1 500 20` | `x 0.130 80.050 / y 0.116 16.100 / y y` |

### Reference solution

**python** - verified on all 7 testcases

```python
SPEED = 200_000


def solution(small_bytes, large_bytes, paths):
    rows = []
    for name, hops in paths:
        propagation = sum(km / SPEED * 1000 for _rate, km in hops)
        slowest = min(rate for rate, _km in hops)
        t_small = propagation + small_bytes * 8 / (slowest * 1_000_000) * 1000
        t_large = propagation + large_bytes * 8 / (slowest * 1_000_000) * 1000
        rows.append((name, t_small, t_large))
    small_win = min(rows, key=lambda r: (r[1], r[0]))[0]
    large_win = min(rows, key=lambda r: (r[2], r[0]))[0]
    return rows, small_win, large_win


small_bytes, large_bytes, n = map(int, input().split())
paths = []
for _ in range(n):
    p = input().split()
    name = p[0]
    k = int(p[1])
    hops = [(float(p[2 + 2 * i]), float(p[3 + 2 * i])) for i in range(k)]
    paths.append((name, hops))
rows, small_win, large_win = solution(small_bytes, large_bytes, paths)
for name, t_small, t_large in rows:
    print(f"{name} {t_small:.3f} {t_large:.3f}")
print(small_win, large_win)
```
