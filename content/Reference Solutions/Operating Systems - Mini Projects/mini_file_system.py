"""Reference solution, Unit 15 mini project: mini file system simulator."""
BLOCK_SIZE   = 64          # bytes per block, small so the arithmetic is readable
TOTAL_BLOCKS = 32
DIRECT       = 4           # direct pointers in an inode
PTRS_PER_BLK = 8           # addresses an indirect block holds

class FileSystem:
    def __init__(self):
        self.bitmap = [0] * TOTAL_BLOCKS        # 0 free, 1 used
        self.inodes = {}                        # name -> dict
        self.data   = {}                        # block -> bytes

    def free_blocks(self):
        return [i for i, b in enumerate(self.bitmap) if b == 0]

    def runs(self):
        """Free blocks grouped into contiguous runs, as (start, length)."""
        out, free = [], self.free_blocks()
        for b in free:
            if out and out[-1][0] + out[-1][1] == b:
                out[-1] = (out[-1][0], out[-1][1] + 1)
            else:
                out.append((b, 1))
        return out

    def allocate(self, n):
        got = self.free_blocks()[:n]
        if len(got) < n:
            return None
        for b in got:
            self.bitmap[b] = 1
        return got

    def create(self, name, size):
        needed = -(-size // BLOCK_SIZE)                 # ceiling division
        indirect_needed = 1 if needed > DIRECT else 0
        blocks = self.allocate(needed + indirect_needed)
        if blocks is None:
            return f"no space: {needed + indirect_needed} blocks wanted, " \
                   f"{len(self.free_blocks())} free"
        data_blocks = blocks[:needed]
        inode = {"size": size, "direct": data_blocks[:DIRECT],
                 "indirect": None, "indirect_block": None}
        if needed > DIRECT:
            inode["indirect_block"] = blocks[needed]
            inode["indirect"] = data_blocks[DIRECT:]
        self.inodes[name] = inode
        return None

    def delete(self, name):
        node = self.inodes.pop(name)
        for b in node["direct"] + (node["indirect"] or []):
            self.bitmap[b] = 0
        if node["indirect_block"] is not None:
            self.bitmap[node["indirect_block"]] = 0

    def block_of(self, name, offset):
        """Which block holds the byte at this offset, and how it was reached."""
        node = self.inodes[name]
        if offset >= node["size"]:
            return None, "past the end of the file"
        idx = offset // BLOCK_SIZE
        if idx < DIRECT:
            return node["direct"][idx], "a direct pointer in the inode"
        return node["indirect"][idx - DIRECT], "one extra read, via the indirect block"

fs = FileSystem()
print("MINI FILE SYSTEM SIMULATOR")
print()
print(f"  block size {BLOCK_SIZE} bytes, {TOTAL_BLOCKS} blocks, "
      f"{DIRECT} direct pointers, {PTRS_PER_BLK} per indirect block")
print()

print("CREATING FILES")
print(f"  {'file':<12} {'bytes':>6} {'data blocks':>12} {'index blocks':>13}  reached by")
for name, size in (("notes.txt", 100), ("report.pdf", 400), ("tiny.cfg", 20)):
    err = fs.create(name, size)
    if err:
        print(f"  {name:<12} {size:>6}  {err}")
        continue
    node = fs.inodes[name]
    data = len(node["direct"]) + len(node["indirect"] or [])
    index = 1 if node["indirect_block"] is not None else 0
    how = "direct only" if index == 0 else "direct plus one indirect"
    print(f"  {name:<12} {size:>6} {data:>12} {index:>13}  {how}")

print()
print("FINDING A BYTE")
print(f"  {'file':<12} {'offset':>7} {'block':>6}  how")
for name, off in (("notes.txt", 0), ("notes.txt", 70), ("report.pdf", 300), ("report.pdf", 999)):
    blk, how = fs.block_of(name, off)
    print(f"  {name:<12} {off:>7} {str(blk):>6}  {how}")

print()
print("FREE SPACE, BEFORE AND AFTER A DELETE")
print(f"  free blocks {len(fs.free_blocks())}, in runs {fs.runs()}")
fs.delete("report.pdf")
print(f"  deleting report.pdf releases its data and its index block")
print(f"  free blocks {len(fs.free_blocks())}, in runs {fs.runs()}")

print()
print("FRAGMENTATION: THE SAME TOTAL, A DIFFERENT SHAPE")
fs.create("a.bin", 64); fs.create("b.bin", 64); fs.create("c.bin", 64)
fs.delete("b.bin")
free = len(fs.free_blocks())
runs = fs.runs()
longest = max(r[1] for r in runs)
print(f"  free blocks        {free}")
print(f"  free runs          {len(runs)}")
print(f"  longest run        {longest}")
print(f"  largest file that fits contiguously  {longest * BLOCK_SIZE} bytes")
print(f"  total free space                     {free * BLOCK_SIZE} bytes")
# A file needs blocks for its data AND for its index. Ask for what actually fits.
usable = free - 1                                   # one block goes to the indirect map
err = fs.create("big.bin", usable * BLOCK_SIZE)
node = fs.inodes.get("big.bin")
print(f"  one block of the {free} must hold the index, so {usable} are left for data")
print(f"  asking for {usable * BLOCK_SIZE} bytes: "
      f"{'refused, ' + err if err else 'allocated'}")
if node:
    blocks = sorted(node["direct"] + (node["indirect"] or []))
    spans = []
    for b in blocks:
        if spans and spans[-1][0] + spans[-1][1] == b:
            spans[-1] = (spans[-1][0], spans[-1][1] + 1)
        else:
            spans.append((b, 1))
    print(f"  its data sits in {len(spans)} separate runs: {spans}")
print()
print("  The file was placed in pieces, so free space that is scattered is still")
print("  usable. Contiguous allocation would have refused the same request.")
print("  The index block is the price: a map large enough to name scattered blocks.")
