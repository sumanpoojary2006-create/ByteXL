"""Reference solution, Unit 6 mini project: pipe-based work queue."""
import os, sys

WORKERS = 3
TASKS = list(range(1, 51))          # workers return n*n for each n

def worker(task_r, result_w, task_w, result_r):
    os.close(task_w); os.close(result_r)
    tasks = os.fdopen(task_r, "r")
    results = os.fdopen(result_w, "w")
    done = 0
    for line in tasks:
        n = int(line)
        results.write(f"{n} {n * n}\n")
        results.flush()
        done += 1
    results.write(f"done {done}\n")
    results.flush()
    os._exit(0)

task_r, task_w = os.pipe()
result_r, result_w = os.pipe()

print("PIPE-BASED WORK QUEUE")
print()
print(f"  one parent, {WORKERS} worker processes, {len(TASKS)} tasks")
print("  tasks go down one pipe, results come back up another")
print()
sys.stdout.flush()

kids = []
for _ in range(WORKERS):
    pid = os.fork()
    if pid == 0:
        worker(task_r, result_w, task_w, result_r)
    kids.append(pid)

os.close(task_r); os.close(result_w)

feed = os.fdopen(task_w, "w")
for n in TASKS:
    feed.write(f"{n}\n")
feed.close()                         # closing the write end is what ends the workers

collected, per_worker = {}, []
inbox = os.fdopen(result_r, "r")
for line in inbox:
    head, value = line.split()
    if head == "done":
        per_worker.append(int(value))
    else:
        collected[int(head)] = int(value)

for pid in kids:
    os.waitpid(pid, 0)

expected = {n: n * n for n in TASKS}
print("WHAT CAME BACK")
print(f"  tasks sent                  {len(TASKS)}")
print(f"  distinct results received   {len(collected)}")
print(f"  every result correct        {collected == expected}")
print(f"  sum of results              {sum(collected.values())}")
print(f"  expected sum                {sum(expected.values())}")
print()
print("HOW THE WORK DIVIDED")
print(f"  workers that reported in    {len(per_worker)}")
print(f"  tasks claimed in total      {sum(per_worker)}")
print(f"  split across workers        varies on every run")
print()
print("The totals are exact because every task is written once and read once.")
print("The split between workers is not fixed: whichever worker reaches the")
print("pipe first takes the next line, so a fast worker simply does more.")
