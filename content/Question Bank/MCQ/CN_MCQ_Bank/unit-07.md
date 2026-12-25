# Unit 7: IP Addressing, Subnetting & NAT

## Set 1

### CN - MCQ - 7.1.1
Difficulty: Easy
Topic: Recognising a private address

Which of these addresses is a private address?

A. 172.32.0.1
B. 11.1.1.1
C. 192.169.1.1
D. 172.16.5.9

Answer: D

Explanation: The private ranges include 172.16.0.0 to 172.31.255.255, and 172.16.5.9 lies inside it. The other addresses fall outside every private range.

### CN - MCQ - 7.1.2
Difficulty: Easy
Topic: Sending to another network

A host has the address 192.168.1.10 with the mask 255.255.255.0 and sends a packet to 192.168.2.5. Where does it send the packet?

A. To the DHCP server
B. To its default router
C. Directly to 192.168.2.5
D. To every host on its network

Answer: B

Explanation: The mask shows that 192.168.2.5 is on a different network. A host hands such packets to its default router instead of sending them directly.

### CN - MCQ - 7.1.3
Difficulty: Medium
Topic: Summarising four networks

The networks 10.0.0.0/24, 10.0.1.0/24, 10.0.2.0/24 and 10.0.3.0/24 are joined into one route. Which prefix covers exactly these four?

A. 10.0.0.0/22
B. 10.0.0.0/23
C. 10.0.0.0/24
D. 10.0.0.0/21

Answer: A

Explanation: Four /24 blocks make 1,024 addresses, which is a /22. Because 10.0.0.0 is a multiple of that size, the block starts cleanly at 10.0.0.0.

### CN - MCQ - 7.1.4
Difficulty: Hard
Topic: Allocating with VLSM

The network 192.168.1.0/24 is split with VLSM for LANs of 100, 50 and 20 hosts, allocating the largest first. Which block does the 50-host LAN get?

A. 192.168.1.128/26
B. 192.168.1.64/26
C. 192.168.1.0/25
D. 192.168.1.192/27

Answer: A

Explanation: The 100-host LAN needs a /25 and takes 192.168.1.0 to .127. The 50-host LAN needs a /26, which holds 62 hosts, and the next free /26 starts at 192.168.1.128.

### CN - MCQ - 7.1.5
Difficulty: Hard
Topic: Third subnet of four

The network 192.168.10.0/24 is divided into four equal subnets. What is the network address of the third subnet?

A. 192.168.10.96
B. 192.168.10.64
C. 192.168.10.128
D. 192.168.10.192

Answer: C

Explanation: Four equal subnets need 2 extra bits, giving /26 blocks of 64 addresses. They start at .0, .64, .128 and .192, so the third begins at 192.168.10.128.

### CN - MCQ - 7.1.6
Difficulty: Medium
Topic: Why inbound traffic fails

A web server runs on a PC behind a home NAT router. Why can a visitor from outside not reach it, with no extra setup?

A. Private hosts cannot run servers
B. No mapping exists yet
C. The router blocks every address
D. The PC has no MAC address

Answer: B

Explanation: NAT creates its translation entries when an inside host starts a connection. An outside packet arriving first matches no entry and is dropped.

### CN - MCQ - 7.1.7
Difficulty: Easy
Topic: Purpose of a DHCP lease

What does a DHCP lease do?

A. Lends an address for a while
B. Sets the host's MAC address
C. Gives the host a permanent address
D. Chooses the host's default route

Answer: A

Explanation: A DHCP server hands out an address for a fixed period. The host must renew it before the time runs out or give it back.

### CN - MCQ - 7.1.8
Difficulty: Medium
Topic: Finding the router's MAC address

A host knows its router's IP address but not its MAC address. What does it send to find it?

A. A request to the Internet
B. A ping to every address
C. A DHCP offer to the router
D. An ARP request broadcast

Answer: D

Explanation: ARP asks the whole link which device owns an IP address. The owner replies with its MAC address.

### CN - MCQ - 7.1.9
Difficulty: Easy
Topic: How PAT separates hosts

Many inside hosts share one public address through PAT. What does the router use to tell their connections apart?

A. Their TTL values
B. Their cable colours
C. Their MAC addresses
D. Port numbers

Answer: D

Explanation: PAT gives each inside connection its own public port number. A reply arriving at that port is mapped back to the right inside host.

### CN - MCQ - 7.1.10
Difficulty: Medium
Topic: Usable hosts in a /26

How many usable host addresses does a /26 network have?

A. 126
B. 64
C. 62
D. 30

Answer: C

Explanation: A /26 leaves 6 host bits, which give 2^6 = 64 addresses. Two are reserved, the network address and the broadcast address, so 62 are usable.

## Set 2

### CN - MCQ - 7.2.1
Difficulty: Easy
Topic: Peer-to-peer behind NAT

Why do two computers behind different NATs find it hard to connect directly?

A. Neither can start inbound
B. Private addresses are too long
C. NAT removes the packet headers
D. Both lack a MAC address

Answer: A

Explanation: Each NAT only creates mappings for connections started from inside. A packet from the other side matches no mapping and is dropped.

### CN - MCQ - 7.2.2
Difficulty: Medium
Topic: ARP for a remote host

Host A wants to reach 192.168.1.50, which is on another network. Whose MAC address does A look up with ARP?

A. The DHCP server's
B. The nearest switch's
C. The default router's
D. The destination host's

Answer: C

Explanation: A frame can only be delivered on the local link, so A sends it to the router. A therefore needs the router's MAC address, not the faraway host's.

### CN - MCQ - 7.2.3
Difficulty: Hard
Topic: Covering three networks

The networks 192.168.8.0/24, 192.168.9.0/24 and 192.168.10.0/24 must be covered by one prefix that includes no other networks than necessary. Which prefix is it?

A. 192.168.8.0/22
B. 192.168.8.0/24
C. 192.168.8.0/23
D. 192.168.8.0/21

Answer: A

Explanation: Three /24s need room for four, so a /22 is the smallest block that holds them. It starts at 192.168.8.0 and also covers the unused 192.168.11.0.

### CN - MCQ - 7.2.4
Difficulty: Easy
Topic: First DHCP message

Which message does a new client broadcast first to find a DHCP server?

A. Offer
B. Acknowledge
C. Discover
D. Request

Answer: C

Explanation: The client has no address and no server information, so it broadcasts a Discover message. Servers answer with an Offer.

### CN - MCQ - 7.2.5
Difficulty: Easy
Topic: Benefit of VLSM

What is the main benefit of VLSM over equal-sized subnets?

A. Addresses become private
B. Subnets are sized to need
C. Routers need no tables
D. Every subnet is the same size

Answer: B

Explanation: With VLSM, a LAN of 20 hosts gets a small block and a LAN of 100 gets a larger one. This wastes far fewer addresses.

### CN - MCQ - 7.2.6
Difficulty: Easy
Topic: Subnets from borrowed bits

A network borrows 2 host bits to make subnets. How many subnets does this create?

A. 3
B. 8
C. 2
D. 4

Answer: D

Explanation: Two borrowed bits can take 2^2 = 4 different values, so there are 4 subnets.

### CN - MCQ - 7.2.7
Difficulty: Hard
Topic: Connections a PAT router can track

A PAT router has 2 public addresses, each with about 60,000 usable ports. About how many simultaneous connections to one server address and port can it track?

A. 120,000
B. 60,000
C. 30,000
D. 2,000

Answer: A

Explanation: Each connection needs its own address and port pair. Two addresses × 60,000 ports gives about 120,000 connections.

### CN - MCQ - 7.2.8
Difficulty: Medium
Topic: Private range as a prefix

The private range 192.168.0.0 to 192.168.255.255 is written as which prefix?

A. 192.168.0.0/12
B. 192.168.0.0/8
C. 192.168.0.0/16
D. 192.168.0.0/24

Answer: C

Explanation: The first two numbers are fixed and the last two vary, which is 16 fixed bits, so the range is 192.168.0.0/16.

### CN - MCQ - 7.2.9
Difficulty: Medium
Topic: Hosts from five host bits

A subnet has 5 bits left for hosts. How many usable host addresses does it hold?

A. 62
B. 32
C. 30
D. 14

Answer: C

Explanation: Five host bits give 2^5 = 32 addresses. Subtracting the network and broadcast addresses leaves 30.

### CN - MCQ - 7.2.10
Difficulty: Hard
Topic: Broadcast address of a subnet

A host has the address 192.168.5.77/28. What is the broadcast address of its subnet?

A. 192.168.5.78
B. 192.168.5.64
C. 192.168.5.95
D. 192.168.5.79

Answer: D

Explanation: A /28 has blocks of 16 addresses, and 77 falls in the block from 64 to 79. The last address of the block, 192.168.5.79, is the broadcast address.

### CN - MCQ - 7.2.11
Difficulty: Medium
Topic: Prefix for 500 hosts

A subnet must hold at least 500 hosts. What is the longest prefix that works?

A. /22
B. /25
C. /24
D. /23

Answer: D

Explanation: Nine host bits give 512 addresses, or 510 usable, which fits 500. Nine host bits means a prefix of 32 − 9 = 23.

### CN - MCQ - 7.2.12
Difficulty: Hard
Topic: Address inside a payload

An application puts its own inside IP address in the data of its message, and the connection breaks across NAT. Why?

A. NAT leaves the payload address alone
B. Private addresses cannot be written down
C. NAT blocks messages with data
D. The payload is longer than the header

Answer: A

Explanation: NAT changes the addresses in the packet header, so the network sees the public address. The private address inside the data stays unchanged, and the other end tries to use it.

### CN - MCQ - 7.2.13
Difficulty: Medium
Topic: Frames sent to reach new neighbour

Host A has never talked to host B on the same LAN. Counting both ARP messages, how many frames are sent before B receives A's first data frame, including that data frame?

A. 3
B. 2
C. 1
D. 4

Answer: A

Explanation: A first broadcasts an ARP request, and B answers with an ARP reply. The data frame then follows, making 3 frames.

### CN - MCQ - 7.2.14
Difficulty: Easy
Topic: Why private addresses can repeat

Why can two companies use 10.0.0.0/8 inside their networks at the same time?

A. The Internet changes them hourly
B. Internet routers ignore them
C. Each company owns the whole range
D. Routers copy them across networks

Answer: B

Explanation: Private addresses are only meaningful inside one network. Internet routers do not forward them, so different networks can reuse them.

### CN - MCQ - 7.2.15
Difficulty: Medium
Topic: Pair joined into one /23

Which pair of /24 networks can be combined into a single /23?

A. 10.0.4.0 and 10.0.6.0
B. 10.0.3.0 and 10.0.5.0
C. 10.0.5.0 and 10.0.6.0
D. 10.0.4.0 and 10.0.5.0

Answer: D

Explanation: A /23 covers two neighbouring /24s and starts at an even third number. 10.0.4.0 and 10.0.5.0 are neighbours starting at 4, which is even.

### CN - MCQ - 7.2.16
Difficulty: Easy
Topic: /24 networks inside a /16

How many /24 networks fit inside one /16 network?

A. 16
B. 128
C. 256
D. 512

Answer: C

Explanation: A /16 has 8 more host bits than a /24 needs to keep, so it holds 2^8 = 256 networks of /24 size.

### CN - MCQ - 7.2.17
Difficulty: Easy
Topic: Local or remote decision

A host 10.1.5.20 with mask 255.255.255.0 sends to 10.1.6.20. Is the destination on the same network?

A. No, a different network
B. Yes, they share a network
C. It cannot be decided
D. Yes, but through a router

Answer: A

Explanation: The first three numbers are the network part. 10.1.5 and 10.1.6 differ, so the destination is on a different network.

### CN - MCQ - 7.2.18
Difficulty: Medium
Topic: Why allocate the largest first

Why is the largest subnet allocated first when using VLSM?

A. Blocks stay aligned without gaps
B. Routers read large prefixes first
C. Small blocks need more routers
D. Large blocks run faster

Answer: A

Explanation: Each block must start on a multiple of its own size. Placing the largest first keeps the later, smaller blocks aligned with no wasted space between them.

### CN - MCQ - 7.2.19
Difficulty: Easy
Topic: What ARP finds

What does ARP find out?

A. The mask of a subnet
B. The owner's MAC address
C. The public port of a connection
D. The route to a distant network

Answer: B

Explanation: ARP maps an IP address on the local link to the MAC address of the device that owns it.

### CN - MCQ - 7.2.20
Difficulty: Hard
Topic: When a client asks any server

A DHCP client tries to renew with its own server at half of the lease time, and asks any server at 87.5 per cent of it. For an 8-hour lease, after how many hours does it ask any server?

A. 8
B. 7
C. 6
D. 4

Answer: B

Explanation: The second step is at 87.5 per cent of the lease. That is 0.875 × 8 = 7 hours.

### CN - MCQ - 7.2.21
Difficulty: Easy
Topic: Address seen by a website

A laptop has the address 192.168.1.20, yet a website sees a different address. Why?

A. The laptop has two addresses
B. The website guesses a new address
C. The cable changes the address
D. NAT gave it a public address

Answer: D

Explanation: The home router translates the private source address into its own public address on the way out, so websites never see the private one.

### CN - MCQ - 7.2.22
Difficulty: Hard
Topic: Addresses saved by VLSM

Three LANs of 100, 50 and 20 hosts each get a /24 (256 addresses) in one plan. In another plan, VLSM gives them a /25, a /26 and a /27. How many addresses does VLSM save?

A. 768
B. 598
C. 544
D. 224

Answer: C

Explanation: The first plan uses 3 × 256 = 768 addresses. VLSM uses 128 + 64 + 32 = 224. The saving is 768 − 224 = 544.

### CN - MCQ - 7.2.23
Difficulty: Medium
Topic: Lease not renewed

A DHCP lease expires and the client has not renewed it. What must the client do?

A. Pick a new address itself
B. Keep the address and hide it
C. Ask the router for a lease
D. Stop using the address

Answer: D

Explanation: The lease is permission to use the address for a limited time. When it ends, the client must stop using it and ask for a new one.

### CN - MCQ - 7.2.24
Difficulty: Medium
Topic: Why PAT runs out

Why can a PAT router run out of capacity while it still has its one public address?

A. The address is used up after one packet
B. It uses up its available port numbers
C. MAC addresses are limited
D. Private hosts hold their addresses forever

Answer: B

Explanation: Each active connection needs its own public port, and only about 65,000 port numbers exist per address. Too many connections to one server use them all.

### CN - MCQ - 7.2.25
Difficulty: Medium
Topic: Role of a helper outside NAT

What does a NAT traversal helper outside the NAT provide?

A. Its public address and port
B. A new private range
C. A copy of the router's table
D. A faster link to the Internet

Answer: A

Explanation: A host behind NAT cannot see its own public address and port. A helper outside reports them so the host can tell its peer.

### CN - MCQ - 7.2.26
Difficulty: Medium
Topic: Finding the network address

A host has the address 172.16.5.130 and the mask 255.255.255.0. What is its network address?

A. 172.16.5.130
B. 172.16.5.0
C. 172.16.0.0
D. 172.16.5.255

Answer: B

Explanation: Combining the address with the mask bit by bit keeps the network part and zeros the host part. The last number becomes 0.

### CN - MCQ - 7.2.27
Difficulty: Easy
Topic: What a mask tells a host

What does a subnet mask tell a host?

A. Which port a program uses
B. Which bits name the network
C. How fast the link is
D. Where the nearest router lives

Answer: B

Explanation: The mask has 1s over the network part of an address and 0s over the host part. It lets the host compare networks.

### CN - MCQ - 7.2.28
Difficulty: Easy
Topic: Source address through NAT

What does NAT do to the source address of a packet leaving the inside network?

A. Deletes it from the packet
B. Doubles the packet size
C. Swaps in a public address
D. Copies it to the destination

Answer: C

Explanation: The NAT router writes its own public address in place of the private source address and remembers the mapping to undo it for the reply.

### CN - MCQ - 7.2.29
Difficulty: Easy
Topic: Why ARP uses broadcast

Why is an ARP request broadcast?

A. It is meant for the router alone
B. The owner is not known
C. Broadcasts are faster than unicast
D. Replies are sent to everyone

Answer: B

Explanation: The sender knows an IP address but not the MAC of its owner, so it asks every device on the link. Only the owner replies.

### CN - MCQ - 7.2.30
Difficulty: Medium
Topic: Two hosts using the same port

Two inside hosts both use source port 5000 to reach the same server through PAT. How does the router keep them apart?

A. It gives each a different MAC address
B. It delays one of them
C. It drops the second host's packets
D. Each gets its own public port

Answer: D

Explanation: PAT rewrites the source port as well as the address. Each connection gets a unique public port, so each reply can be mapped to one host.
