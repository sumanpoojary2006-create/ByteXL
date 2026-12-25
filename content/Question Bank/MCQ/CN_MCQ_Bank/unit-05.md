# Unit 5: Ethernet, MAC & Wireless Networks

## Set 1

### CN - MCQ - 5.1.1
Difficulty: Medium
Topic: Two persistent senders waiting

Two stations using 1-persistent CSMA both want to send while the channel is busy. What happens when it becomes idle?

A. They take turns by listening again
B. The first one waits a random time
C. Both transmit at once and collide
D. Neither sends until told to

Answer: C

Explanation: A 1-persistent station keeps listening and sends the moment the channel is idle. Two waiting stations therefore start together and collide.

### CN - MCQ - 5.1.2
Difficulty: Hard
Topic: Shortest frame for collision detection

A shared network runs at 10 Mbps and its longest round-trip propagation time is 25.6 µs. For a sender to always detect a collision, what is the shortest frame it may send?

A. 1,024 bits
B. 512 bits
C. 256 bits
D. 128 bits

Answer: C

Explanation: The sender must still be transmitting when a collision signal returns, so the frame time must be at least the round trip. At 10 Mbps, 25.6 µs carries 10,000,000 × 0.0000256 = 256 bits.

### CN - MCQ - 5.1.3
Difficulty: Easy
Topic: First fields of an Ethernet frame

Which two addresses appear at the start of an Ethernet frame?

A. Source and destination IP addresses
B. Destination MAC and destination port
C. Source MAC and source port
D. Destination MAC, then source MAC

Answer: D

Explanation: The Ethernet header begins with the destination and source MAC addresses, which identify devices on the local link.

### CN - MCQ - 5.1.4
Difficulty: Medium
Topic: Vulnerable period in pure ALOHA

In pure ALOHA a frame takes 4 ms to send. For how long must no other station start transmitting for this frame to get through safely?

A. 16 ms
B. 8 ms
C. 4 ms
D. 2 ms

Answer: B

Explanation: Another frame that starts up to 4 ms before this one, or up to 4 ms after it begins, overlaps it. The vulnerable period is 2 × 4 = 8 ms.

### CN - MCQ - 5.1.5
Difficulty: Medium
Topic: Broadcast inside a VLAN

A switch has ports in VLAN 10 and VLAN 20. A host in VLAN 10 sends a broadcast. Which hosts receive it?

A. Hosts in VLAN 10 on that switch
B. No host, because broadcasts are blocked
C. Hosts in VLAN 20
D. Hosts in both VLANs

Answer: A

Explanation: Each VLAN is its own broadcast domain, so a broadcast stays inside the VLAN where it began.

### CN - MCQ - 5.1.6
Difficulty: Easy
Topic: What the SSID names

In a Wi-Fi network, what does the SSID identify?

A. The speed of the access point
B. The password of the network
C. The address of the sending station
D. The name of the wireless network

Answer: D

Explanation: The SSID is the human-readable name that an access point advertises, so users can choose which wireless network to join.

### CN - MCQ - 5.1.7
Difficulty: Hard
Topic: Floods while a switch learns

A switch starts with an empty MAC table. Host A (port 1) sends to host B (port 2), then B replies to A, then A sends to host C (port 3). In how many of these three frames does the switch flood the frame out of all other ports?

A. 3
B. 2
C. 1
D. 0

Answer: B

Explanation: A to B is flooded because B is unknown, and the switch learns A. B to A goes to port 1 only, and the switch learns B. A to C is flooded because C is unknown, so there are 2 floods.

### CN - MCQ - 5.1.8
Difficulty: Medium
Topic: Danger of a switch loop

Why can a loop between switches bring a network down?

A. Cables overheat from the extra traffic
B. Frames are delivered to the wrong VLAN
C. Switches run out of space for their MAC tables
D. Broadcasts circle and multiply

Answer: D

Explanation: Frames have no hop counter at this level, so a broadcast keeps travelling around the loop and is copied at each switch. The copies multiply until they fill every link.

### CN - MCQ - 5.1.9
Difficulty: Easy
Topic: Switch versus hub

How does a switch handle an incoming frame differently from a hub?

A. Sends it out of the needed port
B. Repeats it out of every other port
C. Changes its destination address
D. Holds it until the sender repeats it

Answer: A

Explanation: A switch looks at the destination MAC address and sends the frame only to the port that leads to that device.

### CN - MCQ - 5.1.10
Difficulty: Easy
Topic: Stations that cannot hear each other

Stations A and C can both hear B but cannot hear each other, and both send to B at once. What is this problem called?

A. The hidden terminal problem
B. The exposed terminal problem
C. The broadcast storm problem
D. The roaming problem

Answer: A

Explanation: A and C are hidden from each other, so neither senses the other's transmission. Their frames collide at B.

## Set 2

### CN - MCQ - 5.2.1
Difficulty: Medium
Topic: Why slotted ALOHA does better

Why can slotted ALOHA reach twice the throughput of pure ALOHA?

A. Collisions need the same start slot
B. Stations listen before sending
C. Frames are cut into smaller pieces
D. A central station schedules each frame

Answer: A

Explanation: Stations may start only at slot boundaries, so two frames collide only if they begin in the same slot. The vulnerable period halves from two frame times to one.

### CN - MCQ - 5.2.2
Difficulty: Easy
Topic: How a switch learns

How does a switch learn which port a host is on?

A. From each frame's source MAC
B. By counting the cables used
C. From the destination of each frame
D. By asking each host to register

Answer: A

Explanation: When a frame arrives, the switch records its source MAC address against the port it came in on. Later frames to that address go straight to that port.

### CN - MCQ - 5.2.3
Difficulty: Medium
Topic: Purpose of the type field

Why does an Ethernet frame carry a type field?

A. It marks the frame as damaged
B. It gives the length of the preamble and header
C. It names the sender's network
D. It names the protocol in the payload

Answer: D

Explanation: The receiver needs to know which protocol should handle the payload. The type field names it, so one link can carry many protocols.

### CN - MCQ - 5.2.4
Difficulty: Easy
Topic: What spanning tree does

What does the Spanning Tree Protocol do for a network of switches with redundant links?

A. Copies frames onto every link
B. Adds new links to speed up traffic
C. Changes the MAC address of each switch
D. Blocks some links to remove loops

Answer: D

Explanation: STP chooses a loop-free set of links and blocks the rest. The blocked links stay ready to take over if an active one fails.

### CN - MCQ - 5.2.5
Difficulty: Medium
Topic: Faster shared Ethernet

A shared Ethernet keeps its minimum frame size while its speed rises tenfold. By what factor does the longest allowed collision-detection distance change?

A. One hundredth
B. One tenth
C. Unchanged
D. Ten times longer

Answer: B

Explanation: A minimum-size frame now lasts one tenth as long, and it must still outlast the round trip. The allowed round trip, and so the network length, shrinks to one tenth.

### CN - MCQ - 5.2.6
Difficulty: Medium
Topic: Duplex on Ethernet and Wi-Fi

Which statement correctly compares a switched Ethernet link with a Wi-Fi channel?

A. Ethernet sends both ways at once
B. Wi-Fi sends both ways at once
C. Both detect collisions while sending
D. Both give each station a private cable

Answer: A

Explanation: A switched Ethernet link has separate paths for each direction, so it is full duplex. Wi-Fi stations share one channel and take turns.

### CN - MCQ - 5.2.7
Difficulty: Hard
Topic: Choosing the root bridge

Three switches have these bridge IDs written as priority then MAC: S1 is 32768 and 00:0a, S2 is 4096 and 00:0c, and S3 is 4096 and 00:0b. The lowest ID becomes root, comparing priority first. Which is the root bridge?

A. S2
B. S1
C. S3
D. S1 and S2 share the role

Answer: C

Explanation: S2 and S3 tie on the lowest priority, 4096. The tie is broken by the lower MAC address, and 00:0b is lower than 00:0c, so S3 wins.

### CN - MCQ - 5.2.8
Difficulty: Medium
Topic: Many access points, one network

A campus has many access points sharing one network name so users can move between them. What is this arrangement called?

A. A collision domain
B. A trunk link
C. An extended service set
D. A single basic service set

Answer: C

Explanation: Several access points joined by a wired network and sharing a name form an extended service set. A station can roam from one access point to another within it.

### CN - MCQ - 5.2.9
Difficulty: Easy
Topic: Role of the Wi-Fi acknowledgement

Why does a Wi-Fi receiver send an acknowledgement for each frame?

A. To slow the sender down
B. To tell the access point its name
C. To reserve the channel for later
D. A sender cannot see collisions

Answer: D

Explanation: Without collision detection the sender has no way to know a frame arrived. An acknowledgement is its only evidence of success.

### CN - MCQ - 5.2.10
Difficulty: Medium
Topic: Waiting a random time when busy

A station finds the channel busy and waits a random time before sensing again instead of watching continuously. Which CSMA variant is this?

A. 1-persistent CSMA
B. p-persistent CSMA
C. Non-persistent CSMA
D. CSMA with collision detection

Answer: C

Explanation: A non-persistent station backs off for a random time when the channel is busy rather than waiting to pounce the moment it frees up. This reduces the chance of several stations colliding.

### CN - MCQ - 5.2.11
Difficulty: Hard
Topic: A slow station slows everyone

One Wi-Fi station with a weak signal sends at a very low rate, and everyone's throughput falls. Why?

A. The weak signal breaks the others' frames
B. The access point lowers its own power
C. The slow station holds a token
D. Its slow frames hog the air time

Answer: D

Explanation: All stations share the same channel time. A frame sent at a low rate takes much longer, so the channel is busy for most of the time and others get little.

### CN - MCQ - 5.2.12
Difficulty: Medium
Topic: Collision domains after hub swap

A hub connecting eight computers is replaced by an eight-port switch. What happens to the collision domains?

A. Collisions are moved to the switch's memory
B. All ports still share one domain
C. Each port becomes its own domain
D. Collision domains double

Answer: C

Explanation: A hub repeats signals to every port, so all computers share one collision domain. A switch buffers frames and sends them out one port at a time, so each port is separate.

### CN - MCQ - 5.2.13
Difficulty: Hard
Topic: Calls across a city

A carrier has 70 channels and uses a pattern of 7 cells, each with its own share of the channels, repeated across the city. The city has 49 cells. How many calls can be active at once?

A. 70
B. 343
C. 490
D. 3,430

Answer: C

Explanation: Seven cells share the 70 channels, so each cell has 70 ÷ 7 = 10 channels. Forty-nine cells each carrying 10 calls give 490 calls.

### CN - MCQ - 5.2.14
Difficulty: Easy
Topic: What a VLAN does

What does a VLAN do on a switch?

A. Joins two separate switches into one unit
B. Creates separate broadcast domains
C. Makes every port on the switch run faster
D. Encrypts every frame that is sent

Answer: B

Explanation: A VLAN groups ports into logical networks. Hosts in different VLANs do not see each other's broadcasts even on the same switch.

### CN - MCQ - 5.2.15
Difficulty: Easy
Topic: Why table entries expire

Why do MAC table entries in a switch expire after a time?

A. Hosts may move or disappear
B. Old frames fill the cable
C. MAC addresses change every day
D. Entries use up the ports

Answer: A

Explanation: A host may be unplugged or moved without telling the switch. Expiring old entries stops the switch from sending frames to a port where the host no longer is.

### CN - MCQ - 5.2.16
Difficulty: Easy
Topic: Meaning of carrier sensing

What does carrier sensing mean?

A. Checking a frame for damage on arrival
B. Counting stations on the cable
C. Measuring how strong the signal is
D. Listening before sending

Answer: D

Explanation: A station using carrier sensing first checks whether another transmission is under way, and sends only if the medium is idle.

### CN - MCQ - 5.2.17
Difficulty: Easy
Topic: Short data in an Ethernet frame

A host sends only 10 bytes of data in an Ethernet frame. What does the sender do?

A. Pads it to the minimum size
B. Sends the frame as a smaller one
C. Waits until more data arrives
D. Splits the data across two frames

Answer: A

Explanation: Ethernet needs frames of at least 64 bytes so collisions can be detected. The sender adds padding bytes to short data.

### CN - MCQ - 5.2.18
Difficulty: Medium
Topic: Range of the backoff choice

After a station's third collision, Ethernet picks a random wait of K slot times, with K from 0 up to 2^3 − 1. What is the largest K?

A. 8
B. 7
C. 4
D. 3

Answer: B

Explanation: After the n-th collision K is chosen from 0 to 2^n − 1. For n = 3 that is 0 to 7, so the largest K is 7.

### CN - MCQ - 5.2.19
Difficulty: Medium
Topic: Successful slots at best load

A slotted ALOHA channel is offered one frame per slot on average (G = 1), and throughput is S = G × e^(−G) with e^(−1) ≈ 0.37. About what fraction of slots carry a successful frame?

A. 63%
B. 37%
C. 100%
D. 18%

Answer: B

Explanation: Substituting G = 1 gives S = 1 × 0.37 = 0.37. About 37 per cent of slots carry a successful frame.

### CN - MCQ - 5.2.20
Difficulty: Easy
Topic: Why cells reuse frequencies

Why can the same frequencies be reused in cells that are not next to each other?

A. Frequencies are cheaper far from towns
B. Phones change frequency by themselves
C. Far cells barely interfere
D. Base stations take turns

Answer: C

Explanation: A radio signal weakens with distance, so cells far apart barely disturb each other. This lets one set of frequencies serve many cells.

### CN - MCQ - 5.2.21
Difficulty: Medium
Topic: A host moves to another port

A switch's table says host X is on port 3. X is moved to port 5 and sends a frame. What does the switch do?

A. Blocks port 5
B. Updates the entry to port 5
C. Ignores the frame
D. Keeps port 3 and adds port 5

Answer: B

Explanation: The switch learns from every source address it sees. The new frame arrives on port 5, so the entry for X is changed to port 5.

### CN - MCQ - 5.2.22
Difficulty: Hard
Topic: Counting collision domains

A switch has 4 ports. Ports 1 to 3 each connect one host, and port 4 connects to a hub with 3 hosts. How many collision domains are there?

A. 1
B. 2
C. 4
D. 7

Answer: C

Explanation: Each switch port is a separate collision domain. Ports 1, 2 and 3 give three, and port 4 with the hub and its hosts forms one more, which is 4 in total.

### CN - MCQ - 5.2.23
Difficulty: Medium
Topic: Why wireless cannot hear collisions

Why can a wireless station not detect a collision while it is sending?

A. Its own signal drowns out others
B. Collisions leave no trace in radio
C. Receivers are switched off while sending
D. Radio signals do not collide

Answer: A

Explanation: A sender's own signal is far stronger at its antenna than anything arriving from elsewhere. It cannot hear another transmission over its own.

### CN - MCQ - 5.2.24
Difficulty: Medium
Topic: Telling VLANs apart on a trunk

A trunk link between two switches carries frames of VLANs 10 and 20. How does the receiving switch know which VLAN a frame belongs to?

A. Each VLAN uses its own cable colour
B. The frame's size reveals it
C. The receiver guesses from the MAC address
D. A tag in the frame header names the VLAN

Answer: D

Explanation: On a trunk the sending switch inserts a VLAN tag into each frame. The receiving switch reads the tag to keep the VLANs separate.

### CN - MCQ - 5.2.25
Difficulty: Hard
Topic: RTS and CTS reservation

A and C cannot hear each other but both hear B. A sends a request-to-send to B and B answers with a clear-to-send. What does C do on hearing B's reply?

A. Moves to another channel
B. Replies with its own clear-to-send
C. Sends its own frame to B at once
D. Waits for the announced time

Answer: D

Explanation: B's clear-to-send tells every station in its range how long the channel is reserved. C hears it, waits that long, and so does not disturb A.

### CN - MCQ - 5.2.26
Difficulty: Easy
Topic: Why shared media need rules

Many computers share one cable. Why is a multiple-access method needed?

A. The cable cannot carry any signal otherwise
B. Frames sent together are garbled
C. Frames would be shorter without rules
D. Each computer needs its own address first

Answer: B

Explanation: On a shared medium, overlapping transmissions destroy each other. A multiple-access method coordinates who may send and when.

### CN - MCQ - 5.2.27
Difficulty: Easy
Topic: Passing a token

Stations on a shared medium pass a token, and a station may send only while it holds the token. Which kind of method is this?

A. Controlled access
B. Random access
C. Carrier sensing
D. Collision detection

Answer: A

Explanation: Stations take turns by an agreed rule, so no two send at once. Methods where stations take turns are controlled access.

### CN - MCQ - 5.2.28
Difficulty: Easy
Topic: Meaning of a handoff

What is a handoff in a cellular network?

A. Raising the power of a phone's signal
B. Sending a call to voicemail when busy
C. Merging two calls into a single call
D. Switching a call to a new cell

Answer: D

Explanation: As a phone moves out of one cell and into another, the call is switched from the old base station to the new one without being dropped.

### CN - MCQ - 5.2.29
Difficulty: Hard
Topic: Chance of a repeat collision

Two stations have each just had their fourth collision and pick K independently from 0 to 15. What is the chance they pick the same K and collide again?

A. 1/2
B. 1/8
C. 1/16
D. 1/32

Answer: C

Explanation: Each station has 16 equally likely values. Whatever the first picks, the second matches it with probability 1/16.

### CN - MCQ - 5.2.30
Difficulty: Easy
Topic: What association does

A laptop associates with a Wi-Fi access point. What does association do?

A. Gives the laptop a new MAC address
B. Joins the laptop to that network
C. Copies the laptop's files to the access point
D. Turns the access point into a switch

Answer: B

Explanation: Association is the step in which a station registers with an access point, after which the access point carries its traffic.
