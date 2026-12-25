# Unit 1: Networking Fundamentals

## Set 1

### CN - MCQ - 1.1.1
Difficulty: Hard
Topic: Data in flight on a path

A path has a rate of 100 Mbps and a round-trip time of 40 ms. How much data is in flight when the sender keeps the path completely full?

A. 250,000 bytes
B. 500,000 bytes
C. 4,000,000 bytes
D. 32,000,000 bytes

Answer: B

Explanation: Data in flight = rate × round-trip time = 100,000,000 × 0.04 = 4,000,000 bits. Dividing by 8 gives 500,000 bytes.

### CN - MCQ - 1.1.2
Difficulty: Medium
Topic: Queue building under heavy load

A link can send 10 Mbps. For one second, packets arrive at 12 Mbps, and the router's buffer is large enough to hold the excess. What happens to the packets?

A. Every second packet is dropped at once
B. The link speeds up to match the arrivals
C. Packets are sent faster to keep up
D. A queue builds and the wait grows

Answer: D

Explanation: The link can send only 10 Mbps, so the extra 2 Mbps cannot go out at once. It piles up in the buffer, and each packet that arrives later waits behind more packets.

### CN - MCQ - 1.1.3
Difficulty: Easy
Topic: Network covering one building

A university connects the computers inside one building with cables that it owns. What type of network is this?

A. Local area network (LAN)
B. Personal area network (PAN)
C. Metropolitan area network (MAN)
D. Wide area network (WAN)

Answer: A

Explanation: A network that covers a single building or campus and is run by the organisation that owns the cables is a LAN.

### CN - MCQ - 1.1.4
Difficulty: Hard
Topic: Whole message versus packets

A 12,000-bit message crosses three links in a row, each at 1 Mbps. Ignore propagation and queuing. A device forwards a message or packet only after receiving all of it. How much sooner does the last bit arrive if the message is split into four 3,000-bit packets instead of sent whole?

A. 15 ms
B. 18 ms
C. 24 ms
D. 27 ms

Answer: B

Explanation: Sent whole, the message takes 12 ms on each of 3 links, which is 36 ms. A 3,000-bit packet takes 3 ms per link, so the first packet arrives after 9 ms and the other three follow 3 ms apart, giving 18 ms. The saving is 36 − 18 = 18 ms.

### CN - MCQ - 1.1.5
Difficulty: Easy
Topic: Internet as network of networks

Why is the Internet called a network of networks?

A. Its links stay within one country
B. Many separate networks join up
C. One company runs all of its links
D. It is built from a single big cable

Answer: B

Explanation: The Internet is made of thousands of independently run networks, such as ISPs, campuses and companies, that connect to one another. No single network is the Internet.

### CN - MCQ - 1.1.6
Difficulty: Medium
Topic: Slowest link limits throughput

Data crosses three links in a row with speeds of 100 Mbps, 20 Mbps and 50 Mbps. What is the highest steady throughput the whole path can give?

A. 20 Mbps
B. 50 Mbps
C. 57 Mbps
D. 170 Mbps

Answer: A

Explanation: Data cannot flow faster than the slowest link, because it would pile up in front of it. The 20 Mbps link is the bottleneck, so the path gives at most 20 Mbps.

### CN - MCQ - 1.1.7
Difficulty: Easy
Topic: Joining radio devices to cable

A laptop with no cable must join a wired office network. Which device passes its radio signals onto the cable?

A. A firewall that filters traffic
B. A network switch with more ports
C. A proxy that caches web pages
D. An access point

Answer: D

Explanation: An access point receives the laptop's radio signals and passes them on to the wired network. It also carries traffic the other way.

### CN - MCQ - 1.1.8
Difficulty: Medium
Topic: Garbled text despite correct bits

A sender transmits a Hindi message and every bit arrives correctly, yet the receiver's screen shows unreadable symbols. Which part of the exchange most likely differs between the two machines?

A. The receiver's address
B. The cable between them
C. The text encoding
D. The speed of sending

Answer: C

Explanation: Correct bits still have to be turned back into characters with the same rule the sender used. If the machines use different encodings, the same bits are read as different symbols.

### CN - MCQ - 1.1.9
Difficulty: Medium
Topic: Failure of the central device

In a star network, every computer has its own cable to one central switch. What happens if the switch loses power?

A. No computer can reach another
B. The nearest computers lose contact
C. Each computer links straight to the others
D. The computers talk through their neighbours

Answer: A

Explanation: Every conversation in a star passes through the central device. When it fails, no computer has another route to reach the others.

### CN - MCQ - 1.1.10
Difficulty: Easy
Topic: Reason for building a network

A bank's ATMs in many cities all read and update the same account balance, which is held on one central computer. Which reason for building a network does this show?

A. Sharing a printer between branches
B. Letting staff chat with each other
C. Sharing data held in one place
D. Making each ATM's processor faster

Answer: C

Explanation: The balance lives on one central computer and the ATMs reach it over the network, so they all see the same up-to-date figure. This is sharing data instead of keeping separate copies.

## Set 2

### CN - MCQ - 1.2.1
Difficulty: Easy
Topic: Device that enforces traffic rules

A company wants to let in only approved traffic from outside to its internal servers. Which device applies such rules at the network edge?

A. A repeater
B. An access point
C. A network switch
D. A firewall

Answer: D

Explanation: A firewall checks traffic against a set of rules and decides whether to let it through. It sits at the boundary between a trusted network and the outside.

### CN - MCQ - 1.2.2
Difficulty: Hard
Topic: Time for a queue to empty

A router link sends 10 Mbps. For 2 seconds, packets arrive at 14 Mbps, and then they arrive at 6 Mbps. The buffer is large enough that nothing is dropped. How long after the burst ends does the queue become empty?

A. 0.8 s
B. 2 s
C. 4 s
D. 8 s

Answer: B

Explanation: During the burst the queue grows by 14 − 10 = 4 Mbps for 2 s, which is 8 Mbit. After the burst it shrinks at 10 − 6 = 4 Mbps, so it empties in 8 ÷ 4 = 2 s.

### CN - MCQ - 1.2.3
Difficulty: Medium
Topic: Why WAN delay is larger

A request crosses a LAN in under a millisecond but takes tens of milliseconds across a 3,000 km WAN link. What is the main reason?

A. WAN routers do far more work on each packet
B. The signal travels a much longer distance
C. WAN cables carry a slower kind of signal
D. WAN packets are much larger than LAN packets

Answer: B

Explanation: A signal in fibre covers about 200 km each millisecond, so 3,000 km alone costs about 15 ms one way. Inside a LAN the distance is so small that travel time hardly counts.

### CN - MCQ - 1.2.4
Difficulty: Easy
Topic: Delay that varies with other traffic

Of the four delays a packet meets at each hop, which one changes from packet to packet depending on other users' traffic?

A. Transmission delay
B. Processing delay
C. Propagation delay
D. Queuing delay

Answer: D

Explanation: Queuing delay is the time spent waiting behind other users' packets, so it changes whenever their traffic changes.

### CN - MCQ - 1.2.5
Difficulty: Medium
Topic: Joining unlike networks

Networks built with very different technologies can join the Internet without being rebuilt. What makes this possible?

A. Each must carry one common packet format
B. A central company translates between every pair
C. All of them switch to the same kind of cable
D. Each copies the hardware of the largest network

Answer: A

Explanation: Every network keeps its own internal technology and only has to carry the common packet format across its links. A new network joins by supporting that one format, not by matching every other network.

### CN - MCQ - 1.2.6
Difficulty: Easy
Topic: Private network using Internet technology

Staff of a company open an internal portal that works only from inside the company's own network, using the same technology as the Internet. What is this private network called?

A. The public Internet
B. An extranet
C. An intranet
D. An exchange point

Answer: C

Explanation: A private network that uses Internet technology but is reachable only inside the organisation is an intranet.

### CN - MCQ - 1.2.7
Difficulty: Medium
Topic: Joining two separate networks

Two separate office networks must exchange traffic. Why is a router used for this, rather than a switch?

A. It joins wireless devices to the wired cable
B. It keeps copies of pages that users often visit
C. It repeats weak signals to make them stronger
D. It passes traffic from one network to another

Answer: D

Explanation: A router is built to forward packets from one network to another, choosing where each packet goes next. That is the job needed at the join between two networks.

### CN - MCQ - 1.2.8
Difficulty: Hard
Topic: Total time for one packet

A 1,000-byte packet crosses one 10 Mbps link of 400 km fibre, where signals travel 200,000 km per second. Ignoring processing and queuing, how long until the packet has arrived completely?

A. 4.8 ms
B. 2.8 ms
C. 2.1 ms
D. 2.0 ms

Answer: B

Explanation: Putting the bits on the link takes 8,000 ÷ 10,000,000 = 0.8 ms. Travelling 400 km takes 400 ÷ 200,000 = 2 ms. The last bit arrives after 0.8 + 2 = 2.8 ms.

### CN - MCQ - 1.2.9
Difficulty: Easy
Topic: Meaning of bandwidth

What does the bandwidth of a link tell you?

A. How long a packet takes to cross it and return
B. The most data it can carry per second
C. The share of its capacity currently in use
D. The amount of data it has carried so far

Answer: B

Explanation: Bandwidth is a capacity: the largest number of bits the link can carry in one second. It says nothing about how long a bit takes to travel.

### CN - MCQ - 1.2.10
Difficulty: Medium
Topic: What a proxy can see

Why can a proxy, but not a switch, answer a repeat request from a stored copy of a page?

A. It has more ports than a switch has
B. It is built with faster hardware inside
C. It sits nearer to the network's cables
D. It understands the request being made

Answer: D

Explanation: A proxy reads the application request itself, so it can recognise a page it has already stored and answer from the copy. A switch only decides which port to send traffic out of.

### CN - MCQ - 1.2.11
Difficulty: Easy
Topic: Break in a shared cable

In a bus network, all computers are attached to one main cable. What is the effect if that cable breaks in the middle?

A. Computers on opposite sides lose contact
B. The first computer loses its connection
C. Every computer keeps reaching every other one
D. Each computer reconnects through its neighbour

Answer: A

Explanation: All traffic on a bus travels along the one cable. A break in the middle leaves the computers on each side unable to reach the other side.

### CN - MCQ - 1.2.12
Difficulty: Easy
Topic: Parts of one machine

A processor reads data from the memory chips inside the same computer. Why is this not called a computer network?

A. No wires connect the two parts
B. Both parts belong to one machine
C. The two parts are too far apart
D. The data moves too slowly between them

Answer: B

Explanation: A network joins independent computers that have their own clocks, memory and operating systems. A processor and its memory are parts of a single machine and fail together.

### CN - MCQ - 1.2.13
Difficulty: Easy
Topic: Steady quality of a circuit

Why does a call on a circuit-switched telephone network keep the same steady quality from start to finish?

A. Every exchange stores the whole call before passing it on
B. Its voice is cut into small packets and reordered
C. Many calls take turns on one shared path
D. Its path and capacity are reserved

Answer: D

Explanation: Setting up the call reserves a dedicated path, so no other traffic competes for it. Nothing waits in a queue, and the delay stays constant.

### CN - MCQ - 1.2.14
Difficulty: Hard
Topic: Users sharing a link by packets

A 12 Mbps link serves users who send at 3 Mbps while active, but are active only one quarter of the time. How many such users can share it if their average load must stay within 75 per cent of the link?

A. 4
B. 9
C. 12
D. 16

Answer: C

Explanation: Each user averages 3 × 1/4 = 0.75 Mbps. Seventy-five per cent of 12 Mbps is 9 Mbps, and 9 ÷ 0.75 = 12 users.

### CN - MCQ - 1.2.15
Difficulty: Medium
Topic: Delivered to the wrong computer

Messages from a branch office keep arriving at the wrong computer, although the signal and the text are perfectly intact. Which part of the exchange has failed?

A. The addressing
B. The text encoding
C. The signal strength
D. The sender's clock

Answer: A

Explanation: The signal and text are fine, but the message is reaching the wrong receiver. Choosing which receiver gets a message is the job of addressing.

### CN - MCQ - 1.2.16
Difficulty: Medium
Topic: Silence from the other machine

A program on computer A sends a request to computer B and hears nothing back. Why can A not be sure that B has crashed?

A. The network reports every failure of B to A
B. A and B share one clock, so B's timing is known
C. A can read B's memory to check on it
D. B may be slow, or the path may be broken

Answer: D

Explanation: From A's side, a crashed computer, a slow one and a broken path all look the same, because no reply arrives. A can only guess which of them it is.

### CN - MCQ - 1.2.17
Difficulty: Easy
Topic: Response to a lost voice packet

During a live voice call, a packet is lost. Which response suits the call better?

A. Replay the whole call from the start
B. Pause the call until it is resent
C. Carry on without it
D. Resend it and wait however long it takes

Answer: C

Explanation: A resent voice packet would arrive too late to be played, so waiting only adds delay for both speakers. The call is better off carrying on and accepting a tiny gap.

### CN - MCQ - 1.2.18
Difficulty: Medium
Topic: Transmission time of a packet

A 1,500-byte packet is sent on a 100 Mbps link. How long does the sender take to put all its bits onto the link?

A. 12 ms
B. 1.2 ms
C. 120 µs
D. 12 µs

Answer: C

Explanation: 1,500 bytes is 12,000 bits. At 100,000,000 bits per second this takes 12,000 ÷ 100,000,000 = 0.00012 s, which is 120 µs.

### CN - MCQ - 1.2.19
Difficulty: Easy
Topic: Part that carries the signal

A message sent over a long cable arrives a little later than it was sent and slightly weakened. Which part of the exchange causes this?

A. The encoding
B. The message
C. The address
D. The channel

Answer: D

Explanation: The channel is the physical path that carries the signal. It takes time to cross and weakens the signal on the way.

### CN - MCQ - 1.2.20
Difficulty: Easy
Topic: Body that publishes RFCs

Which organisation publishes the RFC documents that define Internet protocols?

A. IEEE
B. ICANN
C. W3C
D. IETF

Answer: D

Explanation: The Internet Engineering Task Force develops Internet protocols in open working groups and publishes the results as RFCs.

### CN - MCQ - 1.2.21
Difficulty: Medium
Topic: Unclear meaning of a length field

A specification names a length field but never says whether it counts the header. Two vendors read it differently. Which question did the specification fail to answer?

A. When each message may be sent
B. What a message looks like
C. What each field means
D. How errors must be handled

Answer: C

Explanation: Both vendors found the field, so the layout was clear. The specification did not say what the number measures, and that is the meaning of the field.

### CN - MCQ - 1.2.22
Difficulty: Hard
Topic: Page load with many round trips

A page needs 30 tiny request-reply exchanges, one after another, each costing a 60 ms round trip. After the link is upgraded from 50 Mbps to 500 Mbps, about how long does the page take to load?

A. 18 s
B. 1.8 s
C. 0.6 s
D. 0.18 s

Answer: B

Explanation: The 30 exchanges run one after another, so the delay is 30 × 60 ms = 1,800 ms, about 1.8 s. Each exchange carries tiny data, so a faster link barely changes the time.

### CN - MCQ - 1.2.23
Difficulty: Easy
Topic: Packet arriving at a busy link

A packet reaches a router while the outgoing link is busy sending another packet, and the router's buffer has room. What does the router do?

A. It queues the packet until the link is free
B. It sends the packet back to its sender
C. It splits the packet across two links
D. It discards the packet immediately to stay fast

Answer: A

Explanation: A link sends one packet at a time, so packets that arrive meanwhile wait in the buffer. They are sent in turn when the link becomes free.

### CN - MCQ - 1.2.24
Difficulty: Hard
Topic: Cabling cost of a full mesh

Seven computers can be wired as a full mesh, with a direct cable between every pair, or as a star with a separate central switch. How many more cables does the full mesh need?

A. 28
B. 21
C. 14
D. 7

Answer: C

Explanation: A full mesh of 7 needs 7 × 6 ÷ 2 = 21 cables, one for each pair. The star needs 7, one per computer, so the mesh needs 21 − 7 = 14 more.

### CN - MCQ - 1.2.25
Difficulty: Hard
Topic: Share of capacity that is useful

A 200 Mbps link carries 160 Mbps of traffic, and one tenth of that traffic is repeated copies of data already delivered. What percentage of the link's capacity carries new data?

A. 72%
B. 80%
C. 88%
D. 90%

Answer: A

Explanation: Useful data is 160 × 0.9 = 144 Mbps. As a share of the 200 Mbps capacity this is 144 ÷ 200 = 72 per cent.

### CN - MCQ - 1.2.26
Difficulty: Easy
Topic: Network spanning one city

A city council links its offices spread over 20 km using its own fibre ring. Which type of network is this?

A. Metropolitan area network
B. Personal area network (PAN)
C. Wide area network (WAN)
D. Local area network (LAN)

Answer: A

Explanation: A network that covers a city or a large campus, roughly a few kilometres to 50 km, is a metropolitan area network.

### CN - MCQ - 1.2.27
Difficulty: Medium
Topic: Star versus bus resilience

A bus has one shared cable, while a star gives every computer its own cable to a central device. Why does a cable fault disturb fewer computers in the star?

A. Signals in a star travel along two routes
B. The central device repairs broken cables itself
C. A fault hits just that computer's cable
D. Star cables are made of stronger material

Answer: C

Explanation: In a star each computer has a private cable to the centre, so a damaged cable cuts off only that computer. On a bus every computer depends on the one shared cable.

### CN - MCQ - 1.2.28
Difficulty: Medium
Topic: Storage need in message switching

In message switching, each node stores a complete message before forwarding it. What follows from this?

A. A path must be reserved before sending begins
B. Each node needs room for the largest message
C. A node can pass on the start of a message early
D. Messages are cut into small equal-sized pieces

Answer: B

Explanation: A node cannot forward anything until the whole message has arrived, so it must hold all of it. Messages can be very large, so every node needs storage for the biggest one.

### CN - MCQ - 1.2.29
Difficulty: Medium
Topic: Cost of a private message format

A vendor builds switches that use a private, undocumented message format. What is the most likely problem for its customers?

A. They need thicker cables than other switches
B. They run much slower than standard switches
C. Other vendors' devices cannot talk to them
D. They use more electricity than standard ones

Answer: C

Explanation: A private format means no other maker can build devices that understand the messages. Customers are tied to one vendor, because devices from different makers cannot work together.

### CN - MCQ - 1.2.30
Difficulty: Medium
Topic: Choppy call behind a download

A video call becomes choppy whenever someone starts a large download, although the router drops no packets and has a very large buffer. What explains this?

A. Call packets queue behind the download
B. Call packets take a longer physical cable
C. Large downloads corrupt the bits of call packets
D. The router reduces its link speed for downloads

Answer: A

Explanation: The download fills the large buffer, so each call packet sits behind many download packets before it is sent. The long and uneven waits make the call choppy even though nothing is lost.
