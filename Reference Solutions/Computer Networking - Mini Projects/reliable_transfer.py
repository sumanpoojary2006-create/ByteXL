"""Reference solution, Unit 10 mini project: reliable transfer over a lossy link."""
import random

def transfer(packets, window, loss, seed):
    rng = random.Random(seed)                      # fixed seed: the same losses on every run
    base = 0
    sent = 0
    rounds = 0
    while base < packets:
        rounds = rounds + 1                        # one round trip
        delivered = 0
        broken = False
        for seq in range(base, min(base + window, packets)):
            sent = sent + 1
            lost = rng.random() < loss
            if lost:
                broken = True                      # everything after a loss is out of order
            elif not broken:
                delivered = delivered + 1
        base = base + delivered                    # the cumulative acknowledgement moves the window
    return rounds, sent

PACKETS = 40
for loss in [0.0, 0.1, 0.3]:
    print("Loss rate", int(loss * 100), "percent")
    for window in [1, 4, 8]:
        rounds, sent = transfer(PACKETS, window, loss, 10)
        print("   window", window, ":", rounds, "round trips,", sent, "transmissions for", PACKETS, "packets")
