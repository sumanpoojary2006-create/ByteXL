"""Reference solution, Unit 9 mini project: bounded-buffer producer-consumer."""
import threading

CAPACITY   = 4
PRODUCERS  = 3
CONSUMERS  = 2
PER_PRODUCER = 500
POISON = None

buffer, lock = [], threading.Lock()
not_full  = threading.Condition(lock)
not_empty = threading.Condition(lock)
high_water = 0
consumed_count, consumed_sum = 0, 0
per_consumer = {}

def put(item):
    global high_water
    with not_full:
        while len(buffer) == CAPACITY:
            not_full.wait()
        buffer.append(item)
        high_water = max(high_water, len(buffer))
        not_empty.notify()

def take():
    with not_empty:
        while not buffer:
            not_empty.wait()
        item = buffer.pop(0)
        not_full.notify()
        return item

def producer(pid):
    for n in range(1, PER_PRODUCER + 1):
        put(n)

def consumer(cid):
    global consumed_count, consumed_sum
    taken = 0
    while True:
        item = take()
        if item is POISON:
            break
        with lock:
            consumed_count += 1
            consumed_sum += item
        taken += 1
    per_consumer[cid] = taken

prods = [threading.Thread(target=producer, args=(i,)) for i in range(PRODUCERS)]
cons  = [threading.Thread(target=consumer, args=(i,)) for i in range(CONSUMERS)]
for t in prods + cons:
    t.start()
for t in prods:
    t.join()
for _ in cons:
    put(POISON)                      # one pill per consumer, behind every real item
for t in cons:
    t.join()

produced = PRODUCERS * PER_PRODUCER
expected_sum = PRODUCERS * PER_PRODUCER * (PER_PRODUCER + 1) // 2

print("BOUNDED-BUFFER PRODUCER-CONSUMER")
print()
print(f"  buffer capacity      {CAPACITY}")
print(f"  producers            {PRODUCERS}, each producing {PER_PRODUCER} items")
print(f"  consumers            {CONSUMERS}")
print()
print("NOTHING LOST, NOTHING DUPLICATED")
print(f"  items produced       {produced}")
print(f"  items consumed       {consumed_count}")
print(f"  counts match         {consumed_count == produced}")
print(f"  sum of items         {consumed_sum}")
print(f"  expected sum         {expected_sum}")
print(f"  sums match           {consumed_sum == expected_sum}")
print()
print("THE BUFFER BOUND HELD")
print(f"  capacity             {CAPACITY}")
print(f"  highest occupancy    {high_water}")
print(f"  never exceeded       {high_water <= CAPACITY}")
print()
print("HOW THE WORK DIVIDED")
print(f"  consumers that finished  {len(per_consumer)}")
print(f"  items taken in total     {sum(per_consumer.values())}")
print("  split between consumers  varies on every run")
print()
print("The totals are exact and the split is not. That is the correct result:")
print("the invariant is that every item is consumed once, not that each")
print("consumer gets an equal share.")
