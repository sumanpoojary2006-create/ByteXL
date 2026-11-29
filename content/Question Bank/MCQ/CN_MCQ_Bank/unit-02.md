# Unit 2: Layered Architecture & Internet Model

## Set 1

### CN - MCQ - 2.1.1
Difficulty: Medium
Topic: What two machines must share

Two computers run different operating systems, so programs on them call different functions to send data. They still exchange data correctly. What must both machines follow exactly?

A. The same protocol
B. The same programming language
C. The same operating system
D. The same function calls

Answer: A

Explanation: Machines interoperate when the rules of their conversation, the protocol, match exactly. The function calls programmers use on each machine can differ without affecting what goes on the wire.

### CN - MCQ - 2.1.2
Difficulty: Hard
Topic: Largest message through a tunnel

A link carries packets of at most 1,500 bytes. A tunnel adds a 60-byte header to every packet. The packet itself has a 20-byte network header and a 20-byte transport header. What is the largest application message that fits in one packet?

A. 1,460 bytes
B. 1,440 bytes
C. 1,420 bytes
D. 1,400 bytes

Answer: D

Explanation: The tunnel header takes 60 bytes of the 1,500, leaving 1,440 for the packet. The network and transport headers use 20 + 20 = 40 of those, so the message can be at most 1,440 − 40 = 1,400 bytes.

### CN - MCQ - 2.1.3
Difficulty: Easy
Topic: What each layer adds

A message moves down through the layers on the sending computer. What does each layer do with the data it receives from above?

A. Splits it into single bits
B. Puts its own header in front
C. Compresses it to save space
D. Rewrites it into its own format

Answer: B

Explanation: Each layer places a header holding its own information in front of the data from above and treats that data as an unchanged payload. The result is passed to the layer below.

### CN - MCQ - 2.1.4
Difficulty: Easy
Topic: Layer of an unplugged cable

A technician finds that a network cable has been unplugged. Which OSI layer does this fault belong to?

A. Data link layer
B. Transport layer
C. Physical layer
D. Network layer

Answer: C

Explanation: Cables, connectors and the signals on them belong to the physical layer, the lowest layer. An unplugged cable means bits cannot be carried at all.

### CN - MCQ - 2.1.5
Difficulty: Hard
Topic: Saving from reusing a connection

A client sends 10 small requests one after another, and each request-reply takes one 50 ms round trip. Opening a connection also takes one 50 ms round trip. How much time is saved by opening one connection and reusing it for all 10 requests, instead of opening a new connection for each request?

A. 1,000 ms
B. 550 ms
C. 500 ms
D. 450 ms

Answer: D

Explanation: A new connection for every request costs 10 × (50 + 50) = 1,000 ms. One shared connection costs a single setup plus 10 requests, which is 50 + 500 = 550 ms. The saving is 1,000 − 550 = 450 ms.

### CN - MCQ - 2.1.6
Difficulty: Medium
Topic: Counting distinct connections

A server listens on one port. Laptop X opens two connections to it, from source ports 5001 and 5002. Laptop Y opens one connection from source port 5001. How many distinct connections does the server hold?

A. 1
B. 2
C. 3
D. 4

Answer: C

Explanation: A connection is identified by the source address and port together with the destination address and port. The three connections differ in source address or source port, so all three are distinct.

### CN - MCQ - 2.1.7
Difficulty: Easy
Topic: Three OSI layers merged in TCP/IP

The TCP/IP model has one layer that does the work of three OSI layers: session, presentation and application. Which TCP/IP layer is it?

A. Transport layer (segments)
B. Application layer (data)
C. Internet layer (packets)
D. Link layer (frames)

Answer: B

Explanation: In real systems one application protocol handles the dialogue, the data format and the meaning of requests together, with no separate headers for each. TCP/IP therefore merges the top three OSI layers into its application layer.

### CN - MCQ - 2.1.8
Difficulty: Medium
Topic: Layer holding the common protocol

In the TCP/IP model, which layer holds the single protocol that every network must carry, so that any application can run over any link?

A. Link layer
B. Internet layer
C. Transport layer
D. Application layer

Answer: B

Explanation: The internet layer is the narrow waist of the model: one common packet protocol sits there, with many applications above and many link types below. Because every network carries it, any application works over any link.

### CN - MCQ - 2.1.9
Difficulty: Easy
Topic: Rule behind seamless link switching

A phone moves from a home network to mobile data during a download, and the app carries on without any change. Which design rule makes this possible?

A. Each layer relies on the service below it
B. Every layer knows how the lowest layer works
C. All layers are merged into one program
D. The app chooses the link technology itself

Answer: A

Explanation: A layer uses only the service offered by the layer beneath it and not how that layer works inside. The app can therefore stay unchanged when the link under it changes.

### CN - MCQ - 2.1.10
Difficulty: Medium
Topic: First layer to suspect

A laptop's link light is on and it reaches other computers on its own network, but it cannot reach any computer in a different network. Checking from the bottom up, which OSI layer is the first suspect?

A. Physical layer
B. Data link layer
C. Transport layer
D. Network layer

Answer: D

Explanation: The link light and local contact show that the lowest two layers work. Reaching other networks depends on the network layer, which handles addresses and forwarding between networks.

## Set 2

### CN - MCQ - 2.2.1
Difficulty: Medium
Topic: What a socket address names

What does a socket address combine to name one endpoint of a conversation?

A. A MAC address and an IP address
B. A MAC address and a port number
C. A domain name and a link-layer type
D. An IP address and a port number

Answer: D

Explanation: The IP address picks the host and the port number picks the program on it. Together they name one endpoint.

### CN - MCQ - 2.2.2
Difficulty: Hard
Topic: Two services over one channel

Two services send five numbered messages over the same channel, which loses message 3 and swaps 4 and 5. Service A delivers 1, 2, 5, 4, while service B delivers 1, 2, 3, 4, 5 in order. What explains service B?

A. B sends the messages at a higher speed
B. The channel loses fewer messages when B sends
C. B's interface uses different function names
D. B's ends exchange extra messages to resend

Answer: D

Explanation: The channel is the same for both, so service B must run a protocol between its two ends that numbers the messages, notices the missing one and resends it. Service A offers no such repair.

### CN - MCQ - 2.2.3
Difficulty: Easy
Topic: Address limited to one link

Which address is meaningful only on one local link?

A. Domain name
B. MAC address
C. Port number
D. Public IP address

Answer: B

Explanation: A MAC address names a network interface on one local link and means nothing beyond it. It is replaced at every hop.

### CN - MCQ - 2.2.4
Difficulty: Medium
Topic: Layer boundary being crossed

A router is changed so that it reads the application's request to decide where to send each packet. What does this go against in layering?

A. Routers should not store any packets
B. Headers must be added in a fixed order
C. A layer should stay within its own level
D. Every packet must have exactly the same size

Answer: C

Explanation: A layer is meant to use only the information of its own level and the service below it. Looking at the application request ties the router to that application's format, so it must change whenever the application changes.

### CN - MCQ - 2.2.5
Difficulty: Hard
Topic: Need for an end check

Each link checks every frame it receives and passes it on if intact. A fault in a router's memory flips one bit after that router's check. Which check can still catch the damage?

A. A check set by the sender, read by the receiver
B. The check made by the very next link on the path
C. No check can catch it
D. The check made by the router itself

Answer: A

Explanation: The next link calculates its own check over the data it was given, damaged bit included, so it passes. Only a check calculated by the sender and verified by the final receiver covers the whole journey.

### CN - MCQ - 2.2.6
Difficulty: Medium
Topic: Part that changes between systems

A program is moved to an operating system that uses different function calls to send data. What has to change in the program?

A. The addresses it uses
B. The service it expects
C. The interface it calls
D. The protocol on the wire

Answer: C

Explanation: The interface is how a program asks its own machine for the service, and the operating system defines it. The promise and the rules on the wire stay the same.

### CN - MCQ - 2.2.7
Difficulty: Medium
Topic: Meaning of a layer 2 problem

A colleague says 'this is a layer 2 problem'. Which kind of problem do they mean?

A. Choosing which program gets the data
B. Delivery between devices on one link
C. The meaning of the request
D. Finding a route across several networks

Answer: B

Explanation: Layer 2 is the data link layer, which is concerned with delivery between devices that share one link.

### CN - MCQ - 2.2.8
Difficulty: Easy
Topic: Layer that converts data formats

A text arrives as garbage because the two computers use different character codes. Which OSI layer is meant to convert between such formats?

A. Layer 3
B. Layer 5
C. Layer 6
D. Layer 7

Answer: C

Explanation: Layer 6, the presentation layer, handles data formats such as character codes. Converting between formats is its job.

### CN - MCQ - 2.2.9
Difficulty: Easy
Topic: Outermost header on a frame

On a frame that is about to be sent, which header is outermost, at the very front?

A. The application header
B. The network-layer header
C. The link-layer header
D. The transport-layer header

Answer: C

Explanation: Headers are added as data moves down, so the lowest layer that adds a header adds it last and it ends up in front. That is the link layer.

### CN - MCQ - 2.2.10
Difficulty: Medium
Topic: Addresses that survive routers

Which OSI layer's addresses name the destination host itself and stay unchanged across routers?

A. Data link layer
B. Presentation layer
C. Physical layer
D. Network layer

Answer: D

Explanation: Network-layer addresses identify the destination host, so they must stay the same all the way along the path. Link-layer addresses are replaced at every hop.

### CN - MCQ - 2.2.11
Difficulty: Hard
Topic: Packets needed for a message

A link allows packets of at most 1,500 bytes. Each packet carries a 20-byte network header and a 20-byte transport header. How many packets are needed to send a 3,000-byte application message?

A. 5
B. 4
C. 3
D. 2

Answer: C

Explanation: Each packet has 1,500 − 40 = 1,460 bytes of room for the message. Two packets carry 2,920 bytes, which is not enough, so three packets are needed.

### CN - MCQ - 2.2.12
Difficulty: Easy
Topic: Layer moving frames on a link

Which OSI layer is concerned with moving frames between two devices on the same link?

A. Presentation layer
B. Data link layer
C. Physical layer
D. Network layer

Answer: B

Explanation: The data link layer delivers frames between devices that share one link, using addresses that matter only on that link.

### CN - MCQ - 2.2.13
Difficulty: Medium
Topic: Replacing a protocol

Two different protocols can offer nearly the same service. What does this allow?

A. Swapping a protocol without changing applications
B. Two machines using different protocols to interoperate
C. Services to be offered without any protocol
D. Applications to read the protocol's messages

Answer: A

Explanation: Applications depend on the service, not on the protocol that provides it. A new protocol that keeps the same service can therefore replace the old one without changing the applications.

### CN - MCQ - 2.2.14
Difficulty: Hard
Topic: MAC addresses on the last link

Host A sends a frame to host B through one router. A's MAC address is a1, the router's interfaces are r1 (on A's side) and r2 (on B's side), and B's is b1. What are the source and destination MAC addresses on the link between the router and B?

A. Source r1, destination b1
B. Source a1, destination b1
C. Source a1, destination r2
D. Source r2, destination b1

Answer: D

Explanation: MAC addresses name devices on one link only, so the router builds a new header for the second link. The frame is sent from the router's interface r2 to B's address b1.

### CN - MCQ - 2.2.15
Difficulty: Medium
Topic: Header cost on tiny data

A sensor sends 5-byte values, and three layers each add a 20-byte header. About what fraction of the bytes sent is the value itself?

A. 8%
B. 25%
C. 33%
D. 92%

Answer: A

Explanation: Three headers add 60 bytes, so 65 bytes are sent for a 5-byte value. Five out of 65 is about 8 per cent.

### CN - MCQ - 2.2.16
Difficulty: Medium
Topic: Service style for a voice call

A live voice call can tolerate a short gap better than a long wait. Which style of service suits it better?

A. Connection-oriented: every call needs a reserved path
B. Connection-oriented: lost messages are resent first
C. Connectionless: every message is guaranteed to arrive
D. Connectionless: a lost message is just a gap

Answer: D

Explanation: A resent voice sample arrives too late to be played, so waiting for it only adds delay. A connectionless service lets the call carry on, leaving a brief gap.

### CN - MCQ - 2.2.17
Difficulty: Easy
Topic: Why OSI numbers are still used

The Internet runs on the TCP/IP model, yet people still say 'layer 7' or 'layer 3'. Why?

A. The Internet is built on the OSI protocols
B. The OSI numbering is a shared vocabulary
C. Standards require the OSI numbers
D. TCP/IP has seven layers when counted fully

Answer: B

Explanation: OSI numbers are an agreed way to say how deep a device or a problem sits, even though the Internet is built on the four-layer TCP/IP architecture.

### CN - MCQ - 2.2.18
Difficulty: Easy
Topic: Everyday connectionless example

Which everyday action is closest to a connectionless service?

A. Making a phone call to a friend
B. Posting a postcard in a box
C. Joining a video call after dialling
D. Reserving a seat before a journey

Answer: B

Explanation: A postcard is complete in itself and is handled on its own, with no set-up beforehand and nothing remembered afterwards. That is what connectionless means.

### CN - MCQ - 2.2.19
Difficulty: Easy
Topic: Address that changes on moving

A laptop moves from the home network to the office network. Which of its addresses is most likely to change?

A. Its IP address
B. The format of its messages
C. The ports used by its programs
D. The names of websites it visits

Answer: A

Explanation: An IP address is assigned by the network that a device joins, so it changes when the device moves to a different network.

### CN - MCQ - 2.2.20
Difficulty: Easy
Topic: OSI layers inside the link layer

Which pair of OSI layers is covered by the link layer of the TCP/IP model?

A. Network and transport
B. Session and presentation
C. Data link and network
D. Physical and data link

Answer: D

Explanation: The TCP/IP link layer covers everything needed to move data between two devices on one medium, which includes both the physical layer and the data link layer.

### CN - MCQ - 2.2.21
Difficulty: Easy
Topic: Why a layer ignores the payload

Why does a layer not look inside the data handed to it from the layer above?

A. The layer above deletes it after sending
B. It treats that data as an unchanged payload
C. The data from above is already scrambled
D. Reading it would slow the network down too much

Answer: B

Explanation: A layer carries the data from above as an opaque payload and adds only its own header. If it examined or edited the payload, it would depend on the format of every layer above.

### CN - MCQ - 2.2.22
Difficulty: Medium
Topic: Passing data up at the receiver

The receiver removes the link header and must hand the rest to the correct network protocol. How does it know which one?

A. The sender announces it separately beforehand
B. It tries each protocol until one works
C. The size of the frame decides it
D. A field in the header names what is inside

Answer: D

Explanation: Each header contains a field that says what kind of data follows it. The receiver reads that field to pick the right parser for the next layer.

### CN - MCQ - 2.2.23
Difficulty: Easy
Topic: Promise a layer makes

A courier promises next-day delivery, and you never see how the parcel moves. In networking terms, this promise is like which of the three?

A. An interface
B. A service
C. A header
D. A protocol

Answer: B

Explanation: A service is the promise a layer makes to the layer above, without saying how it will be kept.

### CN - MCQ - 2.2.24
Difficulty: Medium
Topic: Value of a weak promise

The internet layer promises only best-effort delivery. Why is such a weak promise useful?

A. It guarantees packets arrive in order
B. It can be carried over almost any kind of link
C. It removes the need for a transport layer
D. It lets routers keep a record of each conversation

Answer: B

Explanation: A simple promise is easy for every kind of network to keep, so the internet layer can run over any link. Stronger guarantees are added by the endpoints when an application needs them.

### CN - MCQ - 2.2.25
Difficulty: Medium
Topic: Device that can split requests

Requests for images and requests for an API arrive at one address and port. Which device can send them to different server groups?

A. A layer 7 balancer, which reads the request
B. A layer 1 repeater, which copies signals
C. A layer 4 balancer, which reads addresses and ports
D. A layer 2 switch, which reads link addresses

Answer: A

Explanation: Both kinds of request share the same address and port, so only the content of the request tells them apart. A layer 7 device reads the application request and can route on it.

### CN - MCQ - 2.2.26
Difficulty: Hard
Topic: Open connection to a dead server

A client shows its connection to a server as open, but the server's power cable was pulled minutes ago. Why does the client not know?

A. The connection is a record kept at each end
B. The cable still carries a signal for some minutes
C. The client refreshes the record from the network
D. Routers along the path keep the connection alive

Answer: A

Explanation: A connection is state stored at the two ends, not a path held by the network. Nothing tells the client that the server's record has vanished, so it believes the connection exists until it tries to use it.

### CN - MCQ - 2.2.27
Difficulty: Hard
Topic: Message share of a frame

A 42-byte application message gets a 20-byte transport header, a 20-byte network header, and a 14-byte link header plus a 4-byte link trailer. What percentage of the transmitted frame is the application message?

A. 72%
B. 58%
C. 42%
D. 21%

Answer: C

Explanation: The headers and trailer add 20 + 20 + 14 + 4 = 58 bytes, so the frame is 42 + 58 = 100 bytes. The message is 42 out of 100 bytes, which is 42 per cent.

### CN - MCQ - 2.2.28
Difficulty: Easy
Topic: Layer that picks the program

Which TCP/IP layer delivers arriving data to the right program on a host?

A. Application layer
B. Internet layer
C. Link layer
D. Transport layer

Answer: D

Explanation: The transport layer uses port numbers to hand arriving data to the right program on the host.

### CN - MCQ - 2.2.29
Difficulty: Easy
Topic: Benefit of the layering rule

What is the main benefit of each layer using only the service of the layer below it?

A. One layer can be replaced on its own
B. Data passes through the layers faster
C. Each layer can see how the others work
D. Headers become smaller at every layer

Answer: A

Explanation: Because a layer depends only on the service below it, it can be rewritten or swapped for another technology without changing the layers around it.

### CN - MCQ - 2.2.30
Difficulty: Medium
Topic: Purpose of connection setup

Why does a connection-oriented service need a setup step before data is sent?

A. The routers must first learn the destination
B. The sender must first compress the data
C. Both ends must first create shared state
D. The network must first reserve a path

Answer: C

Explanation: Ordering and resending depend on remembered information about the conversation. That shared record must exist at both ends before the first data moves.
