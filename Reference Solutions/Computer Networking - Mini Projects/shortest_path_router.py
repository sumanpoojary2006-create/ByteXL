"""Reference solution, Unit 8 mini project: shortest-path router."""
LINKS = [("A", "B", 2), ("A", "C", 5), ("B", "C", 1), ("B", "D", 4), ("C", "D", 2),
         ("C", "E", 7), ("D", "E", 3), ("D", "F", 6), ("E", "F", 1), ("F", "G", 2), ("E", "G", 5)]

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
        for a, b, link_cost in links:
            for here, there in [(a, b), (b, a)]:
                if here == current and there not in finished:
                    if there not in cost or cost[here] + link_cost < cost[there]:
                        cost[there] = cost[here] + link_cost
                        previous[there] = here
    return cost, previous

def next_hops(source, previous):
    hops = {}
    for destination in previous:
        step = destination
        while previous[step] != source:
            step = previous[step]
        hops[destination] = step
    return hops

cost, previous = dijkstra("A", LINKS)
before = next_hops("A", previous)
print("Router A, all links up")
for destination in sorted(cost):
    if destination != "A":
        print("   to", destination, ": cost", cost[destination], "via", before[destination])

remaining = []
for link in LINKS:
    if link[:2] != ("B", "C"):
        remaining.append(link)
cost2, previous2 = dijkstra("A", remaining)
after = next_hops("A", previous2)
print("Link B-C fails")
changed = 0
for destination in sorted(cost2):
    if destination != "A" and (cost2[destination] != cost[destination] or after[destination] != before[destination]):
        changed = changed + 1
        print("   to", destination, ": cost", cost[destination], "->", cost2[destination],
              "| via", before[destination], "->", after[destination])
print("Destinations whose route changed:", changed, "of", len(cost2) - 1)

routers = ["A", "B", "C", "D", "E", "F", "G"]
table_changes = 0
for router in routers:
    c1, p1 = dijkstra(router, LINKS)
    c2, p2 = dijkstra(router, remaining)
    if next_hops(router, p1) != next_hops(router, p2):
        table_changes = table_changes + 1
print("Routers whose forwarding table changed:", table_changes, "of", len(routers))
