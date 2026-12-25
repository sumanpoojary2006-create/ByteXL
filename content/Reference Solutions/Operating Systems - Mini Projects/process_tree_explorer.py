"""Reference solution, Unit 3 mini project: process tree explorer."""
import os, sys, time

CHILDREN = 3
GRANDCHILD_CODE = 7

def grandchild():
    """A leaf process. Exits with a code its parent reads back."""
    os._exit(GRANDCHILD_CODE)

def child(index):
    """Forks one grandchild, waits for it, exits with a code that reports both."""
    pid = os.fork()
    if pid == 0:
        grandchild()
    _, status = os.waitpid(pid, 0)
    seen = os.waitstatus_to_exitcode(status)
    # exit code carries the index, plus 100 if the grandchild's code came back wrong
    os._exit(index if seen == GRANDCHILD_CODE else index + 100)

print("PROCESS TREE EXPLORER")
print()
print(f"The root forks {CHILDREN} children. Each child forks one grandchild,")
print("waits for it, and exits with its own index as its status.")
print()

sys.stdout.flush()
kids = []
for i in range(1, CHILDREN + 1):
    pid = os.fork()
    if pid == 0:
        child(i)
    kids.append((i, pid))

reaped = {}
while len(reaped) < len(kids):
    pid, status = os.wait()
    reaped[pid] = os.waitstatus_to_exitcode(status)

print("WHAT THE ROOT COLLECTED")
print(f"  {'child':<10} {'exit code':>9} {'expected':>9}  verdict")
for i, pid in kids:
    code = reaped[pid]
    ok = code == i
    print(f"  {'child-' + str(i):<10} {code:>9} {i:>9}  "
          f"{'reaped its grandchild correctly' if ok else 'GRANDCHILD STATUS LOST'}")

print()
print("A CHILD THAT HAS EXITED BUT NOT BEEN WAITED FOR")
sys.stdout.flush()
zpid = os.fork()
if zpid == 0:
    os._exit(0)
time.sleep(0.3)
done, status = os.waitpid(zpid, os.WNOHANG)
print(f"  the child exited 0.3 s ago and the kernel still had its status: "
      f"{'yes' if done == zpid else 'no'}")
print("  that is the zombie state: the process is gone, the exit status is not")
try:
    os.waitpid(zpid, os.WNOHANG)
    released = False
except ChildProcessError:
    released = True
print(f"  asking for its status a second time fails, so the entry is released: "
      f"{'yes' if released else 'no'}")

print()
print("SUMMARY")
print(f"  children forked        {len(kids)}")
print(f"  children reaped        {len(reaped)}")
print(f"  grandchildren reaped   {sum(1 for i, p in kids if reaped[p] == i)}")
print(f"  zombies left behind    {len(kids) - len(reaped)}")
print()
print("Process ids differ on every run, so none are printed. The structure does not.")
