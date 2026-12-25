# Reference Solutions: Operating Systems Mini Projects

Instructor copies of the eight mini projects in `content/Operating Systems/Mini Projects/`. One file per brief, named to match. These are kept outside the course folder so they are never uploaded alongside the student material.

Every script is self-contained, runs on the Python standard library, and prints exactly the output shown in its brief's Sample Run. Run one with:

```
python3 "cpu_scheduler_simulator.py"
```

Each was run three to five times and produces identical output every time. That is deliberate, and it is the reason several of them report totals and verdicts rather than per-worker or per-thread detail. `pipe_work_queue.py` and `bounded_buffer.py` divide work between real processes and real threads, so the split changes on every run; they print the totals, which do not. `process_tree_explorer.py` prints no process ids for the same reason.

Four scripts reuse the worked examples from the lessons, so a student can check their own answers against the unit they have just finished:

| Script | Reuses | From |
|---|---|---|
| `cpu_scheduler_simulator.py` | four jobs, arrivals 0/2/4/5 | Unit 5 |
| `deadlock_detector.py` | five processes, totals 10/5/7, safe sequence P1 P3 P4 P0 P2 | Unit 10 |
| `page_replacement_comparator.py` | the 20-reference string, and Belady's 12-reference string | Unit 13 |
| `disk_scheduling_analyser.py` | head at 53, the eight-request queue, FCFS 640 and SSTF 236 | Unit 14 |

A student's numbers will differ wherever a brief asks them to invent their own input. The shape of the result should not: Belady's anomaly at four frames, SSTF starving the far cylinder, the banker refusing a request whose resources are physically free.
