"""Reference solution, Unit 5 mini project: CPU scheduler simulator."""
JOBS = [("P1", 0, 7), ("P2", 2, 4), ("P3", 4, 1), ("P4", 5, 4)]
QUANTUM = 2

def fcfs(jobs):
    clock, timeline = 0, []
    for name, arrival, burst in sorted(jobs, key=lambda j: (j[1], j[0])):
        clock = max(clock, arrival)
        timeline.append((name, clock, clock + burst))
        clock += burst
    return timeline

def sjf(jobs):
    """Non-preemptive: at each decision point take the shortest available burst."""
    pending, clock, timeline = list(jobs), 0, []
    while pending:
        ready = [j for j in pending if j[1] <= clock]
        if not ready:
            clock = min(j[1] for j in pending); continue
        name, arrival, burst = min(ready, key=lambda j: (j[2], j[1], j[0]))
        timeline.append((name, clock, clock + burst))
        clock += burst
        pending.remove((name, arrival, burst))
    return timeline

def srtf(jobs):
    """Preemptive shortest remaining time, decided every time unit."""
    left = {n: b for n, a, b in jobs}
    arrive = {n: a for n, a, b in jobs}
    clock, slices = 0, []
    while any(v > 0 for v in left.values()):
        ready = [n for n in left if arrive[n] <= clock and left[n] > 0]
        if not ready:
            clock += 1; continue
        pick = min(ready, key=lambda n: (left[n], arrive[n], n))
        slices.append((pick, clock, clock + 1))
        left[pick] -= 1
        clock += 1
    return merge(slices)

def round_robin(jobs, q):
    left = {n: b for n, a, b in jobs}
    arrive = {n: a for n, a, b in jobs}
    order = [n for n, a, b in sorted(jobs, key=lambda j: (j[1], j[0]))]
    clock, queue, slices, added = 0, [], [], set()
    while any(v > 0 for v in left.values()):
        for n in order:
            if n not in added and arrive[n] <= clock:
                queue.append(n); added.add(n)
        if not queue:
            clock += 1; continue
        n = queue.pop(0)
        run = min(q, left[n])
        slices.append((n, clock, clock + run))
        clock += run
        left[n] -= run
        for m in order:
            if m not in added and arrive[m] <= clock:
                queue.append(m); added.add(m)
        if left[n] > 0:
            queue.append(n)
    return merge(slices)

def merge(slices):
    out = []
    for name, s, e in slices:
        if out and out[-1][0] == name and out[-1][2] == s:
            out[-1] = (name, out[-1][1], e)
        else:
            out.append((name, s, e))
    return out

def metrics(jobs, timeline):
    burst = {n: b for n, a, b in jobs}
    arrive = {n: a for n, a, b in jobs}
    finish = {}
    for name, s, e in timeline:
        finish[name] = e
    rows = []
    for n, a, b in jobs:
        turn = finish[n] - a
        wait = turn - b
        rows.append((n, a, b, finish[n], turn, wait))
    return rows

def gantt(timeline):
    return "  ".join(f"{n}[{s}-{e}]" for n, s, e in timeline)

print("CPU SCHEDULER SIMULATOR")
print()
print(f"  {'job':<5} {'arrival':>7} {'burst':>6}")
for n, a, b in JOBS:
    print(f"  {n:<5} {a:>7} {b:>6}")
print(f"\n  round robin quantum: {QUANTUM}")
print()

results = {}
for label, fn in (("FCFS", fcfs), ("SJF (non-preemptive)", sjf),
                  ("SRTF (preemptive)", srtf),
                  (f"Round Robin q={QUANTUM}", lambda j: round_robin(j, QUANTUM))):
    tl = fn(JOBS)
    rows = metrics(JOBS, tl)
    results[label] = rows
    print(f"{label}")
    print(f"   order  {gantt(tl)}")
    print(f"   {'job':<5} {'finish':>6} {'turnaround':>11} {'waiting':>8}")
    for n, a, b, f, t, w in rows:
        print(f"   {n:<5} {f:>6} {t:>11} {w:>8}")
    aw = sum(r[5] for r in rows) / len(rows)
    at = sum(r[4] for r in rows) / len(rows)
    print(f"   average turnaround {at:.2f}   average waiting {aw:.2f}")
    print()

print("COMPARISON")
print(f"  {'algorithm':<24} {'avg turnaround':>14} {'avg waiting':>12}")
for label, rows in results.items():
    at = sum(r[4] for r in rows) / len(rows)
    aw = sum(r[5] for r in rows) / len(rows)
    print(f"  {label:<24} {at:>14.2f} {aw:>12.2f}")
best = min(results, key=lambda k: sum(r[5] for r in results[k]) / len(results[k]))
print(f"\n  lowest average waiting: {best}")
