"""Reference solution, Unit 6 mini project: longest-prefix router."""
import ipaddress

ROUTES = [("0.0.0.0/0", "ISP gateway"),
          ("10.0.0.0/8", "core router"),
          ("10.20.0.0/16", "Mumbai office"),
          ("10.20.30.0/24", "Mumbai floor 3"),
          ("10.20.30.64/26", "floor 3 lab"),
          ("192.168.1.0/24", "guest Wi-Fi"),
          ("203.0.113.0/24", "partner link")]

def lookup(address, routes):
    best_length = -1
    best_hop = None
    for prefix, hop in routes:
        network = ipaddress.ip_network(prefix)
        if ipaddress.ip_address(address) in network and network.prefixlen > best_length:
            best_length = network.prefixlen
            best_hop = hop
    return best_length, best_hop

destinations = ["10.20.30.70", "10.20.30.200", "10.20.99.1", "10.99.0.5", "192.168.1.40", "203.0.113.9", "8.8.8.8"]
for address in destinations:
    length, hop = lookup(address, ROUTES)
    print(address, "-> /" + str(length), hop)

print()
print("First match instead of longest match:")
for address in ["10.20.30.70", "8.8.8.8"]:
    for prefix, hop in ROUTES:
        if ipaddress.ip_address(address) in ipaddress.ip_network(prefix):
            print(address, "->", prefix, hop)
            break

no_default = []
for route in ROUTES:
    if route[0] != "0.0.0.0/0":
        no_default.append(route)
print()
print("Default route removed:")
for address in ["8.8.8.8", "10.99.0.5"]:
    length, hop = lookup(address, no_default)
    print(address, "->", hop if hop else "unreachable, packet dropped")

with_host_route = ROUTES + [("10.20.30.70/32", "quarantine box")]
print()
print("After adding a /32 host route:", lookup("10.20.30.70", with_host_route)[1], "and", lookup("10.20.30.71", with_host_route)[1])
