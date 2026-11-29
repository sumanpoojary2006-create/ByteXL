# Unit 8: Routing & Internet Routing

## Set 1

### CN - MCQ - 8.1.1
Difficulty: Easy
Topic: Drawback of static routes

What is the main drawback of static routing on a large network?

A. It needs every router to share one address
B. It cannot react to failures
C. It stops routers from using a metric
D. It makes routers forward packets slowly

Answer: B

Explanation: Static routes are typed in by hand, so when a link fails nothing changes until an administrator edits them. On a large network that does not scale.

### CN - MCQ - 8.1.2
Difficulty: Easy
Topic: What a table entry says

What does a routing table entry tell a router about a destination network?

A. Which next hop to use
B. What data the packet carries
C. Who owns the destination network
D. How many hosts the network has

Answer: A

Explanation: Each entry maps a destination network to the next hop and interface to send packets towards it, usually with a metric for comparing routes.

### CN - MCQ - 8.1.3
Difficulty: Medium
Topic: Cheapest path in a small graph

A packet may go from A to D by several routes. The costs are A to B 2, A to C 5, B to C 1, B to D 4 and C to D 1. What does the cheapest route cost?

A. 3
B. 4
C. 5
D. 6

Answer: B

Explanation: The path A–B–C–D costs 2 + 1 + 1 = 4. The direct choices A–C–D cost 6 and A–B–D cost 6, so 4 is the lowest.

### CN - MCQ - 8.1.4
Difficulty: Easy
Topic: Metric used by RIP

What does RIP use as its metric?

A. A cost set by the administrator
B. Link bandwidth
C. Delay in milliseconds
D. Hop count

Answer: D

Explanation: RIP counts the number of routers between the source and the destination and prefers the path with fewer hops.

### CN - MCQ - 8.1.5
Difficulty: Medium
Topic: Purpose of OSPF areas

Why does OSPF divide a large network into areas?

A. To stop routers from sending Hello packets
B. To limit what each router must store
C. To give every router the same table
D. To remove the need for a metric

Answer: B

Explanation: Routers hold detailed topology only for their own area and summaries of the others. This keeps databases and calculations small.

### CN - MCQ - 8.1.6
Difficulty: Medium
Topic: Cause of count-to-infinity

Why can count-to-infinity happen in distance-vector routing?

A. Link costs become too large to store
B. Neighbours stop sending their tables
C. Stale distances keep circulating
D. Routers run out of memory for routes

Answer: C

Explanation: After a failure, routers keep passing each other distances that were true before the failure. Each exchange raises the numbers a little, and the false route lingers.

### CN - MCQ - 8.1.7
Difficulty: Easy
Topic: Protocol between autonomous systems

Which kind of routing protocol runs between different autonomous systems?

A. A static protocol
B. An interior protocol
C. An exterior protocol
D. A link-layer protocol

Answer: C

Explanation: Interior protocols run inside one autonomous system. Between autonomous systems an exterior protocol is used, which on the Internet is BGP.

### CN - MCQ - 8.1.8
Difficulty: Hard
Topic: Dijkstra on six routers

In a six-router network the link costs are A–B 7, A–C 9, A–F 14, B–C 10, B–D 15, C–D 11, C–F 2, D–E 6 and E–F 9. What is the lowest total cost from A to E?

A. 20
B. 23
C. 26
D. 28

Answer: A

Explanation: The cheapest path is A–C–F–E, which costs 9 + 2 + 9 = 20. The nearest alternatives are A–F–E at 23 and A–C–D–E at 26.

### CN - MCQ - 8.1.9
Difficulty: Medium
Topic: Updating a distance

Router A is linked to B at cost 2 and to C at cost 1. B reports a distance of 4 to network X, and C reports 6. What distance to X does A record?

A. 10
B. 7
C. 6
D. 4

Answer: C

Explanation: Going through B costs 2 + 4 = 6, and going through C costs 1 + 6 = 7. A keeps the smaller, which is 6.

### CN - MCQ - 8.1.10
Difficulty: Hard
Topic: Steering traffic with BGP

A company wants traffic to leave through provider P1, even though P2 gives a shorter AS path. Which BGP attribute should it raise for routes learned from P1?

A. Router ID
B. AS path length
C. Hop count
D. Local preference

Answer: D

Explanation: BGP compares local preference before it looks at the AS path length. A higher value on P1's routes makes them win even when P2's path is shorter.

## Set 2

### CN - MCQ - 8.2.1
Difficulty: Medium
Topic: Why the interface is listed

Why does a routing table entry name an outgoing interface as well as a next hop?

A. It names the link to use
B. It shows who owns the next hop
C. Hosts need it to pick a port number
D. It lists the packets already sent

Answer: A

Explanation: A router can have many links. The interface names the one that leads to the next hop, so the packet goes out of the right port.

### CN - MCQ - 8.2.2
Difficulty: Medium
Topic: Interior or exterior

A university runs routing inside its own network. Which kind of protocol does it use there?

A. An exterior protocol
B. A broadcast protocol
C. A physical protocol
D. An interior protocol

Answer: D

Explanation: Routing inside one autonomous system uses an interior protocol. Exterior protocols are used between autonomous systems.

### CN - MCQ - 8.2.3
Difficulty: Easy
Topic: Where static routes come from

Who creates a static route?

A. The neighbouring routers
B. The Internet's central authority
C. The destination host
D. An administrator, by hand

Answer: D

Explanation: A static route is configured manually and stays until someone changes it.

### CN - MCQ - 8.2.4
Difficulty: Easy
Topic: What an OSPF Hello does

What is the purpose of the Hello packets in OSPF?

A. To find neighbours
B. To assign IP addresses
C. To set the link cost
D. To carry user data

Answer: A

Explanation: Routers send Hellos to discover neighbours and to confirm they are still alive.

### CN - MCQ - 8.2.5
Difficulty: Medium
Topic: Why DV is routing by rumour

Why is distance-vector routing sometimes called routing by rumour?

A. Routers learn from the Internet
B. Routers guess random costs
C. Neighbours' word is believed
D. Packets carry the routes

Answer: C

Explanation: A router has no map. It only believes what each neighbour says about distances, and neighbours may themselves be repeating something they heard.

### CN - MCQ - 8.2.6
Difficulty: Easy
Topic: Choosing between two routes

A router knows two routes to the same network with metrics 5 and 8 from the same protocol. Which does it install?

A. Neither until asked
B. The route with metric 5
C. The route with metric 8
D. Both, and alternates packets

Answer: B

Explanation: When routes come from the same protocol, the lower metric means the better route, so the router installs the one with metric 5.

### CN - MCQ - 8.2.7
Difficulty: Medium
Topic: When a static route fits

When is a static route a sensible choice?

A. A small one-exit stub network
B. A network with hundreds of routers
C. A network whose links fail often
D. A network with many exits

Answer: A

Explanation: A stub network has just one way out, so one fixed default route is enough. There is nothing for a protocol to decide.

### CN - MCQ - 8.2.8
Difficulty: Hard
Topic: Cost after a failure

Link costs are A–B 1, B–D 1, A–C 2 and C–D 2. Link A–B fails. By how much does the cheapest cost from A to D rise?

A. 1
B. 2
C. 3
D. 4

Answer: B

Explanation: Before the failure the best path is A–B–D at cost 2. Afterwards only A–C–D is left, costing 2 + 2 = 4. The cost rises by 4 − 2 = 2.

### CN - MCQ - 8.2.9
Difficulty: Easy
Topic: What link-state routers build

What does each link-state router build from the advertisements it receives?

A. A map of the whole topology
B. A table of port numbers
C. A list of its neighbours' hosts
D. A copy of every packet seen

Answer: A

Explanation: Every router floods its links and costs, and each one collects all the advertisements into a database that describes the entire network.

### CN - MCQ - 8.2.10
Difficulty: Easy
Topic: Meaning of a metric

What is a metric in routing?

A. The speed of a router's processor
B. The size of a routing table
C. The number of hosts on a network
D. A number for comparing routes

Answer: D

Explanation: A metric gives each route a cost, such as hops or delay. A router uses it to choose the best of several routes.

### CN - MCQ - 8.2.11
Difficulty: Hard
Topic: Route that loops back

AS 65001 receives a route whose AS path is 65002, 65001, 65003. What does it do?

A. Prefers it as the shortest
B. Sends it back to AS 65002
C. Discards it as a loop
D. Removes its own AS and uses it

Answer: C

Explanation: The path already contains AS 65001, which means the route has passed through it before. Accepting it would create a loop, so it is rejected.

### CN - MCQ - 8.2.12
Difficulty: Medium
Topic: Why paths agree

Why do all link-state routers compute consistent shortest paths?

A. They use the same link speed
B. They copy each other's tables
C. They share one processor
D. They hold the same database

Answer: D

Explanation: Flooding gives every router the same topology database. Running the same algorithm on the same data gives consistent results.

### CN - MCQ - 8.2.13
Difficulty: Easy
Topic: What BGP exchanges

What does BGP exchange between autonomous systems?

A. User passwords
B. Whole link-state maps
C. Prefix reachability
D. Packets for delivery

Answer: C

Explanation: BGP routers tell their neighbours which prefixes they can reach and through which AS path.

### CN - MCQ - 8.2.14
Difficulty: Hard
Topic: Reading an AS path

AS 65010 originates a prefix. Its announcement passes through AS 65020 and AS 65030 before reaching AS 65040. What AS path does AS 65040 see?

A. 65020, 65030, 65040
B. 65010, 65020, 65030
C. 65040, 65030, 65020
D. 65030, 65020, 65010

Answer: D

Explanation: Each AS adds its number to the front of the path as it passes the announcement on. The nearest AS is first and the origin is last.

### CN - MCQ - 8.2.15
Difficulty: Medium
Topic: What split horizon does

What does split horizon do?

A. Halves every metric
B. Won't echo a route back
C. Splits packets between two links
D. Blocks all updates for a while

Answer: B

Explanation: A router does not advertise a route back to the neighbour it learned it from. This removes the simplest loops that cause count-to-infinity.

### CN - MCQ - 8.2.16
Difficulty: Easy
Topic: Graph model of a network

When a network is drawn as a graph for routing, what do the nodes and edges stand for?

A. Cables and signals
B. Routers and links
C. Packets and acknowledgements
D. Hosts and ports

Answer: B

Explanation: In the graph model each router is a node and each link between routers is an edge carrying a cost.

### CN - MCQ - 8.2.17
Difficulty: Medium
Topic: OSPF advertisement flooding

When an OSPF router learns that a link in its area changed, what does it do?

A. Rewrites its Hello timer
B. Asks a host to confirm
C. Floods the change
D. Waits for the next update

Answer: C

Explanation: OSPF is link-state, so a change is flooded within the area. Every router updates its database and reruns the shortest-path calculation.

### CN - MCQ - 8.2.18
Difficulty: Hard
Topic: A distance-vector table update

Router A is linked to B at cost 1 and to C at cost 4. B advertises X at 3 and Y at 7. C advertises X at 1 and Y at 2. Which entries does A choose?

A. X at 1 via C, Y at 2 via C
B. X at 4 via B, Y at 8 via B
C. X at 5 via C, Y at 8 via B
D. X at 4 via B, Y at 6 via C

Answer: D

Explanation: For X, B gives 1 + 3 = 4 and C gives 4 + 1 = 5, so B wins. For Y, B gives 1 + 7 = 8 and C gives 4 + 2 = 6, so C wins.

### CN - MCQ - 8.2.19
Difficulty: Hard
Topic: OSPF path cost

OSPF cost is 100 divided by the link bandwidth in Mbps. A path crosses a 100 Mbps link and then a 10 Mbps link. What is its total cost?

A. 110
B. 11
C. 10
D. 1

Answer: B

Explanation: The 100 Mbps link costs 100 ÷ 100 = 1 and the 10 Mbps link costs 100 ÷ 10 = 10. The path costs 1 + 10 = 11.

### CN - MCQ - 8.2.20
Difficulty: Medium
Topic: Missed RIP updates

RIP routers send updates every 30 s and treat a route as invalid after 180 s of silence. How many consecutive updates must be missed?

A. 12
B. 6
C. 4
D. 3

Answer: B

Explanation: The silence limit is 180 s and updates come every 30 s, so 180 ÷ 30 = 6 updates must be missed.

### CN - MCQ - 8.2.21
Difficulty: Medium
Topic: When a router floods

When does a link-state router send a new advertisement to the others?

A. When a host asks for it
B. When its memory is full
C. Every time it forwards a packet
D. When one of its links changes

Answer: D

Explanation: A change in a link's state, such as failure or a new cost, is what must be reported. The router floods the new information so everyone updates their map.

### CN - MCQ - 8.2.22
Difficulty: Medium
Topic: Why BGP follows policy

Why does BGP not simply choose the shortest path?

A. Shortest paths are impossible to find
B. Business policy matters too
C. Routers cannot count hops
D. Every AS has the same cost

Answer: B

Explanation: Autonomous systems have contracts with customers, peers and providers, and want traffic to follow them. BGP therefore lets operators override path length with policy.

### CN - MCQ - 8.2.23
Difficulty: Easy
Topic: Why use dynamic routing

A link fails and traffic finds another path without anyone editing the routers. Which kind of routing made this possible?

A. Static routing
B. Dynamic routing
C. Broadcast routing
D. Manual routing

Answer: B

Explanation: Dynamic routing protocols let routers exchange information and recompute routes automatically after a change.

### CN - MCQ - 8.2.24
Difficulty: Medium
Topic: Why RIP suits small networks

Why does the RIP limit of 15 hops make it suitable only for small networks?

A. Longer paths are unreachable
B. Routers cannot store more routes
C. It cannot count above 100
D. It uses too many cables

Answer: A

Explanation: Any path longer than 15 hops counts as unreachable, so networks with long paths cannot be served.

### CN - MCQ - 8.2.25
Difficulty: Easy
Topic: Definition of an autonomous system

What is an autonomous system?

A. A network under one owner
B. A host with many addresses
C. A router that has no faults
D. A cable between countries

Answer: A

Explanation: An autonomous system is a group of networks and routers run by one organisation with one routing policy.

### CN - MCQ - 8.2.26
Difficulty: Easy
Topic: What count-to-infinity looks like

What is the symptom of count-to-infinity?

A. Packets arrive twice
B. A router's table becomes empty
C. A metric that keeps rising
D. Links change speed

Answer: C

Explanation: Routers keep trading an old route to a lost destination, each adding one to the metric, so the number creeps upward.

### CN - MCQ - 8.2.27
Difficulty: Easy
Topic: Route limit in RIP

A destination is 16 hops away by RIP. What does the protocol treat it as?

A. Unreachable
B. A route to a host
C. A route to be averaged
D. The best route

Answer: A

Explanation: RIP uses 16 to mean infinity, so a path of 16 hops is treated as unreachable. This limits the size of network RIP suits.

### CN - MCQ - 8.2.28
Difficulty: Easy
Topic: What a distance-vector router sends

What does a distance-vector router send to its neighbours?

A. Its distances
B. A list of its users
C. The full map of the network
D. A copy of each packet

Answer: A

Explanation: Each router tells its neighbours how far it believes each destination is. Neighbours add their own link cost and compare.

### CN - MCQ - 8.2.29
Difficulty: Medium
Topic: Cheapest of three paths

Three paths run from A to D: A–B–D costs 2 + 4, A–C–D costs 3 + 2, and A–E–D costs 1 + 6. Which is cheapest?

A. They all cost the same
B. A–B–D
C. A–C–D
D. A–E–D

Answer: C

Explanation: The totals are 6, 5 and 7, so A–C–D with a total of 5 is the cheapest.

### CN - MCQ - 8.2.30
Difficulty: Hard
Topic: Time to declare unreachable

After a failure, two routers keep raising a route's metric by 1 at each update exchange, starting from 2, until it reaches 16, which means unreachable. Exchanges happen every 30 s. How long does this take?

A. 3.5 minutes
B. 15 minutes
C. 7 minutes
D. 8 minutes

Answer: C

Explanation: The metric climbs from 2 to 16, which is 14 exchanges. At 30 s each that is 14 × 30 = 420 s, or 7 minutes.
