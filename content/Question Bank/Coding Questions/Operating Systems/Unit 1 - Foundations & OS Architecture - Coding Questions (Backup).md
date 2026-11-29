# Operating Systems - Unit 1 - Foundations & OS Architecture - Coding Questions (Backup)

## Assessment specifications

- **Subject:** Operating Systems · Unit 1 · Foundations & OS Architecture
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`
- **Scope:** All 15 Unit 1 topics across 20 questions. Every computational pattern is distinct from the 10 course questions and from every other question here.
- **Design standard:** Every question gives the student a tool to build for a named situation, and the input is the data that situation produces — a trace, a counter dump, a symbol table, a device list, a dependency graph. No question is a bare formula over bare integers.
- **Evidence rule:** Every cost, rate, flag, bit layout, layer number and boundary convention needed to answer is stated in the question.
- **Scope guard:** Unit 1 material only. Scheduling algorithms, page replacement, address translation, file system layout, synchronisation and deadlock are excluded.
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
| 1 | Audit a Descriptor Table for Leaks | easy | 1 Layers · 8 Abstraction | lowest-free-slot allocation |
| 2 | Find Which Instruction Class Owns the Clock | easy | 2 Instruction Cycle | weighted average with argmax |
| 3 | Classify Faulting Addresses for a Crash Report | easy | 5 Memory Layout | range lookup with tally |
| 4 | Admit Devices to a Saturated Bus | easy | 6 Buses and Controllers | greedy capacity fill |
| 5 | Split a Profiler Trace by Processor Mode | easy | 10 User Mode · 11 Dual-Mode | interval accounting with max |
| 6 | Find the Layer That Costs the Most | medium | 1 Layers · 7 Why OS Exists | per-index contribution argmax |
| 7 | Decode an Instruction Stream and Flag Privilege | medium | 2 Instruction Cycle | bit-field extraction |
| 8 | Measure Spatial Locality of an Access Trace | medium | 3 Memory Hierarchy | block mapping and run detection |
| 9 | Apply a Relocation Table at Load Time | medium | 4 Source to Running Program | absolute and relative fixups |
| 10 | Size a Firmware Image Two Ways | medium | 4 Source to Running Program | set-union sizing |
| 11 | Arbitrate Pending Interrupt Lines | medium | 6 Buses and Controllers | masked priority selection |
| 12 | Detect Conflicting Device Claims | medium | 7 Why OS Exists | interval overlap counting |
| 13 | Enforce Per-User Resource Quotas | medium | 9 Allocation and Accounting | running constraint check |
| 14 | Check Whether a Real-Time Task Set Fits | medium | 12 Types of Operating Systems | utilisation factor with argmax |
| 15 | Order Kernel Modules for Loading | medium | 13 Kernels · 14 Modular Design | topological sort |
| 16 | Place Working Sets in the Memory Hierarchy | hard | 3 Memory Hierarchy | greedy capacity assignment |
| 17 | Size the Stack a Call Chain Needs | hard | 5 Memory Layout | alignment arithmetic on a nest |
| 18 | Size the Degree of Multiprogramming | hard | 12 Types of Operating Systems | exponential model search |
| 19 | Find the Critical Path of a Parallel Boot | hard | 15 Booting | longest path and slack |
| 20 | Verify a Secure Boot Measurement Chain | hard | 15 Booting | rolling accumulator divergence |

---

## Question 1 - Audit a Descriptor Table for Leaks (easy)

An email archiving service dies every few days with "too many open files", and the vendor's answer is to raise the limit. The operations lead wants to know whether the service is leaking handles or genuinely needs a bigger table before paying for that advice again.

When a program asks the operating system for access to something, it does not get the thing — it gets a small integer, and the kernel keeps a table mapping that integer back to the real object. The program never touches the resource, only a number the kernel is willing to honour.

A long-running indexing service on a Bengaluru file server keeps dying with "too many open files", and nobody can tell whether it is leaking descriptors or genuinely needs a bigger table. The team captures every open and close it made.

The table has a fixed number of slots. An open is granted the lowest-numbered free slot; if every slot is taken the open is refused. A close frees its slot, but closing a slot that is not currently open is an error the kernel rejects — and a burst of those usually means the program has lost track of what it owns.

Write the audit tool.

### Input Format
- Line 1: two integers — the number of slots in the table, and the number of requests
- Next lines: one request each, either `open` or `close` followed by a descriptor number

### Output Format
- One line: four integers — opens granted, opens refused, closes rejected, and descriptors still open at the end.

### Constraints
- `1 <= slots <= 1000`, `1 <= requests <= 10000`
- Descriptor numbers in a `close` are between `0` and `slots - 1`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 5 / open / open / close 0 / open / open` | `4 0 0 3` |
| 2 | `1 1 / open` | `1 0 0 1` |
| 3 | `1 2 / open / open` | `1 1 0 1` |
| 4 | `2 3 / close 0 / close 1 / close 0` | `0 0 3 0` |
| 5 | `4 8 / open / open / open / open / close 1 / close 3 / open / open` | `6 0 0 4` |
| 6 | `2 6 / open / close 0 / open / close 0 / open / close 0` | `3 0 0 0` |
| 7 | `5 10 / open / open / open / close 5 / close 2 / open / open / open / open / close 4` | `6 1 1 4` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(maxh, ops):
    open_h = set()
    granted = refused = rejected = 0
    for op in ops:
        if op[0] == "open":
            h = 0
            while h in open_h:
                h += 1
            if h >= maxh:
                refused += 1
            else:
                open_h.add(h)
                granted += 1
        else:
            h = int(op[1])
            if h in open_h:
                open_h.remove(h)
            else:
                rejected += 1
    return granted, refused, rejected, len(open_h)


maxh, n = map(int, input().split())
ops = [input().split() for _ in range(n)]
print(*solution(maxh, ops))
```

---

## Question 2 - Find Which Instruction Class Owns the Clock (easy)

A CAD vendor is choosing between two workstation processors quoted at identical clock speeds, and the benchmark team has been told to justify the more expensive one with something better than a feeling.

Two processors quoted at the same clock speed can run the same program at very different speeds, because not every instruction costs the same number of cycles. A branch is not an add, and a memory reference is not either. The honest single number for comparing them is the effective cycles per instruction — but the number that tells an engineer what to optimise is different: which class of instruction is actually consuming the clock.

A class can dominate the cycle budget while being nowhere near the most frequent, which is exactly the case people miss.

Write the tool that reports both.

```text
      sum over classes of (count * cycles each)
CPI = -----------------------------------------
            sum over classes of count

dominant class = the class with the largest (count * cycles each)
```

### Input Format
- Line 1: an integer `k`, the number of instruction classes
- Next `k` lines: the class name, the number of instructions in it, and the cycles each one costs

### Output Format
- Line 1: the total cycles as an integer, then the effective cycles per instruction to exactly 4 decimal places
- Line 2: the name of the class consuming the most cycles, and the cycles it consumed. If two classes tie, report the one that appears first in the input.

### Constraints
- `1 <= k <= 20`
- `1 <= instruction count <= 1000000`
- `1 <= cycles per instruction <= 200`
- Class names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / alu 50 1 / load 30 2 / branch 20 4` | `190 1.9000 / branch 80` |
| 2 | `1 / alu 1 1` | `1 1.0000 / alu 1` |
| 3 | `1 / load 1000000 7` | `7000000 7.0000 / load 7000000` |
| 4 | `2 / alu 1 1 / fpu 1 9` | `10 5.0000 / fpu 9` |
| 5 | `4 / alu 40 1 / load 25 3 / store 25 5 / fpu 10 10` | `340 3.4000 / store 125` |
| 6 | `5 / a 10 1 / b 10 1 / c 10 1 / d 10 1 / e 10 1` | `50 1.0000 / a 10` |
| 7 | `3 / vector 1 100 / alu 1 1 / branch 1 1` | `102 34.0000 / vector 100` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(classes):
    total_i = sum(c for _n, c, _k in classes)
    total_c = sum(c * k for _n, c, k in classes)
    best = 0
    for i in range(len(classes)):
        if classes[i][1] * classes[i][2] > classes[best][1] * classes[best][2]:
            best = i
    name, count, cycles = classes[best]
    return total_c, total_c / total_i, name, count * cycles


k = int(input())
classes = []
for _ in range(k):
    p = input().split()
    classes.append((p[0], int(p[1]), int(p[2])))
tc, cpi, name, share = solution(classes)
print(f"{tc} {cpi:.4f}")
print(name, share)
```

---

## Question 3 - Classify Faulting Addresses for a Crash Report (easy)

A crash reporting service collects faulting addresses from thousands of devices, and on its own an address says nothing. Against the process memory map it says a great deal: an address in text means an instruction fetch went wrong, in data or bss a global was involved, in the heap an allocation was, and on the stack a local was. An address in none of them was never part of the process at all, which is the most informative answer of the lot and the one the triage team counts.

Write the classifier.

### Input Format
- Line 1: an integer `s`, the number of regions
- Next `s` lines: a region name, its base address, and its size in bytes
- Next line: an integer `q`, the number of faulting addresses
- Next `q` lines: one address each

### Output Format
- One line per address, in input order: the name of the region containing it, or `UNMAPPED` if no region does. A region covers addresses from its base up to but not including base plus size.
- A final line: the number of addresses that were `UNMAPPED`.

### Constraints
- `1 <= s <= 50`, `1 <= q <= 10000`
- `0 <= base, size, address <= 1000000000`
- Regions never overlap; a region of size `0` contains no addresses
- Region names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / text 4096 4096 / data 8192 1024 / heap 16384 8192 / stack 131072 4096 / 3 / 5000 / 16384 / 99999` | `text / heap / UNMAPPED / 1` |
| 2 | `1 / text 0 1 / 1 / 0` | `text / 0` |
| 3 | `1 / text 0 1 / 1 / 1` | `UNMAPPED / 1` |
| 4 | `2 / a 100 10 / b 110 10 / 4 / 99 / 100 / 109 / 110` | `UNMAPPED / a / a / b / 1` |
| 5 | `3 / text 1000 100 / data 1100 100 / heap 1200 100 / 3 / 1099 / 1100 / 1299` | `text / data / heap / 0` |
| 6 | `4 / text 0 4096 / data 4096 4096 / heap 8192 100000 / stack 1000000 8192 / 6 / 0 / 4095 / 4096 / 108191 / 999999 / 1008191` | `text / text / data / heap / UNMAPPED / stack / 1` |
| 7 | `2 / heap 500 0 / stack 600 1 / 3 / 500 / 600 / 601` | `UNMAPPED / stack / UNMAPPED / 2` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(segs, addrs):
    out = []
    unmapped = 0
    for a in addrs:
        hit = "UNMAPPED"
        for name, base, size in segs:
            if base <= a < base + size:
                hit = name
                break
        if hit == "UNMAPPED":
            unmapped += 1
        out.append(hit)
    return out, unmapped


s = int(input())
segs = []
for _ in range(s):
    name, base, size = input().split()
    segs.append((name, int(base), int(size)))
q = int(input())
addrs = [int(input()) for _ in range(q)]
rows, unmapped = solution(segs, addrs)
for r in rows:
    print(r)
print(unmapped)
```

---

## Question 4 - Admit Devices to a Saturated Bus (easy)

An outside-broadcast van has more capture cards on its bus than the bus can feed, and the engineer commissioning it needs to know which card gets starved before the first live cross.

Devices do not talk to the CPU directly; they share a bus, and a bus has a fixed capacity. When the devices attached to it want more bandwidth in total than the bus can carry, somebody has to be told no.

An autonomous shuttle being commissioned in Bengaluru has more sensors on its bus than the bus can feed. The controller admits devices in the order they were registered, giving each its full demand if the remaining capacity covers it and starving it otherwise — it does not hand out partial allocations, because a sensor running at half its required bandwidth is worse than one that is plainly offline. The integration team needs to know which device was starved first, because that is where the registration order has to change.

Write the admission tool.

### Input Format
- Line 1: two integers — the bus capacity in MB/s, and the number of devices
- Next lines: a device name and its demand in MB/s, in registration order

### Output Format
- Line 1: three integers — the total demand of all devices, the number admitted, and the number starved
- Line 2: the name of the first device that was starved, or `NONE` if every device was admitted

### Constraints
- `0 <= capacity <= 1000000`
- `1 <= number of devices <= 10000`
- `0 <= demand <= 1000000`
- Device names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `500 4 / camera 100 / lidar 250 / radar 200 / gps 50` | `600 3 1 / radar` |
| 2 | `1 1 / solo 1` | `1 1 0 / NONE` |
| 3 | `1 1 / solo 2` | `2 0 1 / solo` |
| 4 | `100 3 / big 100 / small 1 / zero 0` | `101 2 1 / small` |
| 5 | `0 3 / a 0 / b 0 / c 0` | `0 3 0 / NONE` |
| 6 | `1000 6 / hog 999 / x 1 / y 1 / z 0 / w 0 / v 1` | `1002 4 2 / y` |
| 7 | `6000 8 / c1 1200 / c2 1200 / c3 1200 / c4 1200 / c5 1200 / c6 1200 / tiny 1 / huge 5999` | `13200 5 3 / c6` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(capacity, devices):
    remaining = capacity
    served = starved = total = 0
    first = "NONE"
    for name, d in devices:
        total += d
        if d <= remaining:
            remaining -= d
            served += 1
        else:
            starved += 1
            if first == "NONE":
                first = name
    return total, served, starved, first


capacity, n = map(int, input().split())
devices = []
for _ in range(n):
    name, demand = input().split()
    devices.append((name, int(demand)))
total, served, starved, first = solution(capacity, devices)
print(total, served, starved)
print(first)
```

---

## Question 5 - Split a Profiler Trace by Processor Mode (easy)

A ride-hailing backend shows a latency spike every evening, and the profiler says two thirds of the time is being spent in the kernel. The team is about to start optimising application code anyway.

When a profiler reports that a program spent two thirds of its time in the kernel, it is not measuring a different program — it is measuring the same thread on the other side of the mode bit. A system call switches the processor into kernel mode; the return switches it back. The time in between is time the program's own instructions were not running.

An engineer investigating a latency spike needs two things from the trace: the overall split, and the single longest uninterrupted stretch spent in the kernel, because one 600 ms excursion is a very different problem from sixty 10 ms ones even though they total the same.

The machine starts in user mode at time zero and the run ends at a known time.

### Input Format
- Line 1: two integers — the number of transition events, and the timestamp at which the run ends
- Next lines: one event each, a timestamp and the transition kind, either `SYSCALL` or `RETURN`

### Output Format
- One line: three integers — total time in user mode, total time in kernel mode, and the longest single uninterrupted stretch spent in kernel mode.

### Constraints
- `0 <= number of events <= 100000`
- Timestamps are non-decreasing, start at `0` or later, and never exceed the end time
- `1 <= end time <= 1000000000`
- A `RETURN` while already in user mode leaves the machine in user mode

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 100 / 20 SYSCALL / 50 RETURN` | `70 30 30` |
| 2 | `0 10` | `10 0 0` |
| 3 | `1 10 / 0 SYSCALL` | `0 10 10` |
| 4 | `1 10 / 10 SYSCALL` | `10 0 0` |
| 5 | `4 40 / 0 SYSCALL / 10 RETURN / 20 SYSCALL / 30 RETURN` | `20 20 10` |
| 6 | `6 1000 / 100 SYSCALL / 110 RETURN / 200 SYSCALL / 800 RETURN / 900 SYSCALL / 950 RETURN` | `340 660 600` |
| 7 | `3 500 / 0 SYSCALL / 250 RETURN / 250 SYSCALL` | `0 500 250` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(T, events):
    user = kernel = longest = 0
    mode = 0
    last = 0
    for t, kind in events:
        span = t - last
        if mode == 0:
            user += span
        else:
            kernel += span
            longest = max(longest, span)
        last = t
        mode = 1 if kind == "SYSCALL" else 0
    span = T - last
    if mode == 0:
        user += span
    else:
        kernel += span
        longest = max(longest, span)
    return user, kernel, longest


n, T = map(int, input().split())
events = []
for _ in range(n):
    t, kind = input().split()
    events.append((int(t), kind))
print(*solution(T, events))
```

---

## Question 6 - Find the Layer That Costs the Most (medium)

A point-of-sale vendor is being blamed for slow card authorisations, and each of the five layers in its stack has an owner insisting the delay is somewhere else.

Abstraction is not free. Every layer between a program and the hardware adds latency, and the layers near the bottom pay that cost on behalf of every request that reaches them, not just the ones aimed at them. When a team goes looking for where the time went, the answer is rarely the layer they were thinking about.

The stack is numbered from 0 at the hardware up to `L-1` at the application. A request reaching down to level `j` passes through every layer from `j` up to `L-1`, twice — once down and once back. Each layer adds its own fixed latency on each pass.

Write the tool that names the layer to attack first.

```text
contribution of layer i = 2 * latency(i) * (number of requests that reach level i or below)
```

### Input Format
- Line 1: an integer `L`, the number of layers
- Line 2: `L` integers, the latency added by each layer, from level 0 upward
- Line 3: an integer `n`, the number of requests
- Line 4: `n` integers, the lowest level each request reaches

### Output Format
- One line: three integers — the index of the layer contributing the most total latency, that layer's contribution, and the total across all layers. If two layers tie, report the lower index.

### Constraints
- `1 <= L <= 50`, `1 <= n <= 10000`
- `0 <= latency <= 1000000`
- `0 <= level < L`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / 5 20 100 400 / 3 / 0 2 3` | `3 2400 2850` |
| 2 | `1 / 7 / 1 / 0` | `0 14 14` |
| 3 | `3 / 1 1 1 / 1 / 0` | `0 2 6` |
| 4 | `3 / 10 10 10 / 3 / 2 2 2` | `2 60 60` |
| 5 | `5 / 2 4 8 16 32 / 4 / 0 1 2 3` | `4 256 452` |
| 6 | `4 / 1000 1 1 1 / 2 / 0 0` | `0 4000 4012` |
| 7 | `6 / 3 9 27 81 243 729 / 6 / 5 4 3 2 1 0` | `5 8748 12030` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(lat, levels):
    L = len(lat)
    contrib = [0] * L
    for j in levels:
        for i in range(j, L):
            contrib[i] += 2 * lat[i]
    best = 0
    for i in range(L):
        if contrib[i] > contrib[best]:
            best = i
    return best, contrib[best], sum(contrib)


L = int(input())
lat = list(map(int, input().split()))
n = int(input())
levels = list(map(int, input().split()))
print(*solution(lat, levels))
```

---

## Question 7 - Decode an Instruction Stream and Flag Privilege (medium)

A set-top box maker has to verify that a firmware image contains no privileged instructions before it is signed, and the only artefact available is the raw instruction stream.

Decoding is the middle step of the instruction cycle, and it is not a metaphor — it is bit manipulation. The instruction the processor fetched is a single number, and the control unit pulls it apart by shifting and masking. Nothing about the number says where the fields are; the encoding is a convention the hardware is built around.

The verifier has to decode the captured instruction stream and, at the same time, count how many of those instructions are privileged — the ones that will trap if the stream is ever replayed in user mode. Whether an opcode is privileged is a property of the machine, supplied separately.

The 16-bit instruction word is laid out as follows, with bit 15 the most significant.

| Bits | Field | Width |
| ---- | ----- | ----: |
| 15-12 | opcode | 4 |
| 11-10 | destination register | 2 |
| 9-8 | source register | 2 |
| 7-0 | immediate value | 8 |

### Input Format
- Line 1: a count followed by that many opcode numbers that are privileged on this machine
- Line 2: an integer `n`, the number of instruction words
- Next `n` lines: one instruction word each, as a decimal integer

### Output Format
- One line per instruction, in input order: the opcode, destination register, source register and immediate value
- A final line: the number of instructions whose opcode is privileged

### Constraints
- `1 <= n <= 10000`
- `0 <= instruction word <= 65535`
- The privileged list holds between `0` and `16` distinct opcodes, each from `0` to `15`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 9 15 / 2 / 4660 / 65535` | `1 0 2 52 / 15 3 3 255 / 1` |
| 2 | `0 / 1 / 0` | `0 0 0 0 / 0` |
| 3 | `1 15 / 1 / 65535` | `15 3 3 255 / 1` |
| 4 | `3 1 2 3 / 3 / 4096 / 8192 / 12288` | `1 0 0 0 / 2 0 0 0 / 3 0 0 0 / 3` |
| 5 | `1 0 / 4 / 255 / 256 / 1024 / 4095` | `0 0 0 255 / 0 0 1 0 / 0 1 0 0 / 0 3 3 255 / 4` |
| 6 | `2 8 9 / 5 / 37008 / 1285 / 61680 / 32896 / 21845` | `9 0 0 144 / 0 1 1 5 / 15 0 0 240 / 8 0 0 128 / 5 1 1 85 / 2` |
| 7 | `1 0 / 6 / 1 / 2 / 4 / 8 / 16 / 32` | `0 0 0 1 / 0 0 0 2 / 0 0 0 4 / 0 0 0 8 / 0 0 0 16 / 0 0 0 32 / 6` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(words, privileged):
    rows = []
    priv_count = 0
    for w in words:
        op = (w >> 12) & 0xF
        rows.append((op, (w >> 10) & 0x3, (w >> 8) & 0x3, w & 0xFF))
        if op in privileged:
            priv_count += 1
    return rows, priv_count


privileged = set(map(int, input().split()[1:]))
n = int(input())
words = [int(input()) for _ in range(n)]
rows, priv_count = solution(words, privileged)
for row in rows:
    print(*row)
print(priv_count)
```

---

## Question 8 - Measure Spatial Locality of an Access Trace (medium)

A weather model runs half as fast on a new cluster as on the machine it replaced, despite identical instruction counts. The porting team suspects the access pattern rather than the hardware.

The memory hierarchy is a bet. It pays off only because real programs do not touch memory at random — they touch addresses near the ones they just touched. Hardware exploits this by moving whole blocks rather than single bytes, so the useful question about a program is not how many addresses it touched but how few distinct blocks those addresses fell into.

A team deciding whether a workload is worth optimising for cache wants the concentration figures before they commit.

An address belongs to the block found by integer division of the address by the block size. Two consecutive accesses landing in the same block are a run, and runs are the clearest sign of spatial locality.

### Input Format
- Line 1: two integers — the block size in bytes, and the number of accesses
- Line 2: that many integers, the addresses accessed in order

### Output Format
- One line: the number of distinct blocks touched, the average accesses per distinct block to exactly 4 decimal places, and the number of accesses that landed in the same block as the access immediately before them.

### Constraints
- `1 <= block size <= 1000000`
- `1 <= number of accesses <= 100000`
- `0 <= address <= 1000000000`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `64 6 / 0 8 16 200 208 4096` | `3 2.0000 3` |
| 2 | `1 1 / 0` | `1 1.0000 0` |
| 3 | `16 4 / 0 1 2 3` | `1 4.0000 3` |
| 4 | `16 4 / 0 16 32 48` | `4 1.0000 0` |
| 5 | `8 7 / 0 100 0 100 0 100 0` | `2 3.5000 0` |
| 6 | `4096 10 / 0 1 4095 4096 8192 8193 4096 0 12288 12289` | `4 2.5000 4` |
| 7 | `32 12 / 1000 1001 1002 1003 5000 5001 1000 9999 9998 9997 2 3` | `4 3.0000 7` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(block, addrs):
    blocks = [a // block for a in addrs]
    distinct = len(set(blocks))
    same = sum(1 for i in range(1, len(blocks)) if blocks[i] == blocks[i - 1])
    return distinct, len(addrs) / distinct, same


block, n = map(int, input().split())
addrs = list(map(int, input().split()))
d, ratio, same = solution(block, addrs)
print(f"{d} {ratio:.4f} {same}")
```

---

## Question 9 - Apply a Relocation Table at Load Time (medium)

A smart-card vendor is writing the loader that places applets into card memory, and a single wrong fixup produces a card that passes testing and fails in the field.

A compiled object file does not know where in memory it will end up, so it cannot write down final addresses. Instead it leaves holes and records a relocation entry for each one, saying how to fill it in once the load address is known. The loader does the arithmetic. An absolute relocation wants the real address of a target; a relative one wants the distance from the hole to the target, which is what a jump instruction actually encodes.

A team writing a minimal loader for a Hyderabad firmware target needs this step implemented exactly, because an off-by-one here produces a jump to nowhere rather than an error.

```text
for an entry with addend a at offset off, loaded at address base:

    ABS entry value = base + a
    REL entry value = a - (base + off)
```

### Input Format
- Line 1: an integer, the address the object was loaded at
- Line 2: an integer `n`, the number of relocation entries
- Next `n` lines: the entry type (`ABS` or `REL`), the offset of the hole within the object, and the addend

### Output Format
- One line: the `n` resolved values in input order, space-separated. Values may be negative.

### Constraints
- `1 <= n <= 10000`
- `0 <= load base, offset <= 1000000000`
- `-1000000000 <= addend <= 2000000000`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4096 / 3 / ABS 0 100 / REL 8 5000 / ABS 16 0` | `4196 896 4096` |
| 2 | `0 / 1 / ABS 0 0` | `0` |
| 3 | `1000 / 1 / REL 0 1000` | `0` |
| 4 | `65536 / 4 / ABS 0 1 / ABS 4 2 / ABS 8 3 / ABS 12 4` | `65537 65538 65539 65540` |
| 5 | `2048 / 4 / REL 0 2048 / REL 4 2048 / REL 8 2048 / REL 12 2048` | `0 -4 -8 -12` |
| 6 | `1048576 / 5 / ABS 0 1048576 / REL 32 0 / ABS 64 999999 / REL 128 2097152 / ABS 256 1` | `2097152 -1048608 2048575 1048448 1048577` |
| 7 | `16 / 6 / REL 1 0 / ABS 2 -16 / REL 3 100 / ABS 4 -1 / REL 5 21 / ABS 6 16` | `-17 0 81 15 0 32` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(base, entries):
    out = []
    for kind, off, addend in entries:
        if kind == "ABS":
            out.append(base + addend)
        else:
            out.append(addend - (base + off))
    return out


base = int(input())
n = int(input())
entries = []
for _ in range(n):
    p = input().split()
    entries.append((p[0], int(p[1]), int(p[2])))
print(" ".join(map(str, solution(base, entries))))
```

---

## Question 10 - Size a Firmware Image Two Ways (medium)

A drone manufacturer has to fit its flight firmware and six applications onto a 4 MB flash part, and the build currently overflows it by a third.

A statically linked program carries its libraries inside it: the binary is self-contained, and every program using a library gets its own copy. A dynamically linked one keeps only a reference, and the library sits on disk once for the whole system no matter how many programs need it. The trade-off is exactly this duplication, and on a device with limited flash it decides the answer.

A team fitting a firmware image onto a 4 MB part needs the two totals before choosing.

### Input Format
- Line 1: an integer `m`, the number of libraries
- Next `m` lines: a library name and its size in bytes
- Next line: an integer `n`, the number of programs
- Next `n` lines: the program's own code size, the number of libraries it uses, then that many library names

### Output Format
- One line: three integers — the total bytes under static linking, the total under dynamic linking, and the bytes saved by dynamic linking.

### Constraints
- `1 <= m <= 100`, `1 <= n <= 1000`
- `0 <= library size, program size <= 10000000`
- A program never names the same library twice; every name it uses exists
- Library names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 / libc 800 / libm 200 / 3 / 50 2 libc libm / 30 1 libc / 20 0` | `1900 1100 800` |
| 2 | `1 / libc 100 / 1 / 10 1 libc` | `110 110 0` |
| 3 | `1 / libc 100 / 1 / 10 0` | `10 10 0` |
| 4 | `2 / liba 1 / libb 1 / 2 / 0 1 liba / 0 1 libb` | `2 2 0` |
| 5 | `3 / libc 1000 / libssl 4000 / libz 500 / 4 / 100 3 libc libssl libz / 100 3 libc libssl libz / 100 3 libc libssl libz / 100 3 libc libssl libz` | `22400 5900 16500` |
| 6 | `3 / x 10 / y 20 / z 30 / 3 / 1 1 x / 2 1 y / 3 1 z` | `66 66 0` |
| 7 | `4 / libc 2048 / libpthread 512 / libdl 128 / librt 256 / 5 / 400 4 libc libpthread libdl librt / 300 2 libc libdl / 200 1 libc / 100 0 / 50 3 libpthread librt libdl` | `9114 3994 5120` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(libsize, programs):
    static = dynamic = 0
    used = set()
    for own, libs in programs:
        static += own + sum(libsize[l] for l in libs)
        dynamic += own
        used.update(libs)
    dynamic += sum(libsize[l] for l in used)
    return static, dynamic, static - dynamic


m = int(input())
libsize = {}
for _ in range(m):
    name, size = input().split()
    libsize[name] = int(size)
n = int(input())
programs = []
for _ in range(n):
    p = input().split()
    programs.append((int(p[0]), p[2:]))
print(*solution(libsize, programs))
```

---

## Question 11 - Arbitrate Pending Interrupt Lines (medium)

A crash-test lab loses samples from one data acquisition channel whenever several instruments fire together, and the vendor insists the board is within specification.

Several devices can want attention at the same moment, and the processor can service only one. The interrupt controller decides. Each line carries a priority, and the processor itself runs at a priority level while inside a handler — an interrupt at or below that level waits, which is what stops a slow device from interrupting the handler servicing a fast one. Separately, a line can be masked, in which case it is ignored regardless of how urgent it claims to be.

A team debugging a dropped-sample fault on a data acquisition board needs to know, for a captured snapshot of the controller, which line wins and how many are being held back.

### Input Format
- Line 1: two integers — the priority level the processor is currently running at, and the number of pending lines
- Next lines: three integers each — the line number, its priority, and its mask flag (`1` if masked, `0` if not)

### Output Format
- One line: three integers — the line serviced, its priority, and the number of pending lines blocked. If no line can be serviced, report `-1 -1` followed by the blocked count. A line is serviced only if it is unmasked and its priority is strictly greater than the processor's level; ties on priority go to the lower line number.

### Constraints
- `1 <= number of pending lines <= 1000`
- `0 <= processor level, priority <= 255`
- `0 <= line number <= 1000`, all line numbers distinct

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 4 / 0 1 0 / 1 5 0 / 2 7 1 / 3 5 0` | `1 5 2` |
| 2 | `0 1 / 0 1 0` | `0 1 0` |
| 3 | `5 1 / 0 5 0` | `-1 -1 1` |
| 4 | `0 3 / 0 9 1 / 1 9 1 / 2 9 1` | `-1 -1 3` |
| 5 | `3 4 / 7 4 0 / 2 4 0 / 9 4 0 / 4 4 0` | `2 4 0` |
| 6 | `0 6 / 5 1 0 / 4 2 0 / 3 3 0 / 2 4 0 / 1 5 0 / 0 6 0` | `0 6 0` |
| 7 | `10 5 / 0 10 0 / 1 11 1 / 2 12 0 / 3 12 0 / 4 9 0` | `2 12 3` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(cpu_level, lines):
    best = None
    blocked = 0
    for num, pri, masked in lines:
        if masked == 1 or pri <= cpu_level:
            blocked += 1
            continue
        if best is None or pri > best[1] or (pri == best[1] and num < best[0]):
            best = (num, pri)
    if best is None:
        return -1, -1, blocked
    return best[0], best[1], blocked


cpu_level, n = map(int, input().split())
lines = []
for _ in range(n):
    a, b, c = map(int, input().split())
    lines.append((a, b, c))
print(*solution(cpu_level, lines))
```

---

## Question 12 - Detect Conflicting Device Claims (medium)

A print bureau produced a run of jobs with pages from different customers interleaved, and the operator swears no two jobs were sent at the same time. The audit log of device claims says otherwise.

This is the argument that makes an operating system necessary. A printer, a scanner or a tape drive cannot be used by two programs at once — not slowly, not unfairly, but not at all, because the output would be interleaved garbage. Without something standing between the programs and the device, nothing stops two of them claiming it over the same stretch of time.

An audit tool has a log of exclusive claims that programs made directly on devices, from a system built before an arbitration layer was introduced. The team wants to know how bad it was and which device to protect first.

A claim covers the interval from its start up to but not including its end, so a claim ending exactly when another begins is not a conflict.

### Input Format
- Line 1: an integer `n`, the number of claims
- Next `n` lines: a device name, the claim's start time, and its end time

### Output Format
- Line 1: the total number of conflicting pairs across all devices
- Line 2: the device with the most conflicting pairs, or `NONE` if there are no conflicts anywhere. If two devices tie, report the one alphabetically first.

### Constraints
- `1 <= n <= 2000`
- `0 <= start < end <= 1000000000`
- Device names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / printer 0 10 / printer 5 15 / scanner 0 5 / scanner 5 10` | `1 / printer` |
| 2 | `1 / printer 0 1` | `0 / NONE` |
| 3 | `2 / printer 0 5 / printer 5 10` | `0 / NONE` |
| 4 | `2 / printer 0 5 / printer 4 10` | `1 / printer` |
| 5 | `6 / disk 0 100 / disk 10 20 / disk 30 40 / tape 0 1 / tape 0 1 / tape 0 1` | `5 / tape` |
| 6 | `5 / a 0 10 / b 0 10 / c 0 10 / a 5 6 / b 5 6` | `2 / a` |
| 7 | `8 / net 0 1000 / net 100 200 / net 150 250 / net 900 1100 / usb 0 1 / usb 1 2 / usb 2 3 / usb 3 4` | `4 / net` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(claims):
    per = {}
    for dev, s, e in claims:
        per.setdefault(dev, []).append((s, e))
    total = 0
    best = None
    for dev in sorted(per):
        iv = per[dev]
        c = 0
        for i in range(len(iv)):
            for j in range(i + 1, len(iv)):
                if iv[i][0] < iv[j][1] and iv[j][0] < iv[i][1]:
                    c += 1
        total += c
        if c > 0 and (best is None or c > best[1]):
            best = (dev, c)
    return total, best[0] if best else "NONE"


n = int(input())
claims = []
for _ in range(n):
    d, s, e = input().split()
    claims.append((d, int(s), int(e)))
total, dev = solution(claims)
print(total)
print(dev)
```

---

## Question 13 - Enforce Per-User Resource Quotas (medium)

A video rendering farm keeps being taken down by one artist's overnight job, and the studio has been told to put per-user ceilings in place before the next delivery.

Handing out resources is only half of resource management; the other half is refusing to. A shared machine gives every account a ceiling, and the kernel checks each request against what that account already holds before granting it. A request that would push a user over their ceiling is denied outright — the user keeps what they had, and the denial is recorded, because a pattern of denials is what tells an administrator the quota is set wrong rather than the user being greedy.

Write the enforcement layer.

### Input Format
- Line 1: an integer `m`, the number of users
- Next `m` lines: a user id and that user's quota
- Next line: an integer `n`, the number of requests
- Next `n` lines: a user id, the request kind (`alloc` or `free`), and an amount

### Output Format
- One line per user, in ascending user-id order: the user id, their final usage, and the number of requests they had denied. A release never takes usage below zero.

### Constraints
- `1 <= m <= 1000`, `1 <= n <= 10000`
- `1 <= user id <= 1000000`, all user ids distinct
- `0 <= quota, amount <= 1000000`
- Every request names a user that exists

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 / 1 100 / 2 50 / 4 / 1 alloc 60 / 1 alloc 50 / 2 alloc 50 / 2 alloc 1` | `1 60 1 / 2 50 1` |
| 2 | `1 / 5 10 / 1 / 5 alloc 10` | `5 10 0` |
| 3 | `1 / 5 10 / 1 / 5 alloc 11` | `5 0 1` |
| 4 | `1 / 5 0 / 2 / 5 alloc 0 / 5 free 5` | `5 0 0` |
| 5 | `2 / 1 100 / 2 100 / 6 / 1 alloc 100 / 1 free 100 / 1 alloc 100 / 2 alloc 101 / 2 alloc 100 / 2 free 1000` | `1 100 0 / 2 0 1` |
| 6 | `3 / 7 20 / 8 20 / 9 20 / 6 / 7 alloc 21 / 8 alloc 20 / 9 alloc 19 / 7 alloc 20 / 8 alloc 1 / 9 alloc 2` | `7 20 1 / 8 20 1 / 9 19 1` |
| 7 | `2 / 1 1000000 / 2 1 / 8 / 1 alloc 999999 / 1 alloc 1 / 1 alloc 1 / 1 free 1000000 / 1 alloc 1000000 / 2 alloc 1 / 2 alloc 1 / 2 free 1` | `1 1000000 1 / 2 0 1` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(quotas, reqs):
    usage = {u: 0 for u in quotas}
    denials = {u: 0 for u in quotas}
    for u, kind, amt in reqs:
        if kind == "alloc":
            if usage[u] + amt <= quotas[u]:
                usage[u] += amt
            else:
                denials[u] += 1
        else:
            usage[u] = max(0, usage[u] - amt)
    return usage, denials


m = int(input())
quotas = {}
for _ in range(m):
    u, q = map(int, input().split())
    quotas[u] = q
n = int(input())
reqs = []
for _ in range(n):
    p = input().split()
    reqs.append((int(p[0]), p[1], int(p[2])))
usage, denials = solution(quotas, reqs)
for u in sorted(quotas):
    print(u, usage[u], denials[u])
```

---

## Question 14 - Check Whether a Real-Time Task Set Fits (medium)

An industrial robot integrator has been asked to add a vision task to a controller that already runs three motion tasks, and the safety assessor will not sign off without the arithmetic.

A real-time operating system is not a fast one — it is a predictable one. What matters is whether the work fits. Each periodic task needs a worst-case amount of processor time every period, and the fraction of the processor it consumes is that time divided by that period. Add those fractions across every task and you have the total demand. Above one, the processor is being asked for more time than exists, and no amount of cleverness will make every deadline.

An engineer integrating a new feature into a vehicle controller needs the total, the verdict, and the name of the task consuming the largest share — because if the set does not fit, that is the one to argue about.

```text
U = the sum over all tasks of (execution time / period)
```

### Input Format
- Line 1: an integer `n`, the number of periodic tasks
- Next `n` lines: the task name, its worst-case execution time, and its period

### Output Format
- Line 1: the total utilisation to exactly 4 decimal places, then `1` if the utilisation is at most one and `0` if it exceeds one
- Line 2: the name of the task with the largest individual utilisation and that utilisation to exactly 4 decimal places. If two tasks tie, report the one appearing first in the input.

### Constraints
- `1 <= n <= 1000`
- `1 <= execution time <= 1000000`
- `1 <= period <= 1000000`
- Task names are lowercase letters, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / brake 1 4 / steer 2 8 / telemetry 1 16` | `0.5625 1 / brake 0.2500` |
| 2 | `1 / solo 1 1` | `1.0000 1 / solo 1.0000` |
| 3 | `1 / solo 2 1` | `2.0000 0 / solo 2.0000` |
| 4 | `2 / a 1 2 / b 1 2` | `1.0000 1 / a 0.5000` |
| 5 | `2 / a 1 2 / b 1 3` | `0.8333 1 / a 0.5000` |
| 6 | `4 / w 10 100 / x 20 200 / y 30 300 / z 40 400` | `0.4000 1 / w 0.1000` |
| 7 | `5 / a 1 4 / b 1 4 / c 1 4 / d 1 4 / e 1 4` | `1.2500 0 / a 0.2500` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(tasks):
    u = sum(c / t for _n, c, t in tasks)
    best = 0
    for i in range(len(tasks)):
        if tasks[i][1] / tasks[i][2] > tasks[best][1] / tasks[best][2]:
            best = i
    name, c, t = tasks[best]
    return u, 1 if u <= 1.0 + 1e-12 else 0, name, c / t


n = int(input())
tasks = []
for _ in range(n):
    p = input().split()
    tasks.append((p[0], int(p[1]), int(p[2])))
u, ok, name, share = solution(tasks)
print(f"{u:.4f} {ok}")
print(f"{name} {share:.4f}")
```

---

## Question 15 - Order Kernel Modules for Loading (medium)

An appliance vendor's build pipeline started producing images that hang partway through boot, and the only change was a new module added to the manifest.

A modular kernel is not one program but a set of pieces loaded in an order that respects what each piece needs. A file system module is useless before the block device layer it sits on exists, so the loader has to work out an order in which nothing is loaded before its dependencies. When the dependencies form a cycle no such order exists, and the load must be abandoned rather than half-attempted.

A build team wants the order to be reproducible across machines, so where several orders are valid, the tool must pick the alphabetically smallest.

### Input Format
- Line 1: an integer `k`, the number of modules
- Line 2: the `k` module names, space-separated
- Next line: an integer `d`, the number of dependency edges
- Next `d` lines: two module names, meaning the first must be loaded before the second

### Output Format
- One line: the module names in a valid load order, space-separated, or `CYCLE` if no valid order exists.

### Constraints
- `1 <= k <= 500`, `0 <= d <= 5000`
- Module names are lowercase letters and digits, at most 20 characters, all distinct
- Every edge names modules that exist; the same edge appears only once

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / vfs ext4 blockdev sched / 3 / blockdev ext4 / ext4 vfs / sched vfs` | `blockdev ext4 sched vfs` |
| 2 | `1 / core / 0` | `core` |
| 3 | `2 / a b / 2 / a b / b a` | `CYCLE` |
| 4 | `3 / c b a / 0` | `a b c` |
| 5 | `3 / a b c / 2 / c b / b a` | `c b a` |
| 6 | `5 / net usb pci scsi core / 4 / core pci / pci usb / pci scsi / core net` | `core net pci scsi usb` |
| 7 | `6 / m1 m2 m3 m4 m5 m6 / 6 / m1 m2 / m2 m3 / m3 m4 / m4 m5 / m5 m6 / m6 m1` | `CYCLE` |

### Reference solution

**python** - verified on all 7 testcases

```python
import heapq


def solution(modules, deps):
    indeg = {m: 0 for m in modules}
    adj = {m: [] for m in modules}
    for a, b in deps:
        adj[a].append(b)
        indeg[b] += 1
    heap = [m for m in modules if indeg[m] == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        m = heapq.heappop(heap)
        order.append(m)
        for nxt in adj[m]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                heapq.heappush(heap, nxt)
    if len(order) != len(modules):
        return None
    return order


k = int(input())
modules = input().split()
d = int(input())
deps = [tuple(input().split()) for _ in range(d)]
order = solution(modules, deps)
print(" ".join(order) if order else "CYCLE")
```

---

## Question 16 - Place Working Sets in the Memory Hierarchy (hard)

A database host is being sized for six services that will share it, and the capacity planner has each service's working set and the machine's cache and memory figures.

Each level of the memory hierarchy is faster and smaller than the one below it, and that pairing is the whole design: the fast levels cannot hold everything, so something has to decide what goes where.

A capacity planner sizing a shared machine takes the set of programs that will run on it and, for each one in admission order, places its working set — the memory it actively touches — in the fastest level that still has room. An early program can take space a later one needed more, which is exactly the effect the planner is trying to see before committing. A working set too large for any level, or arriving after the space is gone, ends up served by the slowest level, which always accepts.

Write the planner. A program served by a level pays that level's access time for every byte of its working set.

### Input Format
- Line 1: an integer `L`, the number of levels, fastest first
- Line 2: `L` integers, the capacity of each level in MB
- Line 3: `L` integers, the access time of each level
- Line 4: an integer `n`, the number of programs
- Line 5: `n` integers, the working-set size of each program in MB, in admission order

### Output Format
- Line 1: `L` integers, the number of programs served by each level
- Line 2: a single integer, the total access cost across all programs

### Constraints
- `1 <= L <= 6`, `1 <= n <= 10000`
- `0 <= capacity <= 1000000`
- `1 <= access time <= 1000`
- `0 <= working-set size <= 1000000`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / 8 64 1024 / 1 10 100 / 4 / 4 4 32 512` | `2 1 1 / 51528` |
| 2 | `1 / 10 / 5 / 1 / 3` | `1 / 15` |
| 3 | `2 / 1 100 / 1 50 / 3 / 1 1 1` | `1 2 / 101` |
| 4 | `3 / 0 0 0 / 1 2 3 / 2 / 5 5` | `0 0 2 / 30` |
| 5 | `3 / 16 128 4096 / 2 20 200 / 6 / 16 1 64 64 2048 2048` | `1 2 3 / 833332` |
| 6 | `4 / 2 8 32 256 / 1 5 25 125 / 8 / 1 1 1 1 8 8 16 200` | `2 2 3 1 / 25812` |
| 7 | `2 / 1000000 1000000 / 1 1000 / 5 / 999999 2 1000000 1 1` | `2 3 / 1001003000` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(caps, times, wsets):
    L = len(caps)
    remaining = list(caps)
    counts = [0] * L
    total = 0
    for w in wsets:
        for i in range(L):
            if remaining[i] >= w:
                remaining[i] -= w
                counts[i] += 1
                total += times[i] * w
                break
        else:
            counts[L - 1] += 1
            total += times[L - 1] * w
    return counts, total


L = int(input())
caps = list(map(int, input().split()))
times = list(map(int, input().split()))
n = int(input())
wsets = list(map(int, input().split()))
counts, total = solution(caps, times, wsets)
print(*counts)
print(total)
```

---

## Question 17 - Size the Stack a Call Chain Needs (hard)

An implantable device's firmware faulted in the field after a rarely taken branch ran three functions deeper than testing ever did. The regulator wants the worst-case stack figure, not a measured one.

The stack is the one region of a process whose size nobody declares. It grows by one frame every time a function is entered and shrinks by one when that function returns, so the memory a program needs is set by the deepest chain of calls it ever makes, not by the number of functions it contains. Each frame holds the caller's saved registers plus the function's locals, and the whole frame is rounded up so the next one starts on an aligned boundary — misaligned frames are slower on most machines and illegal on some.

A team sizing the stack for a thread on an embedded target has a recorded call trace and needs the worst case, because a stack allocated one frame too small fails in the field rather than in testing.

```text
frame size = R + ceil(locals / A) * A

    R = the saved-register area, A = the alignment
```

### Input Format
- Line 1: two integers — the alignment in bytes, and the size of the saved-register area in bytes
- Line 2: an integer `n`, the number of trace operations
- Next `n` lines: either `enter`, a function name and its local storage in bytes, or `leave` on its own

### Output Format
- One line: two integers — the maximum total stack size reached during the run, and the number of frames on the stack when that maximum was first reached.

### Constraints
- `1 <= alignment <= 4096`, `0 <= saved-register area <= 4096`
- `1 <= n <= 10000`
- `0 <= local storage <= 1000000`
- The trace is balanced: a `leave` never appears with an empty stack

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `16 32 / 4 / enter main 20 / enter parse 12 / leave / leave` | `112 2` |
| 2 | `1 0 / 2 / enter f 0 / leave` | `0 0` |
| 3 | `16 0 / 2 / enter f 1 / leave` | `16 1` |
| 4 | `8 8 / 6 / enter a 8 / leave / enter b 8 / leave / enter c 8 / leave` | `16 1` |
| 5 | `16 32 / 6 / enter a 0 / enter b 0 / enter c 0 / leave / leave / leave` | `96 3` |
| 6 | `32 64 / 8 / enter main 100 / enter read 33 / leave / enter write 64 / enter flush 1 / leave / leave / leave` | `416 3` |
| 7 | `4 4 / 10 / enter r1 4 / enter r2 4 / enter r3 4 / enter r4 4 / leave / leave / enter r5 100 / leave / leave / leave` | `120 3` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(align, saved, ops):
    depth = frames = 0
    max_depth = frames_at_max = 0
    stack = []
    for op in ops:
        if op[0] == "enter":
            locals_ = int(op[2])
            size = saved + ((locals_ + align - 1) // align) * align
            stack.append(size)
            depth += size
            frames += 1
            if depth > max_depth:
                max_depth = depth
                frames_at_max = frames
        else:
            depth -= stack.pop()
            frames -= 1
    return max_depth, frames_at_max


align, saved = map(int, input().split())
n = int(input())
ops = [input().split() for _ in range(n)]
print(*solution(align, saved, ops))
```

---

## Question 18 - Size the Degree of Multiprogramming (hard)

A payroll bureau runs its month-end on a machine that sits idle most of the night waiting for tape, and the operations director has been quoted a price for double the memory.

Batch systems ran one job at a time, and the processor sat idle every time that job waited for a card reader or a tape. Multiprogramming was the fix: keep several jobs resident at once, and when one blocks on I/O, run another. If a job spends a fraction `p` of its life waiting for I/O, and jobs wait independently, then all `n` resident jobs are blocked at the same moment with probability `p` to the power `n` — and the processor is busy the rest of the time.

The catch is that jobs must be resident to be switched to, and residency costs memory. A machine cannot raise its degree of multiprogramming past what its memory will hold, so the degree a target requires and the degree a machine can sustain are two different numbers — and a purchasing decision rests on the gap between them.

```text
U(n) = 1 - p^n

    p = the I/O wait fraction, n = the number of jobs resident
```

### Input Format
- One line with four integers: the I/O wait fraction as a percentage, the target utilisation as a percentage, the machine's total memory in MB, and the memory one job needs in MB.

### Output Format
- One line: three values — the smallest degree of multiprogramming reaching the target, or `0` if no degree up to 1000 reaches it; the largest degree the memory supports; and the utilisation actually achieved at that supported degree, to exactly 4 decimal places.

### Constraints
- `0 <= I/O wait percentage <= 100`
- `0 <= target percentage <= 99`
- `1 <= total memory <= 1000000`, `1 <= per-job memory <= 1000000`

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `50 90 1024 256` | `4 4 0.9375` |
| 2 | `0 100 1 1` | `1 1 1.0000` |
| 3 | `100 50 100 10` | `0 10 0.0000` |
| 4 | `80 99 4096 512` | `21 8 0.8322` |
| 5 | `50 99 64 64` | `7 1 0.5000` |
| 6 | `90 95 16384 1024` | `29 16 0.8147` |
| 7 | `20 99 100000 7` | `3 14285 1.0000` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(p, target, total_mem, job_mem):
    p = p / 100.0
    target = target / 100.0
    required = 0
    for n in range(1, 1001):
        if 1 - p ** n >= target - 1e-12:
            required = n
            break
    achievable = total_mem // job_mem
    util = 1 - p ** achievable if achievable > 0 else 0.0
    return required, achievable, util


p, target, total_mem, job_mem = map(int, input().split())
r, a, u = solution(p, target, total_mem, job_mem)
print(f"{r} {a} {u:.4f}")
```

---

## Question 19 - Find the Critical Path of a Parallel Boot (hard)

A payment terminal maker has been told to cut ten seconds off boot time, because a terminal that takes too long to come up after a power cut is a terminal the merchant unplugs.

Modern boots are not a straight line. Once the kernel is up, a service manager starts everything whose dependencies are satisfied, all at once, so mounting the disk and bringing up the network happen together rather than one after the other. The time to reach a usable system is therefore not the sum of the units' durations but the length of the longest dependency chain through them — and the only units worth optimising are the ones on that chain, because every other unit has slack to spare.

A team asked to cut ten seconds off a device's boot needs to know where the ten seconds can even come from before it starts work.

Write the analysis tool. Assume unlimited parallelism: a unit starts the moment every unit it depends on has finished.

### Input Format
- Line 1: an integer `k`, the number of boot units
- Next `k` lines: a unit name and its duration in milliseconds
- Next line: an integer `d`, the number of dependency edges
- Next `d` lines: two unit names, meaning the first must finish before the second starts

### Output Format
- One line: two integers — the total time until every unit has finished, and the number of units with zero slack, meaning units whose earliest possible start equals their latest possible start.

### Constraints
- `1 <= k <= 500`, `0 <= d <= 5000`
- `1 <= duration <= 1000000`
- The dependency graph is acyclic
- Unit names are lowercase letters and digits, at most 20 characters, all distinct

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / firmware 100 / disk 300 / net 50 / init 200 / 3 / firmware disk / firmware net / disk init` | `600 3` |
| 2 | `1 / init 5 / 0` | `5 1` |
| 3 | `2 / a 10 / b 10 / 0` | `10 2` |
| 4 | `2 / a 10 / b 10 / 1 / a b` | `20 2` |
| 5 | `3 / a 5 / b 5 / c 5 / 2 / a b / a c` | `10 3` |
| 6 | `5 / fw 10 / bl 20 / kern 100 / udev 30 / netd 30 / 4 / fw bl / bl kern / kern udev / kern netd` | `160 5` |
| 7 | `6 / a 1 / b 100 / c 1 / d 1 / e 1 / f 1 / 6 / a b / a c / b f / c d / d e / e f` | `102 3` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(units, deps):
    adj = {u: [] for u in units}
    rev = {u: [] for u in units}
    for a, b in deps:
        adj[a].append(b)
        rev[b].append(a)
    order = []
    indeg = {u: len(rev[u]) for u in units}
    stack = [u for u in units if indeg[u] == 0]
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    es = {u: 0 for u in units}
    for u in order:
        for v in adj[u]:
            es[v] = max(es[v], es[u] + units[u])
    total = max(es[u] + units[u] for u in units)
    lf = {u: total for u in units}
    for u in reversed(order):
        for v in adj[u]:
            lf[u] = min(lf[u], lf[v] - units[v])
    zero = sum(1 for u in units if es[u] == lf[u] - units[u])
    return total, zero


k = int(input())
units = {}
for _ in range(k):
    name, dur = input().split()
    units[name] = int(dur)
d = int(input())
deps = [tuple(input().split()) for _ in range(d)]
print(*solution(units, deps))
```

---

## Question 20 - Verify a Secure Boot Measurement Chain (hard)

A batch of fuel dispensers has come back from the field with sealed firmware that no longer matches the sealed reference, and the weights-and-measures inspector needs to know which component was replaced.

Secure boot does not work by checking each stage in isolation — a stage that has been swapped could simply report that it is fine. Instead every stage is measured into a register that cannot be written directly, only extended: the new value is a function of the old value and the thing being measured. Because each measurement folds in every measurement before it, a single altered stage changes the register from that point onward and can never be put back.

A vendor investigating a suspected tampered batch has a reference list of what the register should read after each stage. What the investigator needs is not whether the final value matches — it will not — but *where* the chain first went wrong, because that identifies the component that was replaced.

```text
r(k) = (31 * r(k-1) + v(k)) mod M

    r(k) = the register after stage k, v(k) = the value measured at stage k
```

### Input Format
- Line 1: three integers — the seed the register starts at, the modulus `M`, and the number of stages `n`
- Next `n` lines: two integers — the value measured at that stage, and the register value the reference list expects after it

### Output Format
- One line: two integers — the final register value after all `n` stages, and the 1-based index of the first stage whose computed register value differed from the expected one, or `0` if every stage matched.

### Constraints
- `1 <= n <= 10000`
- `2 <= M <= 1000000007`
- `0 <= seed, measured value, expected value < M`
- The replay always runs all `n` stages, even after a mismatch

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `0 1000003 3 / 17 17 / 42 569 / 99 17738` | `17738 0` |
| 2 | `0 7 1 / 0 0` | `0 0` |
| 3 | `0 7 1 / 1 2` | `1 1` |
| 4 | `5 100 4 / 0 55 / 0 5 / 0 55 / 0 5` | `5 0` |
| 5 | `1 1000000007 3 / 0 31 / 0 961 / 0 29791` | `29791 0` |
| 6 | `9 13 5 / 1 1 / 2 2 / 3 3 / 4 4 / 5 5` | `6 1` |
| 7 | `123456 999983 6 / 11 837161 / 22 44923 / 33 392692 / 44 172925 / 55 360712 / 66 174290` | `394318 1` |

### Reference solution

**python** - verified on all 7 testcases

```python
def solution(seed, mod, stages):
    reg = seed
    first = 0
    for i, (value, expected) in enumerate(stages, 1):
        reg = (reg * 31 + value) % mod
        if reg != expected and first == 0:
            first = i
    return reg, first


seed, mod, n = map(int, input().split())
stages = []
for _ in range(n):
    v, e = map(int, input().split())
    stages.append((v, e))
print(*solution(seed, mod, stages))
```
