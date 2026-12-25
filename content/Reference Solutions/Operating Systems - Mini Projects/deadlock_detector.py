"""Reference solution, Unit 10 mini project: deadlock detector and banker's check."""

# ---------- part 1: wait-for graph, single-instance resources ----------
def find_cycle(waits_for):
    WHITE, GREY = 0, 1
    colour = {p: WHITE for p in waits_for}
    path = []
    def visit(p):
        colour[p] = GREY
        path.append(p)
        for q in waits_for.get(p, []):
            if colour.get(q, WHITE) == GREY:
                return path[path.index(q):] + [q]
            if colour.get(q, WHITE) == WHITE:
                found = visit(q)
                if found:
                    return found
        path.pop()
        colour[p] = 2
        return None
    for p in list(waits_for):
        if colour[p] == WHITE:
            found = visit(p)
            if found:
                return found
    return None

GRAPHS = {
    "a chain, nobody waiting at the end": {"P1": ["P2"], "P2": ["P3"], "P3": []},
    "a three-process cycle":              {"P1": ["P2"], "P2": ["P3"], "P3": ["P1"]},
    "a cycle with innocent bystanders":   {"P1": ["P2"], "P2": ["P3"], "P3": ["P4"],
                                           "P4": ["P2"], "P5": ["P1"]},
}

print("DEADLOCK DETECTOR")
print()
print("PART 1: WAIT-FOR GRAPHS, ONE INSTANCE PER RESOURCE")
for label, g in GRAPHS.items():
    cycle = find_cycle(g)
    verdict = "deadlocked: " + " -> ".join(cycle) if cycle else "no deadlock"
    print(f"  {label:<36} {verdict}")
print()
print("  P1 and P5 in the third graph are stuck behind the cycle and not in it.")
print("  Breaking the cycle frees them without touching them.")

# ---------- part 2: banker's safety test, several instances ----------
def is_safe(available, allocation, need):
    n, m = len(allocation), len(available)
    work, finish, seq = list(available), [False] * n, []
    progress = True
    while progress:
        progress = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j] + allocation[i][j] for j in range(m)]
                finish[i] = True
                seq.append(f"P{i}")
                progress = True
    return all(finish), seq

TOTAL      = [10, 5, 7]
ALLOCATION = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
MAXIMUM    = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]

def state(allocation):
    held = [sum(r[j] for r in allocation) for j in range(len(TOTAL))]
    avail = [TOTAL[j] - held[j] for j in range(len(TOTAL))]
    need = [[MAXIMUM[i][j] - allocation[i][j] for j in range(len(TOTAL))]
            for i in range(len(allocation))]
    return avail, need

print()
print("PART 2: BANKER'S SAFETY TEST, SEVERAL INSTANCES PER RESOURCE")
avail, need = state(ALLOCATION)
print(f"  totals     {TOTAL}")
print(f"  available  {avail}")
print(f"  {'proc':<5} {'allocation':<12} {'maximum':<12} {'need':<12}")
for i in range(len(ALLOCATION)):
    print(f"  {'P' + str(i):<5} {str(ALLOCATION[i]):<12} {str(MAXIMUM[i]):<12} {str(need[i]):<12}")
safe, seq = is_safe(avail, ALLOCATION, need)
print(f"\n  safe: {safe}   safe sequence: {', '.join(seq)}")

ALLOC = [row[:] for row in ALLOCATION]        # mutated as requests are granted

def request(i, req):
    """Test one request against the live state, and apply it if granted."""
    avail, need = state(ALLOC)
    if any(req[j] > need[i][j] for j in range(len(TOTAL))):
        return "error: more than the declared maximum"
    if any(req[j] > avail[j] for j in range(len(TOTAL))):
        return f"wait: only {avail} is free"
    trial = [row[:] for row in ALLOC]
    trial[i] = [trial[i][j] + req[j] for j in range(len(TOTAL))]
    a2, n2 = state(trial)
    ok, s = is_safe(a2, trial, n2)
    if not ok:
        return "deny: granting it would leave no safe sequence"
    ALLOC[i] = trial[i]
    return f"grant: still safe ({', '.join(s)})"

print()
print("  REQUESTS, APPLIED IN ORDER. EACH GRANT CHANGES THE STATE FOR THE NEXT")
for i, req in ((1, [1, 0, 2]), (4, [3, 3, 0]), (0, [0, 2, 0])):
    before, _ = state(ALLOC)
    print(f"    available {str(before):<12} P{i} asks for {req}: {request(i, req)}")
print()
print("  The third request is refused even though (0, 2, 0) is physically free.")
print("  Availability is not the test; a safe sequence afterwards is.")
