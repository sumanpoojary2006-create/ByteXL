# Operating Systems - Unit 1 - Foundations & OS Architecture - Coding Questions (Course)

## Assessment specifications

- **Subject:** Operating Systems · Unit 1 · Foundations & OS Architecture
- **Taxonomy:** Subject `tactical`, topic `operating-systems-overview`
- **Scope:** All 15 Unit 1 topics, covered across 10 evaluated programming questions
- **Design standard:** Every question gives the student a tool to build for a named situation, and the input is the data that situation actually produces — a trace, a counter dump, an allocation log, a symbol table, a device table. No question asks for a bare formula applied to bare integers.
- **Evidence rule:** Every cost, rate, trust level, privilege flag and boundary convention needed to answer is stated in the question. Nothing has to be assumed.
- **Scope guard:** Unit 1 material only. Scheduling algorithms, page replacement, address translation, file system layout, synchronisation and deadlock are excluded.
- **Output policy:** Plain space-separated values and newlines. Real numbers carry a stated number of decimal places. Non-numeric tokens appear only where selecting or validating is itself the concept being tested, and are named exactly in the Output Format.
- **Verification:** Every expected output below was produced by executing the reference solution, not written by hand.

| # | Question | Difficulty | Unit 1 topics | Subtopic |
| - | -------- | ---------- | ------------- | -------- |
| 1 | Audit a Privilege-Boundary Trace | easy | 1 Layers · 7 Why OS Exists · 8 Abstraction | `operating-system-functions` |
| 2 | Measure a Memory Hierarchy From Its Counters | easy | 3 Memory Hierarchy | `computing-environments` |
| 3 | Report a Process Footprint and When It Peaked | medium | 5 Memory Layout | `operating-system-functions` |
| 4 | Profile the Hottest Instruction Address | medium | 2 Instruction Execution Cycle | `computing-environments` |
| 5 | Report Every Link Error in One Pass | medium | 4 Source Code to Running Program | `operating-system-design-and-implementation` |
| 6 | Choose a Transfer Scheme for Each Device | medium | 6 Buses, Devices and Controllers | `operating-systems-operations` |
| 7 | Find Where a Program Tried to Escape | medium | 10 User and Kernel Mode · 11 Dual-Mode | `operating-systems-operations` |
| 8 | Bill a Month of Mixed Workloads | hard | 9 Allocation and Accounting · 12 Types of OS | `operating-system-functions` |
| 9 | Cost a Request Path Under a Kernel Design | hard | 13 Monolithic and Microkernels · 14 Layered Designs | `operating-system-structure` |
| 10 | Validate a Boot Chain of Trust | hard | 15 Booting | `building-and-booting-an-operating-system` |

---

## Question 1 - Audit a Privilege-Boundary Trace (easy)

A photo-processing service in Pune is trying to work out why its thumbnailer is slower than the raw arithmetic suggests it should be. The team instruments the software stack and numbers it from the bottom up: level 0 is the hardware, 1 the device driver, 2 the kernel subsystem, 3 the system-call interface, 4 the library, 5 the application.

The profiler emits one record per operation, naming the component that issued it, the operation, and the lowest level that operation reached. Every operation starts at level 5 and returns the same way, so an operation reaching level `L` crosses `2 × (5 − L)` boundaries in total. An operation that stays at level 3 or above never left user mode; one that reached level 2 or below entered the kernel, where the operating system arbitrates access to the hardware on everyone's behalf.

Write the audit tool. It reads the trace and reports how much of the work never left user space, how much boundary crossing the trace cost in total, and which component is entering the kernel most often — the component the team should look at first.

```text
crossings for one operation = 2 * (5 - L)
total crossings             = the sum of that over every operation
```

### Input Format
- Line 1: an integer `n`, the number of trace records
- Next `n` lines: a component name, an operation name, and the lowest level `L` that operation reached

### Output Format
- Line 1: the number of operations that never left user mode
- Line 2: the total boundary crossings across the whole trace
- Line 3: the name of the component with the most kernel entries, or `NONE` if no operation entered the kernel. If two components tie, report the one that is alphabetically first.

### Constraints
- `1 <= n <= 10000`
- `0 <= L <= 5`
- Component and operation names are lowercase letters, digits and underscores, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `6 / photo_tool open 2 / photo_tool memcpy 5 / libjpeg decode 5 / photo_tool write 0 / libjpeg alloc 4 / thumbnailer stat 2` | `3 / 24 / photo_tool` |
| 2 | `1 / shell exit 0` | `0 / 10 / shell` |
| 3 | `1 / shell strlen 5` | `1 / 0 / NONE` |
| 4 | `3 / a f 5 / b g 4 / c h 3` | `3 / 6 / NONE` |
| 5 | `4 / zeta read 1 / alpha read 1 / zeta write 1 / alpha write 1` | `0 / 32 / alpha` |
| 6 | `5 / indexer open 2 / indexer read 2 / searchd open 2 / searchd read 2 / searchd close 2` | `0 / 30 / searchd` |
| 7 | `8 / netd send 0 / netd recv 0 / logd write 1 / logd flush 1 / ui paint 5 / ui layout 5 / ui measure 4 / netd poll 0` | `3 / 48 / netd` |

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
def solution(records):
    user_only = 0
    crossings = 0
    entries = {}
    for comp, _op, depth in records:
        crossings += 2 * (5 - depth)
        if depth >= 3:
            user_only += 1
        else:
            entries[comp] = entries.get(comp, 0) + 1
    if not entries:
        busiest = "NONE"
    else:
        busiest = min(sorted(entries), key=lambda c: -entries[c])
    return user_only, crossings, busiest


n = int(input())
records = []
for _ in range(n):
    comp, op, depth = input().split()
    records.append((comp, op, int(depth)))
user_only, crossings, busiest = solution(records)
print(user_only)
print(crossings)
print(busiest)
```

---

## Question 2 - Measure a Memory Hierarchy From Its Counters (easy)

A hosting provider is choosing between two server models whose datasheets quote almost identical cache figures, and the finance director has asked why one costs forty per cent more. The benchmark run is finished and the performance counters have been dumped.

A hit rate quoted on a datasheet is a promise; a hit rate read out of the processor's performance counters is a measurement. A team benchmarking two server models dumps the counters after a run. Each level of the hierarchy reports how many accesses arrived at it and how many of those it satisfied. The accesses that arrive at a level are exactly the ones the level above it missed, so the numbers chain downward, and main memory satisfies everything that reaches it.

Because every access is charged the access time of every level it passes through, the average access time can be read straight out of the counters: total time spent, divided by the number of accesses the program actually issued, which is the count arriving at the fastest level.

Write the tool that turns a counter dump into the two numbers the team wants.

```text
hit rate of a level = hits at that level / accesses at that level

                      sum over all levels of (accesses at level * access time of level)
average access time = -----------------------------------------------------------------
                                     accesses at the fastest level
```

### Input Format
- Line 1: an integer `L`, the number of levels, listed fastest first
- Next `L` lines: the level's name, its access time in nanoseconds, the number of accesses that arrived at it, and the number it satisfied

### Output Format
- Line 1: the measured hit rate of each level, in input order, each to exactly 4 decimal places
- Line 2: the measured average access time in nanoseconds, to exactly 4 decimal places

### Constraints
- `1 <= L <= 6`
- `1 <= access time <= 1000000`
- `1 <= accesses <= 100000000`, and `0 <= hits <= accesses`
- The slowest level always satisfies every access that reaches it
- Level names are uppercase letters and digits, at most 10 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / L1 1 1000000 900000 / L2 10 100000 80000 / RAM 100 20000 20000` | `0.9000 0.8000 1.0000 / 4.0000` |
| 2 | `1 / RAM 60 500 500` | `1.0000 / 60.0000` |
| 3 | `2 / L1 2 1000 950 / RAM 60 50 50` | `0.9500 1.0000 / 5.0000` |
| 4 | `2 / L1 1 100 0 / RAM 100 100 100` | `0.0000 1.0000 / 101.0000` |
| 5 | `2 / L1 1 1000 999 / RAM 100 1 1` | `0.9990 1.0000 / 1.1000` |
| 6 | `4 / L1 1 2000000 1700000 / L2 5 300000 210000 / L3 40 90000 54000 / RAM 2000 36000 36000` | `0.8500 0.7000 0.6000 1.0000 / 39.5500` |
| 7 | `3 / L1 1 64 32 / L2 12 32 16 / RAM 90 16 16` | `0.5000 0.5000 1.0000 / 29.5000` |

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
def solution(levels):
    rates = []
    total_cycles = 0
    top = levels[0][2]
    for _name, time, accesses, hits in levels:
        rates.append(hits / accesses if accesses else 0.0)
        total_cycles += accesses * time
    return rates, total_cycles / top


L = int(input())
levels = []
for _ in range(L):
    p = input().split()
    levels.append((p[0], int(p[1]), int(p[2]), int(p[3])))
rates, amat = solution(levels)
print(" ".join(f"{r:.4f}" for r in rates))
print(f"{amat:.4f}")
```

---

## Question 3 - Report a Process Footprint and When It Peaked (medium)

A video transcoding job on a shared rendering host is being killed by the memory limit, but only sometimes. The administrator needs to know not just how much memory it used but *when* it used the most, because the peak is what the limit is actually measured against — and the peak may be long gone by the time the job finishes.

An instrumentation library logs every memory event with a timestamp. Initialised globals go to the data segment and uninitialised ones to bss; both are fixed when the program is built and only grow as declarations are seen. The heap and the stack grow and shrink while the program runs, so what the limit cares about is the largest either ever got, and the moment it got there.

Write the reporting tool.

```text
peak        = the largest occupancy the region reaches after any event
peak moment = the timestamp of the first event that reaches that peak
```

### Input Format
- Line 1: an integer `n`, the number of logged events
- Next `n` lines: a timestamp in milliseconds, an event name — one of `data`, `bss`, `alloc`, `free`, `push`, `pop` — and a size in bytes

### Output Format
- Line 1: the data segment size and the bss segment size
- Line 2: the peak heap occupancy and the timestamp at which it was first reached
- Line 3: the peak stack occupancy and the timestamp at which it was first reached

If a region never holds anything, report its peak as `0` and its timestamp as `0`.

### Constraints
- `1 <= n <= 10000`
- Timestamps are non-decreasing and between `0` and `1000000000`
- `0 <= size <= 10000000`
- A `free` never releases more than is on the heap; a `pop` never removes more than is on the stack

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `6 / 0 data 40 / 0 bss 1024 / 12 alloc 256 / 15 push 64 / 40 free 256 / 41 pop 64` | `40 1024 / 256 12 / 64 15` |
| 2 | `1 / 0 data 4` | `4 0 / 0 0 / 0 0` |
| 3 | `5 / 1 alloc 100 / 2 alloc 200 / 3 free 100 / 4 alloc 50 / 5 free 150` | `0 0 / 300 2 / 0 0` |
| 4 | `4 / 7 push 16 / 8 push 16 / 9 pop 16 / 10 push 8` | `0 0 / 0 0 / 32 8` |
| 5 | `3 / 0 bss 0 / 1 alloc 0 / 2 push 0` | `0 0 / 0 0 / 0 0` |
| 6 | `10 / 0 data 8 / 0 data 12 / 0 bss 4096 / 5 alloc 512 / 6 push 32 / 9 alloc 512 / 11 push 32 / 20 free 1024 / 21 pop 64 / 22 bss 16` | `20 4112 / 1024 9 / 64 11` |
| 7 | `8 / 100 alloc 1000000 / 101 push 262144 / 110 free 1000000 / 120 alloc 999999 / 121 pop 262144 / 130 push 1 / 140 free 999999 / 150 data 7` | `7 0 / 1000000 100 / 262144 101` |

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
def solution(events):
    data = bss = heap = stack = 0
    peak_heap = peak_stack = 0
    at_heap = at_stack = 0
    for t, op, size in events:
        if op == "data":
            data += size
        elif op == "bss":
            bss += size
        elif op == "alloc":
            heap += size
            if heap > peak_heap:
                peak_heap, at_heap = heap, t
        elif op == "free":
            heap -= size
        elif op == "push":
            stack += size
            if stack > peak_stack:
                peak_stack, at_stack = stack, t
        elif op == "pop":
            stack -= size
    return data, bss, peak_heap, at_heap, peak_stack, at_stack


n = int(input())
events = []
for _ in range(n):
    t, op, size = input().split()
    events.append((int(t), op, int(size)))
data, bss, ph, at_h, ps, at_s = solution(events)
print(data, bss)
print(ph, at_h)
print(ps, at_s)
```

---

## Question 4 - Profile the Hottest Instruction Address (medium)

A compiler team's generated code runs slower than hand-written assembly on the same teaching machine, and nobody can say which instruction is responsible. The machine will report cycles if somebody writes the profiler.

A processor does one thing forever: fetch the instruction the program counter points at, decode it, execute it, advance. A profiler exploits exactly that loop — it counts the cycles charged at each address, and the address that accumulates the most is where the program is really spending its life, which is rarely where the programmer expects.

The reference machine has four registers `R0` to `R3`, all starting at zero, and a program counter starting at 0.

| Instruction | Effect | Cycles |
| ----------- | ------ | -----: |
| `LOAD r v` | set register `r` to the literal `v` | 2 |
| `ADD r s` | add register `s` into register `r` | 1 |
| `SUB r s` | subtract register `s` from register `r` | 1 |
| `JMPZ r k` | if register `r` is zero, set the program counter to `k` | 3 if taken, 2 if not |
| `HALT` | stop the machine | 1 |

Every instruction except a taken `JMPZ` advances the program counter by one. Cycles are charged to the address the instruction was fetched from, so an address inside a loop accumulates on every pass.

Write the profiler: run the program to completion, then report the final register state, the total cycles, and the hot address.

### Input Format
- Line 1: an integer `n`, the number of instructions
- Next `n` lines: one instruction, the opcode followed by its operands

### Output Format
- Line 1: the final contents of `R0`, `R1`, `R2` and `R3`
- Line 2: the total cycles consumed
- Line 3: the address that accumulated the most cycles, and the cycles it accumulated. If two addresses tie, report the lower address.

### Constraints
- `1 <= n <= 200`
- Register indices are `0` to `3`; jump targets are valid addresses from `0` to `n-1`
- `-1000000 <= v <= 1000000`
- Every program halts within 100000 cycles

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `6 / LOAD 0 3 / LOAD 1 1 / SUB 0 1 / JMPZ 0 5 / JMPZ 3 2 / HALT` | `0 1 0 0 / 21 / 3 7` |
| 2 | `1 / HALT` | `0 0 0 0 / 1 / 0 1` |
| 3 | `5 / LOAD 0 7 / LOAD 1 3 / ADD 0 1 / SUB 0 1 / HALT` | `7 3 0 0 / 7 / 0 2` |
| 4 | `4 / LOAD 0 0 / JMPZ 0 3 / LOAD 1 99 / HALT` | `0 0 0 0 / 6 / 1 3` |
| 5 | `4 / LOAD 0 5 / JMPZ 0 3 / LOAD 1 99 / HALT` | `5 99 0 0 / 7 / 0 2` |
| 6 | `7 / LOAD 2 10 / LOAD 3 10 / SUB 2 3 / ADD 2 3 / SUB 2 3 / JMPZ 2 6 / HALT` | `0 0 0 10 / 11 / 5 3` |
| 7 | `6 / LOAD 0 6 / LOAD 1 1 / SUB 0 1 / JMPZ 0 5 / JMPZ 3 2 / HALT` | `0 1 0 0 / 39 / 4 15` |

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
def solution(program):
    reg = [0, 0, 0, 0]
    spent = [0] * len(program)
    pc = 0
    total = 0
    while True:
        instr = program[pc]
        op = instr[0]
        here = pc
        if op == "LOAD":
            reg[int(instr[1])] = int(instr[2])
            cost = 2
            pc += 1
        elif op == "ADD":
            reg[int(instr[1])] += reg[int(instr[2])]
            cost = 1
            pc += 1
        elif op == "SUB":
            reg[int(instr[1])] -= reg[int(instr[2])]
            cost = 1
            pc += 1
        elif op == "JMPZ":
            if reg[int(instr[1])] == 0:
                cost = 3
                pc = int(instr[2])
            else:
                cost = 2
                pc += 1
        else:
            cost = 1
        spent[here] += cost
        total += cost
        if op == "HALT":
            break
    hot = max(range(len(program)), key=lambda i: (spent[i], -i))
    return reg, total, hot, spent[hot]


n = int(input())
program = [input().split() for _ in range(n)]
reg, total, hot, cost = solution(program)
print(*reg)
print(total)
print(hot, cost)
```

---

## Question 5 - Report Every Link Error in One Pass (medium)

A Hyderabad firmware team's build keeps failing at the link step, and the linker stops at the first problem, so every fix reveals another one. The team wants a tool that reads the symbol tables and reports everything wrong at once.

Each source file compiles on its own into an object file recording two things: the names it defines, and the names it uses but does not define. Linking succeeds only if every referenced name is defined exactly once across the whole set. A name referenced but defined nowhere is an undefined reference; a name defined in two object files is a duplicate, and the linker cannot choose between the bodies. A name referenced in the same object file that defines it is perfectly legal.

Write the diagnostic tool. For duplicates, name the object files involved, in the order they were given, so the team knows which file to change.

### Input Format
- Line 1: an integer `m`, the number of object files
- Then three lines per object file, in order:
  - the object file's name
  - a count followed by that many symbol names the file defines
  - a count followed by that many symbol names the file references

### Output Format
- Line 1: every undefined symbol in ascending alphabetical order, space-separated, or `NONE`
- Then one line per duplicated symbol, in ascending alphabetical order: the symbol name followed by the names of the object files defining it, in input order. If there are no duplicates, print a single line reading `NONE`.

### Constraints
- `1 <= m <= 100`
- Each object file defines and references at most 50 symbols each
- Symbol and file names are lowercase letters, digits, dots and underscores, at most 20 characters
- Within a single object file no symbol is defined twice

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `3 / parse.o / 1 parse_line / 2 trim log_error / util.o / 2 trim log_error / 0 / main.o / 2 main trim / 1 parse_line` | `NONE / trim util.o main.o` |
| 2 | `1 / solo.o / 1 main / 0` | `NONE / NONE` |
| 3 | `1 / solo.o / 0 / 1 main` | `main / NONE` |
| 4 | `2 / a.o / 1 log / 0 / b.o / 1 log / 0` | `NONE / log a.o b.o` |
| 5 | `3 / x.o / 2 main init / 2 log flush / y.o / 1 log / 1 flush / z.o / 1 flush / 1 init` | `NONE / NONE` |
| 6 | `3 / p.o / 0 / 3 alpha beta gamma / q.o / 1 beta / 0 / r.o / 1 beta / 1 gamma` | `alpha gamma / beta q.o r.o` |
| 7 | `4 / w.o / 1 a / 1 b / x.o / 1 b / 1 c / y.o / 1 c / 1 a / z.o / 1 a / 1 d` | `d / a w.o z.o` |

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
def solution(objs):
    defined = {}
    referenced = set()
    duplicates = {}
    for name, defs, refs in objs:
        for s in defs:
            if s in defined:
                duplicates.setdefault(s, [defined[s]]).append(name)
            else:
                defined[s] = name
        referenced.update(refs)
    undefined = sorted(s for s in referenced if s not in defined)
    return undefined, [(s, duplicates[s]) for s in sorted(duplicates)]


m = int(input())
objs = []
for _ in range(m):
    name = input().split()[0]
    d = input().split()
    r = input().split()
    objs.append((name, d[1:], r[1:]))
undefined, dups = solution(objs)
print(" ".join(undefined) if undefined else "NONE")
if dups:
    for sym, files in dups:
        print(sym, " ".join(files))
else:
    print("NONE")
```

---

## Question 6 - Choose a Transfer Scheme for Each Device (medium)

A monsoon sensor gateway in Kerala has several devices attached, and the firmware team has been arguing about polling versus interrupts as though one answer fits all of them. It does not. A device that fills its buffer quickly is cheap to poll and expensive to interrupt; a slow one is the reverse.

Under polling the CPU reads the status register once every `P` cycles for the whole of each fill, and each read costs `C` cycles. Under interrupts the CPU pays a fixed `H` cycles of overhead when each block arrives and nothing while waiting. Both schemes then pay `T` cycles for every byte actually moved. The final block of a transfer may be smaller than a full block.

Write the tool that settles the argument device by device, and reports what picking correctly is worth in total.

```text
for each block b, where s is the number of bytes in that block:

    polling cost   = ceil(W / P) * C  +  s * T
    interrupt cost = H                +  s * T

the cost of a device is the sum over all of its blocks
```

### Input Format
- Line 1: an integer `n`, the number of devices
- Next `n` lines: the device name followed by seven integers `N B W P C T H`
  - `N` total bytes to transfer, `B` block size, `W` cycles the controller needs per block
  - `P` cycles between successive polls, `C` cycles per poll
  - `T` cycles per byte transferred, `H` interrupt overhead per block

### Output Format
- One line per device, in input order: the device name, then `POLL` if polling is cheaper, `INTR` if interrupts are cheaper, or `TIE` if the two cost the same, then the cost of the cheaper scheme
- A final line: the total cycles saved across all devices by choosing the cheaper scheme for each instead of the dearer one

### Constraints
- `1 <= n <= 100`
- `1 <= N <= 10000000`, `1 <= B <= N`
- `1 <= W, P, C, T, H <= 1000000`
- Device names are lowercase letters and digits, at most 20 characters

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `2 / rain01 512 128 1000 50 4 2 300 / flood02 1000000 4096 50000 25 2 1 900` | `rain01 POLL 1344 / flood02 INTR 1220500 / 760380` |
| 2 | `1 / solo 1 1 10 10 1 1 5` | `solo POLL 2 / 4` |
| 3 | `1 / solo 100 100 500 100 2 5 250` | `solo POLL 510 / 240` |
| 4 | `3 / a 1000 256 2000 40 3 1 500 / b 300 128 999 100 7 3 120 / c 4096 512 100 1 1 1 1000` | `a POLL 1600 / b POLL 1110 / c POLL 4896 / 8750` |
| 5 | `2 / tie1 10 10 100 10 5 1 50 / tie2 10 10 100 10 5 1 50` | `tie1 TIE 60 / tie2 TIE 60 / 0` |
| 6 | `4 / w 512 128 1000 50 4 2 300 / x 512 128 1000 50 4 2 300 / y 1000000 4096 50000 25 2 1 900 / z 1000000 4096 50000 25 2 1 900` | `w POLL 1344 / x POLL 1344 / y INTR 1220500 / z INTR 1220500 / 1520760` |
| 7 | `3 / slow 8 8 1000000 1 1 1 10 / fast 8 8 8 8 1 1 1000 / even 64 8 80 10 1 1 8` | `slow INTR 18 / fast POLL 9 / even TIE 128 / 1000989` |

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
import math


def solution(devices):
    rows = []
    saving = 0
    for name, N, B, W, P, C, T, H in devices:
        blocks = math.ceil(N / B)
        polls = math.ceil(W / P)
        poll_cost = 0
        int_cost = 0
        remaining = N
        for _ in range(blocks):
            size = min(B, remaining)
            remaining -= size
            poll_cost += polls * C + size * T
            int_cost += H + size * T
        if poll_cost < int_cost:
            rows.append((name, "POLL", poll_cost))
            saving += int_cost - poll_cost
        elif int_cost < poll_cost:
            rows.append((name, "INTR", int_cost))
            saving += poll_cost - int_cost
        else:
            rows.append((name, "TIE", poll_cost))
    return rows, saving


n = int(input())
devices = []
for _ in range(n):
    p = input().split()
    devices.append((p[0],) + tuple(map(int, p[1:])))
rows, saving = solution(devices)
for name, scheme, cost in rows:
    print(name, scheme, cost)
print(saving)
```

---

## Question 7 - Find Where a Program Tried to Escape (medium)

A security team has instruction traces pulled from a prototype board that a contractor says is "hardened", and needs to know both how often the software attempted something it was not allowed to do and where the first attempt was.

Everything an operating system enforces rests on one bit in the processor. In user mode a set of instructions simply will not run — halting the machine, loading the page table base, masking interrupts, driving a device register. Attempting one does not crash anything: the hardware raises a trap and the kernel takes over. That is what stops an ordinary program from switching off the timer that will later take the CPU away from it.

A security team replaying instruction traces from a prototype board wants to know not only how many traps a trace raised but *where the first one was*, because that is the instruction the analyst has to look at.

The machine starts in user mode. `SYSCALL` enters kernel mode and `IRET` returns to user mode; both always execute. Any other privileged instruction executes normally in kernel mode, but in user mode it traps and does not execute. Non-privileged instructions always execute.

Write the replay tool.

### Input Format
- Line 1: an integer `n`, the number of instructions in the trace
- Next `n` lines: an instruction mnemonic and a privilege flag, `1` for privileged and `0` for not

### Output Format
- One line: four integers — the number of instructions that executed, the number of traps raised, the 1-based position of the first instruction that trapped (or `0` if none did), and the final mode, where `0` is user and `1` is kernel.

### Constraints
- `1 <= n <= 100000`
- Mnemonics are uppercase letters, at most 10 characters
- `SYSCALL` and `IRET` always carry privilege flag `0` and always execute
- An `IRET` in user mode leaves the machine in user mode

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `7 / ADD 0 / CLI 1 / SYSCALL 0 / CLI 1 / LOADPT 1 / IRET 0 / SETTIMER 1` | `5 2 2 0` |
| 2 | `1 / ADD 0` | `1 0 0 0` |
| 3 | `1 / SETTIMER 1` | `0 1 1 0` |
| 4 | `4 / SYSCALL 0 / SETTIMER 1 / LOADPT 1 / IRET 0` | `4 0 0 0` |
| 5 | `5 / SETTIMER 1 / HALT 1 / LOADPT 1 / IOREAD 1 / CLI 1` | `0 5 1 0` |
| 6 | `9 / ADD 0 / SYSCALL 0 / IOREAD 1 / IRET 0 / IOREAD 1 / SYSCALL 0 / CLI 1 / IRET 0 / MOV 0` | `8 1 5 0` |
| 7 | `8 / SYSCALL 0 / SYSCALL 0 / CLI 1 / IRET 0 / IRET 0 / CLI 1 / SYSCALL 0 / CLI 1` | `7 1 6 1` |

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
def solution(instrs):
    mode = 0
    executed = traps = 0
    first = 0
    for i, (name, priv) in enumerate(instrs, 1):
        if name == "SYSCALL":
            mode = 1
            executed += 1
        elif name == "IRET":
            mode = 0
            executed += 1
        elif priv == 1 and mode == 0:
            traps += 1
            if first == 0:
                first = i
        else:
            executed += 1
    return executed, traps, first, mode


n = int(input())
instrs = []
for _ in range(n):
    name, priv = input().split()
    instrs.append((name, int(priv)))
print(*solution(instrs))
```

---

## Question 8 - Bill a Month of Mixed Workloads (hard)

A shared analytics cluster is billed back to the departments that use it, and this month two departments have disputed their invoices. The scheduler's job records are the only evidence.

An operating system does not only hand out resources; it records who got what, so a shared machine can be paid for. How the recording works depends on what kind of system it is. On a batch system a job is loaded, runs to completion and leaves, so it holds memory only while it is running. On a time-sharing system a user stays logged in and interactive, so their memory stays resident for the whole session even while they are thinking, and every I/O request is serviced individually and charged.

The cluster runs both kinds of workload and needs a single bill per user, plus a figure the administrator cares about separately: memory the system failed to reclaim because a job exited without releasing it.

```text
where c = CPU seconds, m = memory in MB, w = wall-clock seconds, o = I/O ops

batch job cost     = c * rate_cpu  +  m * c * rate_mem
timeshare job cost = c * rate_cpu  +  m * w * rate_mem  +  o * rate_io
```

Leaked memory is still billed; it is reported so the administrator can go and find the job.

### Input Format
- Line 1: three real numbers — the rate per CPU-second, the rate per MB-second, and the rate per I/O operation
- Line 2: an integer `n`, the number of jobs
- Next `n` lines: seven fields — the user id, the job type (`batch` or `timeshare`), CPU seconds, memory in MB, wall-clock seconds, I/O operation count, and the release flag (`1` if the job returned its memory, `0` if not)

### Output Format
- One line per user, in ascending user-id order: the user id and that user's total charge to exactly 2 decimal places
- A final line: the total leaked memory in MB across all jobs

### Constraints
- `1 <= n <= 5000`, `1 <= user id <= 100000`
- `0 <= CPU seconds, memory, wall-clock seconds, I/O count <= 1000000`
- Rates are non-negative with at most 3 decimal places
- Wall-clock seconds are never less than CPU seconds

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `0.50 0.01 0.002 / 3 / 1 batch 20 512 60 100 1 / 1 timeshare 10 256 120 400 1 / 2 batch 5 128 30 0 0` | `1 425.40 / 2 8.90 / 128` |
| 2 | `1.00 1.00 1.00 / 1 / 7 batch 1 1 1 1 1` | `7 2.00 / 0` |
| 3 | `1.00 1.00 1.00 / 1 / 7 timeshare 1 1 1 1 0` | `7 3.00 / 1` |
| 4 | `0.25 0.005 0.001 / 4 / 3 timeshare 8 1024 600 2500 0 / 3 timeshare 2 512 600 100 1 / 1 batch 40 2048 45 0 1 / 2 batch 0 256 10 0 0` | `1 419.60 / 2 0.00 / 3 4613.10 / 1280` |
| 5 | `0.00 0.00 0.00 / 2 / 5 batch 100 4096 200 900 0 / 5 timeshare 100 4096 200 900 0` | `5 0.00 / 8192` |
| 6 | `2.50 0.02 0.010 / 5 / 9 batch 12 64 20 5 1 / 4 timeshare 30 2048 900 12000 1 / 9 timeshare 3 128 45 60 0 / 4 batch 7 512 15 0 0 / 1 batch 1 8 2 0 1` | `1 2.66 / 4 37148.18 / 9 168.66 / 640` |
| 7 | `0.75 0.125 0.05 / 6 / 2 timeshare 240 8192 3600 50000 1 / 2 batch 600 16384 700 0 1 / 8 batch 1 1 1 1 0 / 8 timeshare 1 1 1 1 0 / 5 timeshare 60 1024 3600 0 1 / 5 batch 60 1024 60 0 0` | `2 4918330.00 / 5 468570.00 / 8 1.80 / 1026` |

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
def solution(rate_cpu, rate_mem, rate_io, jobs):
    charges = {}
    leaked = 0
    for uid, kind, cpu, mem, wall, io, released in jobs:
        if kind == "batch":
            cost = cpu * rate_cpu + mem * cpu * rate_mem
        else:
            cost = cpu * rate_cpu + mem * wall * rate_mem + io * rate_io
        charges[uid] = charges.get(uid, 0.0) + cost
        if released == 0:
            leaked += mem
    return charges, leaked


rate_cpu, rate_mem, rate_io = map(float, input().split())
n = int(input())
jobs = []
for _ in range(n):
    p = input().split()
    jobs.append((int(p[0]), p[1], int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6])))
charges, leaked = solution(rate_cpu, rate_mem, rate_io, jobs)
for uid in sorted(charges):
    print(f"{uid} {charges[uid]:.2f}")
print(leaked)
```

---

## Question 9 - Cost a Request Path Under a Kernel Design (hard)

An embedded kernel is being chosen for a set-top platform, and the two candidate designs place the same components on opposite sides of the privilege boundary. Both vendors claim their layering is clean.

Where you put a piece of the operating system decides what it costs to call it. In a monolithic kernel the file system, the memory manager and the drivers all live in kernel mode together, so one calling another is an ordinary function call. In a microkernel most of them are pushed out into user-mode servers, so the same call becomes a message that crosses the kernel boundary twice. A hybrid design mixes both. A layered design adds a further rule: a component may only call components strictly below it, which is what keeps the kernel's dependencies from becoming a tangle.

An architecture team is evaluating a candidate design for a new embedded kernel. They have the component placements, the layer numbers, and a recorded call sequence, and they want two figures: what the sequence costs, and how many of those calls break the layering rule the design claims to follow.

```text
cost of a call from x to y:

    f   when x and y are both in kernel mode
    m   when x and y are both user-mode servers
    s   otherwise, because the call crosses the boundary

the call violates layering when  layer(y) >= layer(x)
```

### Input Format
- Line 1: three integers `f s m` — the in-kernel call cost, the boundary-crossing cost, and the user-to-user message cost, in cycles
- Line 2: an integer `k`, the number of components
- Next `k` lines: a component name, its layer number, and its placement (`kernel` or `user`)
- Next line: an integer `c`, the number of calls
- Next `c` lines: two component names, the caller and the callee

### Output Format
- One line: two integers — the total cycles for the whole call sequence, and the number of calls that violate the layering rule.

### Constraints
- `1 <= k <= 200`, `1 <= c <= 5000`
- `1 <= layer <= 100`
- `0 <= f, s, m <= 1000000`
- Component names are lowercase letters, at most 20 characters, and every call names components that exist
- A component may call itself

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `5 400 900 / 4 / app 4 user / vfs 3 kernel / blockio 2 kernel / driver 1 kernel / 3 / app vfs / vfs blockio / blockio driver` | `410 0` |
| 2 | `1 1 1 / 2 / a 2 kernel / b 1 kernel / 1 / a b` | `1 0` |
| 3 | `5 400 900 / 2 / fs 3 user / net 3 user / 1 / fs net` | `900 1` |
| 4 | `10 500 1200 / 3 / app 3 user / fs 2 user / disk 1 kernel / 4 / app fs / fs disk / disk fs / fs app` | `3400 2` |
| 5 | `0 0 0 / 2 / x 1 kernel / y 1 user / 3 / x y / y x / x x` | `0 3` |
| 6 | `8 350 1100 / 6 / ui 6 user / lib 5 user / syscall 4 kernel / vfs 3 kernel / cache 2 kernel / driver 1 kernel / 5 / ui lib / lib syscall / syscall vfs / vfs cache / cache driver` | `1474 0` |
| 7 | `3 750 2500 / 5 / client 5 user / fsserver 4 user / memserver 4 user / microkernel 1 kernel / devserver 3 user / 8 / client fsserver / fsserver memserver / fsserver microkernel / microkernel devserver / devserver microkernel / fsserver client / memserver fsserver / client microkernel` | `13000 4` |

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
def solution(components, calls, f_cost, s_cost, m_cost):
    layer = {name: lay for name, lay, _ in components}
    place = {name: pl for name, _, pl in components}
    cycles = 0
    violations = 0
    for a, b in calls:
        if place[a] == "kernel" and place[b] == "kernel":
            cycles += f_cost
        elif place[a] == "user" and place[b] == "user":
            cycles += m_cost
        else:
            cycles += s_cost
        if layer[b] >= layer[a]:
            violations += 1
    return cycles, violations


f_cost, s_cost, m_cost = map(int, input().split())
k = int(input())
components = []
for _ in range(k):
    name, lay, pl = input().split()
    components.append((name, int(lay), pl))
c = int(input())
calls = [tuple(input().split()) for _ in range(c)]
print(*solution(components, calls, f_cost, s_cost, m_cost))
```

---

## Question 10 - Validate a Boot Chain of Trust (hard)

A device vendor has a batch of boards that reach a blank screen and stop, and the firmware team cannot tell whether the failure is a bad signature, a broken hand-off or a chain that loops back on itself.

Nothing about a running operating system explains how it got there. At power-on there is no kernel, no scheduler and no file system — only firmware in read-only memory. Firmware loads a bootloader, the bootloader loads the kernel, the kernel starts the first process. Each stage verifies the next before handing over, and each stage is less trusted than the one that loaded it: trust is handed downward, never back up. A stage that tries to hand control to something more trusted than itself is exactly the escalation secure boot exists to stop.

A device vendor is testing firmware images and needs a tool that reports where a boot goes wrong and how far the board got before it did.

A stage runs for its full duration, and that duration counts even when the stage is the one that fails. The boot fails at a stage if any of the following holds:

- the stage does not exist
- its signature check fails
- it has already run once in this boot, meaning the chain loops
- the stage it names next does not exist
- the stage it names next has a strictly higher trust level than its own

A stage whose next stage is `none` is the final one, and reaching it is a successful boot.

### Input Format
- Line 1: an integer `n`, the number of stages
- Next `n` lines: the stage name, its duration in milliseconds, the name of the stage it hands off to (or `none`), its trust level, and its signature flag (`1` if the signature verifies, `0` if not)
- Last line: the name of the stage the board starts at

### Output Format
- One line: two integers — the total milliseconds elapsed when the boot ended, and the 1-based position in the boot order of the stage that failed, or `0` if the boot succeeded.

### Constraints
- `1 <= n <= 1000`
- `1 <= duration <= 100000`
- `0 <= trust level <= 100`
- Stage names are lowercase letters and digits, at most 20 characters
- The starting stage name may not appear in the stage list

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `4 / firmware 120 bootloader 3 1 / bootloader 400 kernel 2 1 / kernel 1500 init 1 1 / init 800 none 0 1 / firmware` | `2820 0` |
| 2 | `1 / firmware 50 none 3 1 / firmware` | `50 0` |
| 3 | `2 / firmware 100 bootloader 3 0 / bootloader 200 none 2 1 / firmware` | `100 1` |
| 4 | `3 / firmware 100 bootloader 3 1 / bootloader 250 kernel 2 1 / kernel 900 none 3 1 / firmware` | `350 2` |
| 5 | `3 / firmware 60 bootloader 3 1 / bootloader 90 firmware 2 1 / kernel 10 none 1 1 / firmware` | `150 2` |
| 6 | `4 / firmware 75 bootloader 4 1 / bootloader 300 kernel 3 1 / kernel 1200 initrd 2 0 / initrd 450 none 1 1 / firmware` | `1575 3` |
| 7 | `5 / firmware 40 stage1 5 1 / stage1 60 stage2 4 1 / stage2 80 kernel 4 1 / kernel 2000 ghost 2 1 / init 500 none 1 1 / firmware` | `2180 4` |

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
def solution(stages, start):
    info = {name: (dur, nxt, trust, sig) for name, dur, nxt, trust, sig in stages}
    elapsed = 0
    seen = set()
    cur = start
    pos = 0
    while True:
        pos += 1
        if cur not in info:
            return elapsed, pos
        dur, nxt, trust, sig = info[cur]
        elapsed += dur
        if sig == 0:
            return elapsed, pos
        if cur in seen:
            return elapsed, pos
        seen.add(cur)
        if nxt == "none":
            return elapsed, 0
        if nxt not in info:
            return elapsed, pos
        if info[nxt][2] > trust:
            return elapsed, pos
        cur = nxt


n = int(input())
stages = []
for _ in range(n):
    p = input().split()
    stages.append((p[0], int(p[1]), p[2], int(p[3]), int(p[4])))
start = input().strip()
print(*solution(stages, start))
```
