# Unit 6: Network Layer & IP

## Set 1

### CN - MCQ - 6.1.1
Difficulty: Medium
Topic: Why datagram routers keep little state

Why does a router in a datagram network need no record of each conversation?

A. Paths are reserved before any data flows
B. Connections are tracked by the end hosts' clocks
C. Routers copy every packet to all ports
D. Every packet names its destination

Answer: D

Explanation: Each datagram carries the full destination address, so the router can forward it using its table alone. Nothing about earlier packets is needed.

### CN - MCQ - 6.1.2
Difficulty: Medium
Topic: Remaining lifetime of a packet

A packet leaves the source with a TTL of 64 and passes through 5 routers. What is its TTL when it reaches the destination?

A. 58
B. 59
C. 63
D. 64

Answer: B

Explanation: Each router lowers the TTL by one. Five routers lower it by 5, so 64 − 5 = 59.

### CN - MCQ - 6.1.3
Difficulty: Hard
Topic: Offset of the last fragment

A datagram has a 20-byte header and 3,000 bytes of data. It crosses a link with an MTU of 1,500 bytes, and each fragment has a 20-byte header and carries a multiple of 8 data bytes. What is the fragment offset field of the last fragment?

A. 2,960
B. 1,480
C. 370
D. 185

Answer: C

Explanation: Each fragment carries up to 1,480 data bytes, so the data splits as 1,480, 1,480 and 40. The last fragment starts at byte 2,960, and the offset is counted in 8-byte units, so 2,960 ÷ 8 = 370.

### CN - MCQ - 6.1.4
Difficulty: Medium
Topic: Routing versus forwarding

What is the difference between routing and forwarding?

A. Routing builds the table; forwarding uses it
B. Routing uses addresses; forwarding uses ports
C. Routing is done by hosts; forwarding by routers
D. Routing moves packets; forwarding builds tables

Answer: A

Explanation: Routing is the network-wide process that decides which paths to use and fills the tables. Forwarding is the quick per-packet step of looking up the table and sending the packet on.

### CN - MCQ - 6.1.5
Difficulty: Easy
Topic: Part that moves packets inside

Inside a router, which part moves a packet from an input port to the chosen output port?

A. The routing processor
B. The output queue
C. The switching fabric
D. The cable connector

Answer: C

Explanation: The switching fabric connects input ports to output ports. Once the lookup has chosen an output port, the fabric carries the packet there.

### CN - MCQ - 6.1.6
Difficulty: Medium
Topic: Reaching an IPv4-only server

A network has only IPv6 hosts, but they must reach a server that supports only IPv4. Which technique helps?

A. Translating between the two
B. Giving hosts class B addresses
C. Splitting packets at every router
D. Using larger MTUs on all links

Answer: A

Explanation: A translator at the edge rewrites packets between the two address formats, so the two kinds of host can talk without either being changed.

### CN - MCQ - 6.1.7
Difficulty: Easy
Topic: Job beyond a single link

Which job does the network layer do that the link layer cannot?

A. Turn bits into electrical signals
B. Detect and correct bit errors on a single link
C. Share one cable fairly among stations
D. Move packets across several networks

Answer: D

Explanation: The link layer works on one link between neighbours. The network layer carries a packet from the source network through intermediate networks to the destination.

### CN - MCQ - 6.1.8
Difficulty: Easy
Topic: Work of the control plane

Which job is done by the control plane of a router?

A. Moving each packet out of the right port
B. Computing the routes for the tables
C. Storing packets while a link is busy
D. Checking each packet's header for errors

Answer: B

Explanation: The control plane works out routes and fills the tables. The data plane then uses those tables to forward packets.

### CN - MCQ - 6.1.9
Difficulty: Hard
Topic: Next best route after a failure

A router has routes 10.0.0.0/8 via link A, 10.1.0.0/16 via link B, 10.1.2.0/24 via link C and 0.0.0.0/0 via link D. Link C fails and its route is withdrawn. Which link now carries a packet for 10.1.2.77?

A. Link B
B. Link C
C. Link A
D. Link D

Answer: A

Explanation: With the /24 route gone, the longest remaining prefix that contains 10.1.2.77 is 10.1.0.0/16. The router therefore uses link B.

### CN - MCQ - 6.1.10
Difficulty: Easy
Topic: Class C address

In the classful era, which of these IPv4 addresses belongs to a class C network?

A. 10.1.1.1
B. 130.5.5.5
C. 200.1.1.1
D. 230.1.1.1

Answer: C

Explanation: Class C addresses have a first number from 192 to 223, and 200 falls in that range. The others begin in class A, class B and the multicast range.

## Set 2

### CN - MCQ - 6.2.1
Difficulty: Medium
Topic: Why addresses are grouped

Why are addresses grouped by network instead of every router listing each host?

A. Links would carry fewer packets
B. Hosts cannot be told apart otherwise
C. Headers would become too long
D. One entry can cover many hosts

Answer: D

Explanation: Addresses sharing a network part let a router keep a single table entry for the whole network. This keeps tables small even for billions of hosts.

### CN - MCQ - 6.2.2
Difficulty: Hard
Topic: Shortest form of an IPv6 address

What is the shortest valid way to write 2001:0db8:0000:0042:0000:0000:0000:0001?

A. 2001:db8::42::1
B. 2001:db8:0:42::1
C. 2001:0db8:0:42::0001
D. 2001:db8:0:42:0:0:0:1

Answer: B

Explanation: Leading zeros in each group can be dropped. The longest run of all-zero groups, here the three before the last group, is replaced by a double colon, but only once.

### CN - MCQ - 6.2.3
Difficulty: Medium
Topic: When the route processor stops

A router's route-computing software crashes, yet packets keep flowing for a while. Why?

A. Packets carry their own routes
B. Cables hold packets until it restarts
C. Hosts take over the forwarding
D. It keeps using installed entries

Answer: D

Explanation: The data plane runs from the forwarding entries already installed. It continues to forward by them until they become wrong or are removed.

### CN - MCQ - 6.2.4
Difficulty: Medium
Topic: Router meets a too-large DF packet

A router receives a packet with the Don't Fragment flag set that is too big for the next link. What does it do?

A. Forwards it on a cable that fits
B. Fragments it anyway
C. Drops it and sends ICMP back
D. Holds it until the link grows

Answer: C

Explanation: Because the packet may not be split, the router discards it. It sends an ICMP message back to the source that includes the size the link can carry.

### CN - MCQ - 6.2.5
Difficulty: Easy
Topic: Why a big datagram needs splitting

Why cannot a link with an MTU of 1,500 bytes carry a 4,000-byte datagram in one piece?

A. The header would be missing
B. The link is too slow for it
C. The link cannot carry addresses that long
D. It exceeds the link's limit

Answer: D

Explanation: The MTU is the largest packet a link can carry. A datagram larger than that must be split into fragments or sent smaller to begin with.

### CN - MCQ - 6.2.6
Difficulty: Easy
Topic: Job of the TTL field

What is the purpose of the TTL field in an IPv4 header?

A. To give the packet's priority
B. To name the sender's program
C. To stop endless looping
D. To say how many fragments exist

Answer: C

Explanation: Every router lowers the TTL by one and discards the packet when it reaches zero. A packet caught in a routing loop therefore cannot last for ever.

### CN - MCQ - 6.2.7
Difficulty: Easy
Topic: Datagram packets of one conversation

In a datagram network, what can happen to two packets sent one after the other between the same hosts?

A. They must follow the same circuit
B. They carry no addresses
C. They are delivered as one packet
D. They may take different paths

Answer: D

Explanation: Each datagram is forwarded on its own using tables that can change, so consecutive packets may take different paths and arrive out of order.

### CN - MCQ - 6.2.8
Difficulty: Easy
Topic: Reason for larger IPv6 addresses

IPv6 uses 128-bit addresses instead of 32. What problem does this mainly solve?

A. IPv4 address shortage
B. Slow table lookups
C. Links with small MTUs
D. Packets arriving out of order

Answer: A

Explanation: A 32-bit address space has fewer than 4.3 billion addresses, which are used up. A 128-bit space is vastly larger.

### CN - MCQ - 6.2.9
Difficulty: Easy
Topic: Table that picks the next hop

A router must choose the next hop for an arriving packet. What does it consult?

A. The packet's checksum field
B. The link's colour code
C. The sender's route record
D. Its forwarding table

Answer: D

Explanation: The forwarding table maps destination prefixes to the next hop and output port, so each packet is sent on by a simple lookup.

### CN - MCQ - 6.2.10
Difficulty: Medium
Topic: Hosts in a class C network

A class C network uses 8 bits for the host part. How many usable host addresses does it have?

A. 126
B. 254
C. 255
D. 256

Answer: B

Explanation: Eight host bits give 2^8 = 256 addresses. Two are reserved, one for the network itself and one for broadcast, leaving 254.

### CN - MCQ - 6.2.11
Difficulty: Hard
Topic: Classful waste for 2,000 hosts

A company needs addresses for 2,000 hosts under classful addressing. Which network class does it receive, and roughly how many usable addresses stay unused?

A. Class B, about 63,500 unused
B. Class B, about 2,000 unused
C. Class A, about 16 million unused
D. Class C, none unused

Answer: A

Explanation: A class C network holds only 254 hosts, which is too small. A class B network holds 65,534 usable addresses, so about 65,534 − 2,000 = 63,534 are left unused.

### CN - MCQ - 6.2.12
Difficulty: Medium
Topic: Why longer prefixes win

Why does a router prefer the longest matching prefix?

A. It is the most specific
B. It uses the fastest link
C. It is the oldest route
D. It has the smallest address

Answer: A

Explanation: A longer prefix describes a smaller group of destinations, so it carries more precise knowledge about where the packet should go.

### CN - MCQ - 6.2.13
Difficulty: Hard
Topic: Where a short-lived packet dies

A packet is sent with a TTL of 3 across a path of 5 routers to the destination. Where does it stop, and what happens?

A. At router 3, which passes it on silently
B. At router 5, which reports back to the source
C. At the destination, which ignores it
D. At router 3, which reports back

Answer: D

Explanation: Routers 1, 2 and 3 lower the TTL from 3 to 2, to 1 and then to 0. The third router discards the packet and sends an error message back to the source.

### CN - MCQ - 6.2.14
Difficulty: Medium
Topic: Why forwarding is much faster

Why can a router forward a packet in nanoseconds, while building the routes takes seconds?

A. Packets are smaller than routes
B. Forwarding is a local lookup
C. Routes are copied from hosts
D. Forwarding ignores the destination

Answer: B

Explanation: Forwarding only looks up an entry that already exists in the router's own table. Routing needs information from other routers and takes time to settle.

### CN - MCQ - 6.2.15
Difficulty: Easy
Topic: Class B first-number range

In the classful era, which first-number range identifies a class B address?

A. 224 to 239
B. 192 to 223
C. 128 to 191
D. 1 to 126

Answer: C

Explanation: Class B addresses begin with a number from 128 to 191. Class A starts lower, class C higher, and 224 to 239 is multicast.

### CN - MCQ - 6.2.16
Difficulty: Medium
Topic: Who fragments in IPv6

Which device may fragment an IPv6 packet that is too big for a link?

A. The destination host
B. The source host
C. Any router on the path
D. The next router on the path

Answer: B

Explanation: IPv6 routers do not fragment. A packet that is too big is dropped, and the source must send smaller packets or fragment them itself.

### CN - MCQ - 6.2.17
Difficulty: Easy
Topic: What a virtual-circuit packet carries

In a virtual-circuit network, what do packets carry instead of the full destination address?

A. A short circuit number
B. The sender's clock reading
C. The width of the link
D. A copy of the route table

Answer: A

Explanation: Once the circuit is set up, each packet carries a short number that each router maps to the next hop. This is quicker than a full address lookup.

### CN - MCQ - 6.2.18
Difficulty: Hard
Topic: Output buffer fill time

Four input ports each receive 1 Gbps, all for one output port that sends at 1 Gbps. The output buffer is empty and holds 6 Gbit. How long until it is full?

A. 1.5 s
B. 2 s
C. 3 s
D. 6 s

Answer: B

Explanation: Traffic arrives at 4 Gbps and leaves at 1 Gbps, so the queue grows by 3 Gbps. A 6 Gbit buffer fills in 6 ÷ 3 = 2 s.

### CN - MCQ - 6.2.19
Difficulty: Easy
Topic: Header flag against fragmenting

Which IPv4 header setting tells routers to drop a packet rather than fragment it?

A. Don't Fragment flag set
B. Header length set to five
C. Time to live set to one
D. Fragment offset set to zero

Answer: A

Explanation: A packet with the Don't Fragment flag set must not be split. A router that cannot forward it whole drops it and reports the problem.

### CN - MCQ - 6.2.20
Difficulty: Hard
Topic: ICMP count in path MTU search

A source sends 1,500-byte packets with Don't Fragment set along a path whose links have MTUs of 1,500, 1,400 and 1,300 bytes in order. How many ICMP size messages does it receive before a packet gets through?

A. 4
B. 3
C. 2
D. 1

Answer: C

Explanation: The 1,500-byte packet is dropped at the 1,400-byte link, giving the first message. The source resends 1,400 bytes, which is dropped at the 1,300-byte link, giving the second. The 1,300-byte packet then arrives.

### CN - MCQ - 6.2.21
Difficulty: Easy
Topic: Storing packets at busy port

Packets arrive at an output port faster than its link can send them. Where do they wait?

A. On the cable
B. In the switching fabric
C. In the output queue
D. In the sender's memory

Answer: C

Explanation: A link sends one packet at a time. Extra packets wait in the buffer in front of the output port, which is the output queue.

### CN - MCQ - 6.2.22
Difficulty: Medium
Topic: Where routers lose packets

Where can a router lose a packet when it is overloaded?

A. When the header has options
B. When a queue is full
C. When the link is idle
D. When the address is long

Answer: B

Explanation: Queues have limited space. When packets arrive faster than they leave and the queue is full, new arrivals are dropped.

### CN - MCQ - 6.2.23
Difficulty: Medium
Topic: Two prefixes both match

A router has 192.168.0.0/16 via X and 192.168.1.0/24 via Y. A packet is for 192.168.1.9. Which entry is used?

A. 192.168.1.0/24 via Y
B. Both, one after the other
C. 192.168.0.0/16 via X
D. Neither, because they conflict

Answer: A

Explanation: Both entries contain the address, and the router picks the one with the longer prefix. The /24 is more specific than the /16.

### CN - MCQ - 6.2.24
Difficulty: Easy
Topic: Meaning of best effort

What does it mean that the Internet's network layer is best effort?

A. It reserves capacity for each packet
B. It tries but promises nothing
C. It delivers every packet in order
D. It repeats every packet until acknowledged

Answer: B

Explanation: A best-effort network does its honest attempt to deliver each packet. Packets can be lost, delayed or reordered, and any guarantee has to come from the hosts.

### CN - MCQ - 6.2.25
Difficulty: Medium
Topic: Fragments on one link

A datagram with a 20-byte header and 3,980 bytes of data meets a link with an MTU of 1,500 bytes. Each fragment has a 20-byte header and carries a multiple of 8 data bytes. How many fragments are made?

A. 2
B. 3
C. 4
D. 5

Answer: B

Explanation: Each fragment carries up to 1,480 data bytes. Two fragments hold 2,960, which is not enough for 3,980, so three are needed.

### CN - MCQ - 6.2.26
Difficulty: Hard
Topic: Fragments crossing two links

A 4,000-byte datagram with a 20-byte header crosses a link with MTU 1,500 and then a link with MTU 1,020. Fragments carry a multiple of 8 data bytes. How many fragments reach the destination?

A. 3
B. 4
C. 6
D. 7

Answer: C

Explanation: The first link makes fragments of 1,480, 1,480 and 1,020 data bytes. The second link carries 1,000 data bytes per fragment, so each of these is split again into 1,000 and the remainder, which gives 3 × 2 = 6 fragments.

### CN - MCQ - 6.2.27
Difficulty: Medium
Topic: Length from the IHL field

The IHL field of an IPv4 header holds 6, counted in 32-bit words. How long is the header in bytes?

A. 6
B. 20
C. 24
D. 48

Answer: C

Explanation: Each word is 4 bytes, so 6 words are 6 × 4 = 24 bytes. That is 4 bytes more than the basic header, which carries options.

### CN - MCQ - 6.2.28
Difficulty: Medium
Topic: Failure inside a virtual circuit

A router on an active virtual circuit fails. What happens to the circuits passing through it?

A. Packets are sent on without a number
B. They are moved to the nearest link
C. They continue by another path unnoticed
D. They break and must be set up again

Answer: D

Explanation: A virtual circuit depends on state stored in every router along its path. When one router loses that state, the circuit is gone and must be rebuilt.

### CN - MCQ - 6.2.29
Difficulty: Easy
Topic: Plane that forwards packets

Which plane of a router looks up the table for each arriving packet and forwards it?

A. The data plane
B. The control plane
C. The power plane
D. The signal plane

Answer: A

Explanation: The data plane performs the fast per-packet work of lookup and forwarding.

### CN - MCQ - 6.2.30
Difficulty: Easy
Topic: Packet matching only the default route

A packet's destination matches no table entry except 0.0.0.0/0. What does the router do?

A. Uses the default route
B. Returns it to the sender
C. Broadcasts it
D. Drops it at once

Answer: A

Explanation: The entry 0.0.0.0/0 matches every address. A router uses it when nothing more specific applies.
