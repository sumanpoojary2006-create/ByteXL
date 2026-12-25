"""Reference solution, Unit 7 mini project: subnet planner."""
import ipaddress

BLOCK = ipaddress.ip_network("192.168.10.0/24")
NEEDS = [("Link A-B", 2), ("Sales", 100), ("Engineering", 50), ("Support", 25), ("Servers", 10)]

def prefix_for(hosts):
    host_bits = 2
    while 2 ** host_bits - 2 < hosts:
        host_bits = host_bits + 1
    return 32 - host_bits

def allocate(needs):
    cursor = int(BLOCK.network_address)
    end = int(BLOCK.broadcast_address) + 1
    plan = []
    for name, hosts in needs:
        prefix = prefix_for(hosts)
        size = 2 ** (32 - prefix)
        if cursor % size != 0:
            cursor = cursor + (size - cursor % size)          # a block must start on a multiple of its own size
        if cursor + size > end:
            return plan, name
        plan.append((name, hosts, ipaddress.ip_network(str(ipaddress.ip_address(cursor)) + "/" + str(prefix))))
        cursor = cursor + size
    return plan, None

by_size = []
for name, hosts in NEEDS:
    by_size.append((hosts, name))
by_size.sort(reverse=True)                         # largest need first
largest_first = []
for hosts, name in by_size:
    largest_first.append((name, hosts))

for label, order in [("As listed", NEEDS), ("Largest first", largest_first)]:
    plan, failed = allocate(order)
    print(label)
    used = 0
    for name, hosts, network in plan:
        used = used + network.num_addresses
        print("   ", name, "needs", hosts, "->", network, "usable", network.num_addresses - 2,
              "| wasted", network.num_addresses - 2 - hosts)
    if failed:
        print("    NO ROOM left for", failed)
    else:
        print("    all fit; addresses used:", used, "of", BLOCK.num_addresses)
