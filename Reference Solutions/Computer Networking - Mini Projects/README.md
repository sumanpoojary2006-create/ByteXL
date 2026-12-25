# Reference Solutions: Computer Networking Mini Projects

Instructor copies of the eight mini projects in `content/Computer Networking/Mini Projects/` and of the capstone in `content/Computer Networking/Capstone Projects/` (`campusnet_capstone.py`). One file per brief, named to match. These are kept outside the course folder so they are never uploaded alongside the student material.

Each script is self-contained, uses only the Python standard library, is deterministic, and prints exactly the output shown in its brief's Sample Run (the brief is built from the script's real output).

Run one with:

```
python3 "subnet_planner.py"
```

Where a brief uses random numbers (frame damage, lossy link), the seed is fixed. A student's exact counts can differ by a few if they call the random generator in a different order; the pattern the brief describes must still hold: parity catches no 2-bit errors, CRC-8 catches almost all; a bigger window is faster but retransmits more.

| Script | Unit |
|---|---|
| frame_builder_and_error_detector.py | 4 |
| learning_switch.py | 5 |
| longest_prefix_router.py | 6 |
| subnet_planner.py | 7 |
| shortest_path_router.py | 8 |
| reliable_transfer.py | 10 |
| dns_message.py | 12 |
| message_authentication.py | 15 |
