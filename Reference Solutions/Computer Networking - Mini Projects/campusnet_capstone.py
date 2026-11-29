"""Reference solution, capstone: CampusNet, a network built from the wire up to the application."""
import hashlib
import hmac
import ipaddress
import random
import zlib

# ---------------------------------------------------------------- Stage 1: the wire
PATH = [("laptop", "SW1", 100, 0.05), ("SW1", "R1", 1000, 0.2), ("R1", "R2", 1000, 1.0),
        ("R2", "R3", 100, 0.8), ("R3", "R4", 1000, 0.5), ("R4", "server", 1000, 1200)]
PACKET_BITS = 1500 * 8

def stage1():
    print("STAGE 1: the path")
    total = 0
    bottleneck = 0
    slowest = 100000
    for a, b, mbps, km in PATH:
        transmit = PACKET_BITS / (mbps * 1000)        # milliseconds
        travel = km / 200                             # 200 km per millisecond in fibre
        total = total + transmit + travel + 0.05      # 0.05 ms to process at each device
        if mbps < slowest:
            slowest = mbps
            bottleneck = a + "-" + b
    one_way = round(total, 2)
    print("   one-way delay for a 1500-byte packet:", one_way, "ms | round trip:", round(2 * total, 2), "ms")
    print("   bottleneck link:", bottleneck, "at", slowest, "Mbps")
    file_ms = 2_000_000 * 8 / (slowest * 1000)
    print("   2 MB file on the bottleneck alone:", round(file_ms), "ms")
    return 2 * total, file_ms

# ---------------------------------------------------------------- Stage 2: the link layer
def make_frame(dst, src, payload):
    body = dst + src + payload
    return body + zlib.crc32(body).to_bytes(4, "big")

def frame_ok(frame):
    return zlib.crc32(frame[:-4]) == int.from_bytes(frame[-4:], "big")

def stage2():
    print("STAGE 2: the link layer")
    frame = make_frame(b"\xaa\x00\x01", b"\xaa\x00\x02", b"GET /index.html")
    print("   frame:", len(frame), "bytes | intact:", frame_ok(frame))
    rng = random.Random(2)
    bad = 0
    for trial in range(1000):
        damaged = bytearray(frame)
        damaged[rng.randrange(len(frame))] ^= 1 << rng.randrange(8)
        if not frame_ok(bytes(damaged)):
            bad = bad + 1
    print("   1000 frames with one flipped bit: CRC-32 caught", bad)
    ports = {"laptop": 1, "phone": 2, "printer": 3, "R1": 4}
    table = {}
    floods = 0
    for sender, receiver in [("laptop", "R1"), ("R1", "laptop"), ("phone", "laptop"), ("laptop", "printer"),
                             ("printer", "laptop"), ("phone", "printer")]:
        table[sender] = ports[sender]
        if receiver not in table:
            floods = floods + 1
    print("   switch SW1: 6 frames, flooded", floods, "forwarded", 6 - floods, "| learned", len(table), "hosts")

# ---------------------------------------------------------------- Stage 3: addresses and forwarding
def stage3():
    print("STAGE 3: addresses and forwarding")
    block = ipaddress.ip_network("10.10.0.0/22")
    needs = [("Hostel", 400), ("Library", 100), ("Labs", 60), ("Servers", 20)]
    cursor = int(block.network_address)
    subnets = {}
    for name, hosts in needs:
        host_bits = 2
        while 2 ** host_bits - 2 < hosts:
            host_bits = host_bits + 1
        size = 2 ** host_bits
        if cursor % size != 0:
            cursor = cursor + (size - cursor % size)
        subnets[name] = ipaddress.ip_network(str(ipaddress.ip_address(cursor)) + "/" + str(32 - host_bits))
        print("  ", name, "needs", hosts, "->", subnets[name], "usable", size - 2)
        cursor = cursor + size
    print("   addresses left in the /22:", int(block.broadcast_address) + 1 - cursor)
    routes = [("0.0.0.0/0", "R5"), ("10.10.0.0/23", "local"), ("10.10.2.0/25", "R2"),
              ("10.10.2.128/26", "R3"), ("10.10.2.192/27", "R4")]
    for address in ["10.10.0.77", "10.10.2.10", "10.10.2.130", "10.10.2.200", "8.8.8.8"]:
        best, hop = -1, None
        for prefix, next_hop in routes:
            network = ipaddress.ip_network(prefix)
            if ipaddress.ip_address(address) in network and network.prefixlen > best:
                best, hop = network.prefixlen, next_hop
        print("   R1 sends", address, "to", hop, "(/" + str(best) + ")")
    ttl = 64
    for router in ["R1", "R2", "R3", "R4"]:
        ttl = ttl - 1
    print("   TTL after 4 routers:", ttl)
    return subnets

# ---------------------------------------------------------------- Stage 4: routing
LINKS = [("R1", "R2", 2), ("R1", "R3", 6), ("R2", "R3", 1), ("R2", "R4", 5),
         ("R3", "R4", 2), ("R3", "R5", 4), ("R4", "R5", 1)]

def dijkstra(source, links):
    cost = {source: 0}
    previous = {}
    finished = []
    while len(finished) < len(cost):
        current = None
        for router in cost:
            if router not in finished and (current is None or cost[router] < cost[current]):
                current = router
        finished.append(current)
        for a, b, c in links:
            for here, there in [(a, b), (b, a)]:
                if here == current and there not in finished:
                    if there not in cost or cost[here] + c < cost[there]:
                        cost[there] = cost[here] + c
                        previous[there] = here
    return cost, previous

def route_to(destination, previous, source):
    path = [destination]
    while path[-1] != source:
        path.append(previous[path[-1]])
    path.reverse()
    return path

def stage4():
    print("STAGE 4: routing")
    cost, previous = dijkstra("R1", LINKS)
    print("   R1 to R4:", "-".join(route_to("R4", previous, "R1")), "cost", cost["R4"])
    remaining = []
    for link in LINKS:
        if link[:2] != ("R2", "R3"):
            remaining.append(link)
    cost2, previous2 = dijkstra("R1", remaining)
    print("   R2-R3 fails; R1 to R4:", "-".join(route_to("R4", previous2, "R1")), "cost", cost2["R4"])
    return cost["R4"]

# ---------------------------------------------------------------- Stage 5: transport
def transfer(packets, window, loss, seed):          # loss is the chance a packet is lost, e.g. 0.02
    rng = random.Random(seed)
    base = 0
    rounds = 0
    sent = 0
    while base < packets:
        rounds = rounds + 1
        delivered = 0
        broken = False
        for seq in range(base, min(base + window, packets)):
            sent = sent + 1
            if rng.random() < loss:
                broken = True
            elif not broken:
                delivered = delivered + 1
        base = base + delivered
    return rounds, sent

def stage5(rtt, file_ms):
    print("STAGE 5: moving the 2 MB file")
    packets = -(-2_000_000 // 1460)
    best = None
    for window in [1, 16, 64, 256]:
        rounds, sent = transfer(packets, window, 0.02, 5)
        window_ms = rounds * rtt
        real = max(window_ms, file_ms)                  # the slower of the two limits decides
        reason = "window-limited" if window_ms > file_ms else "bandwidth-limited"
        print("   window", window, ":", rounds, "round trips,", sent, "packets sent,", round(real), "ms,", reason)
        if best is None or real < best:
            best = real
    return best

# ---------------------------------------------------------------- Stage 6: application
def parse_request(text):
    lines = text.split("\r\n")
    method, path, version = lines[0].split(" ")
    headers = {}
    for line in lines[1:]:
        if line == "":
            break
        name, value = line.split(": ")
        headers[name.lower()] = value
    return method, path, headers

def build_response(status, reason, body):
    return "HTTP/1.1 " + str(status) + " " + reason + "\r\nContent-Length: " + str(len(body)) + "\r\n\r\n" + body

def handle(request):
    method, path, headers = parse_request(request)
    if method != "GET":
        return build_response(405, "Method Not Allowed", "")
    if path == "/index.html":
        return build_response(200, "OK", "<h1>Campus</h1>")
    return build_response(404, "Not Found", "no such page")

def stage6(rtt):
    print("STAGE 6: DNS and HTTP")
    cache = {}
    now = 0
    for second in [0, 10, 4000]:
        now = second
        if "www.campus.edu" in cache and cache["www.campus.edu"] > now:
            print("   t =", second, "s: DNS cache hit, 0 ms")
        else:
            cache["www.campus.edu"] = now + 3600
            print("   t =", second, "s: DNS cache miss, 80 ms, answer cached for 3600 s")
    for request in ["GET /index.html HTTP/1.1\r\nHost: www.campus.edu\r\n\r\n",
                    "GET /missing HTTP/1.1\r\nHost: www.campus.edu\r\n\r\n",
                    "POST /index.html HTTP/1.1\r\nHost: www.campus.edu\r\n\r\n"]:
        method, path, headers = parse_request(request)
        print("  ", method, path, "->", handle(request).split("\r\n")[0])
    return 80 + 2 * rtt

# ---------------------------------------------------------------- Stage 7: security and resilience
KEY = b"campus-shared-key"

def sign(text):
    return hmac.new(KEY, text.encode(), hashlib.sha256).hexdigest()

def stage7():
    print("STAGE 7: security and resilience")
    message = "GET /index.html&nonce=n1&time=100"
    tag = sign(message)
    print("   genuine request accepted:", hmac.compare_digest(tag, sign(message)))
    print("   changed request accepted:", hmac.compare_digest(tag, sign(message.replace("index", "admin"))))
    rng = random.Random(7)
    wait = 0
    delay = 100
    for attempt in range(1, 5):
        failed = rng.random() < 0.6 and attempt < 4
        if failed:
            print("   attempt", attempt, "failed, waiting", delay, "ms")
            wait = wait + delay
            delay = delay * 2
        else:
            print("   attempt", attempt, "succeeded")
            break
    return wait

# ---------------------------------------------------------------- the final report
def main():
    rtt, file_ms = stage1()
    stage2()
    stage3()
    stage4()
    transfer_ms = stage5(rtt, file_ms)
    setup_ms = stage6(rtt)
    retry_ms = stage7()
    print("PAGE LOAD REPORT")
    print("   DNS and the two handshakes:", round(setup_ms, 1), "ms")
    print("   file transfer:", round(transfer_ms), "ms")
    print("   waiting between retries:", retry_ms, "ms")
    print("   total:", round(setup_ms + transfer_ms + retry_ms), "ms")

main()
