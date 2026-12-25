"""Reference solution, Unit 14 mini project: disk scheduling analyser."""
HEAD = 53
REQUESTS = [98, 183, 37, 122, 14, 124, 65, 67]
MAX_CYL = 199

def path_cost(start, order):
    pos, total = start, 0
    for c in order:
        total += abs(c - pos)
        pos = c
    return total

def fcfs(head, reqs):
    return list(reqs)

def sstf(head, reqs):
    left, pos, order = list(reqs), head, []
    while left:
        nxt = min(left, key=lambda c: (abs(c - pos), c))
        order.append(nxt); left.remove(nxt); pos = nxt
    return order

def scan(head, reqs):
    up = sorted(c for c in reqs if c >= head)
    down = sorted((c for c in reqs if c < head), reverse=True)
    return up + [MAX_CYL] + down if down else up + [MAX_CYL]

def look(head, reqs):
    up = sorted(c for c in reqs if c >= head)
    down = sorted((c for c in reqs if c < head), reverse=True)
    return up + down

def cscan(head, reqs):
    up = sorted(c for c in reqs if c >= head)
    down = sorted(c for c in reqs if c < head)
    return up + [MAX_CYL, 0] + down if down else up + [MAX_CYL]

def clook(head, reqs):
    up = sorted(c for c in reqs if c >= head)
    down = sorted(c for c in reqs if c < head)
    return up + down

ALGOS = (("FCFS", fcfs), ("SSTF", sstf), ("SCAN", scan),
         ("C-SCAN", cscan), ("LOOK", look), ("C-LOOK", clook))

print("DISK SCHEDULING ANALYSER")
print()
print(f"  head starts at {HEAD}, cylinders 0 to {MAX_CYL}")
print(f"  requests: {REQUESTS}")
print()
print(f"  {'algorithm':<10} {'head movement':>13}  service order")
rows = []
for name, fn in ALGOS:
    order = fn(HEAD, REQUESTS)
    cost = path_cost(HEAD, order)
    rows.append((name, cost, order))
    print(f"  {name:<10} {cost:>13}  {' '.join(map(str, order))}")

print()
best = min(rows, key=lambda r: r[1])
worst = max(rows, key=lambda r: r[1])
print(f"  least movement  {best[0]} at {best[1]}")
print(f"  most movement   {worst[0]} at {worst[1]}")
print(f"  FCFS costs {worst[1] - best[1]} more cylinders than {best[0]}, "
      f"a {100 * (worst[1] - best[1]) / worst[1]:.0f} percent saving")

print()
print("WAITING TIME, AND WHO WAITS LONGEST")
print(f"  {'algorithm':<10} {'worst wait':>10}  the request that waits it")
for name, cost, order in rows:
    pos, elapsed, waits = HEAD, 0, {}
    for c in order:
        elapsed += abs(c - pos); pos = c
        if c in REQUESTS and c not in waits:
            waits[c] = elapsed
    worst_c = max(waits, key=lambda c: waits[c])
    print(f"  {name:<10} {waits[worst_c]:>10}  cylinder {worst_c}")
print()
print("  SSTF moves the head least and makes cylinder 183 wait longest, because")
print("  it is the furthest from everything else. That is the starvation risk.")
