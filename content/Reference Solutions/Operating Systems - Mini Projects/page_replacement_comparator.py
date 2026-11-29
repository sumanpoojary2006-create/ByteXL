"""Reference solution, Unit 13 mini project: page replacement comparator."""
BELADY = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
STRING = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]

def fifo(refs, frames):
    q, faults = [], 0
    for p in refs:
        if p in q:
            continue
        faults += 1
        if len(q) == frames:
            q.pop(0)
        q.append(p)
    return faults

def lru(refs, frames):
    res, faults = [], 0
    for p in refs:
        if p in res:
            res.remove(p); res.append(p); continue
        faults += 1
        if len(res) == frames:
            res.pop(0)
        res.append(p)
    return faults

def optimal(refs, frames):
    res, faults = [], 0
    for i, p in enumerate(refs):
        if p in res:
            continue
        faults += 1
        if len(res) == frames:
            later = refs[i + 1:]
            victim = max(sorted(res),
                         key=lambda c: later.index(c) if c in later else len(later) + 99)
            res.remove(victim)
        res.append(p)
    return faults

def clock(refs, frames):
    slots, bits, hand, faults = [], [], 0, 0
    for p in refs:
        if p in slots:
            bits[slots.index(p)] = 1
            continue
        faults += 1
        if len(slots) < frames:
            slots.append(p); bits.append(1)
            hand = len(slots) % frames if frames else 0
            continue
        while bits[hand] == 1:
            bits[hand] = 0
            hand = (hand + 1) % frames
        slots[hand] = p
        bits[hand] = 1
        hand = (hand + 1) % frames
    return faults

RULES = (("FIFO", fifo), ("LRU", lru), ("Clock", clock), ("Optimal", optimal))

print("PAGE REPLACEMENT COMPARATOR")
print()
print(f"  reference string: {' '.join(map(str, STRING))}")
print(f"  distinct pages:   {len(set(STRING))}")
print()
print(f"  {'frames':>6}  {'FIFO':>5} {'LRU':>5} {'Clock':>6} {'Optimal':>8}   "
      f"{'LRU above opt':>13} {'FIFO above opt':>14}")
for f in range(1, 8):
    counts = {name: fn(STRING, f) for name, fn in RULES}
    print(f"  {f:>6}  {counts['FIFO']:>5} {counts['LRU']:>5} {counts['Clock']:>6} "
          f"{counts['Optimal']:>8}   {counts['LRU'] - counts['Optimal']:>13} "
          f"{counts['FIFO'] - counts['Optimal']:>14}")

print()
print("THE COMPULSORY FLOOR")
print(f"  every distinct page must arrive once, so no rule beats {len(set(STRING))} faults")
print()
print("BELADY'S ANOMALY: MORE FRAMES, MORE FAULTS")
print(f"  string: {' '.join(map(str, BELADY))}")
print(f"  {'frames':>6}  {'FIFO':>5} {'LRU':>5}  monotonic so far")
prev_f = prev_l = None
for f in range(1, 6):
    ff, lf = fifo(BELADY, f), lru(BELADY, f)
    note = []
    if prev_f is not None and ff > prev_f:
        note.append("FIFO got WORSE")
    if prev_l is not None and lf > prev_l:
        note.append("LRU got worse")
    print(f"  {f:>6}  {ff:>5} {lf:>5}  {', '.join(note) if note else 'yes'}")
    prev_f, prev_l = ff, lf
print()
print("  FIFO goes from 9 faults at three frames to 10 at four. LRU never does,")
print("  because its ordering does not depend on how many frames there are.")
