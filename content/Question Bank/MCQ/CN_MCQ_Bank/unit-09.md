# Unit 9: Transport Layer & UDP

## Set 1

### CN - MCQ - 9.1.1
Difficulty: Medium
Topic: Telling two servers apart

A host has one IP address and runs a web server and a mail server. What lets arriving packets reach the right one?

A. Different MAC addresses
B. Different network masks
C. Different port numbers
D. Different packet sizes

Answer: C

Explanation: Both servers share the host's addresses, so the destination port in the transport header tells the host which program should get the data.

### CN - MCQ - 9.1.2
Difficulty: Medium
Topic: Where reliability must live

A network may lose or reorder packets. Where must reliability be added if an application needs it?

A. At the two end hosts
B. In each switch between the hosts
C. On the physical cable
D. Inside every router on the path

Answer: A

Explanation: Routers only forward packets and promise nothing more. If an application needs every byte, the sending and receiving hosts must check and repair the delivery themselves.

### CN - MCQ - 9.1.3
Difficulty: Easy
Topic: Meaning of demultiplexing

What is demultiplexing?

A. Delivering to the right socket
B. Combining many streams into one
C. Compressing data for sending
D. Splitting a packet into pieces

Answer: A

Explanation: Arriving data has to be separated and passed to the correct socket, using the port numbers in the transport header.

### CN - MCQ - 9.1.4
Difficulty: Easy
Topic: Length of the UDP header

How many bytes long is the UDP header?

A. 20
B. 16
C. 8
D. 4

Answer: C

Explanation: The header has four fields of 2 bytes each: source port, destination port, length and checksum, which makes 8 bytes.

### CN - MCQ - 9.1.5
Difficulty: Easy
Topic: Size of a port number

How many bits long is a port number?

A. 64
B. 32
C. 16
D. 8

Answer: C

Explanation: A port number is a 16-bit value, so there are 2^16 = 65,536 possible ports.

### CN - MCQ - 9.1.6
Difficulty: Medium
Topic: What UDP adds to IP

What does UDP add to the network layer's service?

A. Delivery guarantees and ordering
B. Port numbers and a checksum
C. Compression of the data
D. A connection set-up phase

Answer: B

Explanation: UDP is a thin layer. It adds ports to reach a program and a checksum to detect damage, but no guarantees, ordering or set-up.

### CN - MCQ - 9.1.7
Difficulty: Hard
Topic: Copies sent before the acknowledgement

A sender resends a datagram every 20 ms until an acknowledgement arrives. The acknowledgement for the first copy comes back 90 ms after it was first sent. How many copies has the sender sent by then?

A. 6
B. 5
C. 4
D. 3

Answer: B

Explanation: Copies leave at 0, 20, 40, 60 and 80 ms. The acknowledgement arrives at 90 ms, before the next resend at 100 ms, so 5 copies were sent.

### CN - MCQ - 9.1.8
Difficulty: Hard
Topic: A duplicate after a slow acknowledgement

A sender resends a datagram after a 200 ms timeout, but the acknowledgement of the first copy takes 250 ms to return. What does the receiver see, and what lets it cope?

A. A duplicate, spotted by its number
B. A lost datagram, repaired by routers
C. Two different datagrams with one number
D. A corrupted copy, caught by the port

Answer: A

Explanation: The first copy arrived, but its acknowledgement was too slow, so the sender sent a second copy. Sequence numbers let the receiver recognise it as a repeat and discard it.

### CN - MCQ - 9.1.9
Difficulty: Medium
Topic: Delivering by destination port

A datagram arrives at a host with destination port 5000. What does the host do?

A. Sends it on to the next router
B. Keeps it until the sender asks
C. Gives it to every program
D. Delivers it to socket 5000

Answer: D

Explanation: The host looks up the socket bound to port 5000 and delivers the datagram's data to the program that owns it.

### CN - MCQ - 9.1.10
Difficulty: Easy
Topic: What transport adds to IP

Which job does the transport layer add to the host-to-host delivery of the network layer?

A. Assigning MAC addresses
B. Choosing the route to the host
C. Moving bits along the cable
D. Delivering to a program

Answer: D

Explanation: The network layer gets a packet to the right host. The transport layer then hands the data to the right program on that host.

## Set 2

### CN - MCQ - 9.2.1
Difficulty: Hard
Topic: Why end-to-end reliability is needed

Even if every link repaired its own errors perfectly, programs would still want end-to-end reliability. Why?

A. Routers can drop packets
B. Links cannot carry large packets
C. Every packet takes the same path
D. Programs run on slow computers

Answer: A

Explanation: Link-level repair covers only the cables. A packet can still be dropped from an overflowing router queue or corrupted in a router's memory, and only the end hosts can detect that.

### CN - MCQ - 9.2.2
Difficulty: Easy
Topic: A datagram for an unused port

A datagram arrives for a port that no program is using. What happens to it?

A. It is sent to a router
B. It is given to any program
C. It is discarded
D. It is held for the next program

Answer: C

Explanation: No socket owns that port, so the host drops the datagram and may send an error message back.

### CN - MCQ - 9.2.3
Difficulty: Easy
Topic: Number of port numbers

How many different port numbers exist?

A. 1,000,000
B. 65,536
C. 4,096
D. 1,024

Answer: B

Explanation: A port number has 16 bits, so there are 2^16 = 65,536 different values.

### CN - MCQ - 9.2.4
Difficulty: Hard
Topic: Header overhead on a datagram

A 1,000-byte message is sent in one UDP datagram inside an IP packet with a 20-byte header. About what share of the bytes sent is header?

A. 8%
B. 1%
C. 3%
D. 20%

Answer: C

Explanation: The UDP header adds 8 bytes and the IP header 20, so 28 bytes of header come with 1,000 bytes of data. That is 28 out of 1,028, about 2.7 per cent.

### CN - MCQ - 9.2.5
Difficulty: Medium
Topic: UDP socket lookup values

Which values does a host use to pick the UDP socket for an arriving datagram?

A. Destination IP and port
B. Source and destination MAC
C. Source IP and source port
D. The datagram's length

Answer: A

Explanation: A UDP socket is found by the destination address and port of the datagram. The sender's details are not needed to choose the socket.

### CN - MCQ - 9.2.6
Difficulty: Easy
Topic: Meaning of connectionless

UDP is called connectionless. What does this mean?

A. The cable is disconnected
B. Data cannot be sent
C. The sender has no address
D. No set-up before sending

Answer: D

Explanation: A UDP sender simply sends datagrams. There is no set-up exchange and no stored connection state before or between them.

### CN - MCQ - 9.2.7
Difficulty: Medium
Topic: Why sequence numbers

Why do datagrams in a reliable scheme carry sequence numbers?

A. To choose the route for each datagram
B. To set the destination port
C. To hide the data from routers
D. To spot duplicates and gaps

Answer: D

Explanation: The receiver compares numbers to notice a missing datagram, a repeat, or an arrival out of order.

### CN - MCQ - 9.2.8
Difficulty: Medium
Topic: Why clients use temporary ports

Why does a client program usually get a temporary port from the operating system?

A. A reply needs a free port
B. Servers refuse fixed ports
C. Clients cannot have a socket
D. Temporary ports are faster

Answer: A

Explanation: The server's reply must be addressed to some port on the client. The operating system picks any free port for that conversation.

### CN - MCQ - 9.2.9
Difficulty: Easy
Topic: Two programs on one host

Two programs on one host both receive data from the network. What lets the host deliver each packet correctly?

A. The router that forwarded it
B. The packet's length
C. The sender's clock
D. Port numbers in the header

Answer: D

Explanation: The transport header carries source and destination port numbers. The destination port tells the host which program should get the data.

### CN - MCQ - 9.2.10
Difficulty: Easy
Topic: Role of an acknowledgement

What does an acknowledgement tell the sender?

A. The port is closed
B. Data arrived
C. The link is full
D. The route was changed

Answer: B

Explanation: An acknowledgement is the receiver's confirmation that a piece of data arrived, so the sender need not keep it.

### CN - MCQ - 9.2.11
Difficulty: Medium
Topic: UDP on bad checksum

A datagram arrives and its UDP checksum does not match. What does UDP do?

A. Corrects it and delivers it
B. Asks the sender to resend it
C. Discards it
D. Delivers it with a warning

Answer: C

Explanation: UDP detects damage but does not repair it. A datagram that fails the checksum is dropped.

### CN - MCQ - 9.2.12
Difficulty: Easy
Topic: Datagrams lost without repair

A sender sends 5 datagrams and the network loses the third. With no reliability added, how many does the receiving program get?

A. 3
B. 1
C. 4
D. 5

Answer: C

Explanation: Nothing resends the lost datagram or tells the program, so it receives the 4 that arrived.

### CN - MCQ - 9.2.13
Difficulty: Hard
Topic: Lost acknowledgement trace

A receiver gets datagram number 0, but its acknowledgement is lost. The sender resends number 0. What should the receiver do?

A. Ask for number 1
B. Drop the repeat, acknowledge
C. Ignore it silently
D. Deliver it again to the program

Answer: B

Explanation: The number shows that this data was already delivered, so it is not passed up a second time. The receiver repeats the acknowledgement, since the first one was lost.

### CN - MCQ - 9.2.14
Difficulty: Medium
Topic: Timer too short

What happens if a sender's retransmission timeout is much shorter than the round-trip time?

A. It loses all its acknowledgements
B. It stops sending anything
C. It waits too long to resend
D. It sends needless duplicates

Answer: D

Explanation: The timer fires before the acknowledgement can return, so the sender resends data that was in fact delivered.

### CN - MCQ - 9.2.15
Difficulty: Hard
Topic: Rate with stop-and-wait

A sender sends one 1,000-byte datagram, waits for its acknowledgement and then sends the next. The round trip is 50 ms and sending time is negligible. How many bits per second does it deliver?

A. 800 kbps
B. 160 kbps
C. 80 kbps
D. 16 kbps

Answer: B

Explanation: One datagram of 8,000 bits is delivered every 50 ms. That is 8,000 ÷ 0.05 = 160,000 bits per second.

### CN - MCQ - 9.2.16
Difficulty: Medium
Topic: How a server replies

A UDP server receives datagrams from several clients on one socket. How does it send each reply to the right client?

A. Using the last client's address
B. By broadcasting the reply
C. The datagram's source address
D. Using the socket's own address

Answer: C

Explanation: Every datagram carries the sender's IP address and port. The server addresses its reply to those values.

### CN - MCQ - 9.2.17
Difficulty: Easy
Topic: Why a source port is carried

Why does a datagram carry a source port?

A. So routers can choose the path
B. So the data is hidden
C. So the checksum works
D. So replies reach the sender

Answer: D

Explanation: The reply must be addressed to the program that sent the request. The source port tells the receiver which one that is.

### CN - MCQ - 9.2.18
Difficulty: Easy
Topic: Between what the transport layer delivers

IP delivers data between hosts. Between what does the transport layer deliver data?

A. Cables
B. Processes
C. Network cards
D. Routers

Answer: B

Explanation: The transport layer extends host-to-host delivery to process-to-process delivery, so each program receives its own data.

### CN - MCQ - 9.2.19
Difficulty: Medium
Topic: One socket, many clients

A UDP server on port 5000 receives datagrams from 100 different clients. How many sockets does it need for them?

A. One per client
B. 100 plus one
C. One per datagram
D. One

Answer: D

Explanation: A UDP socket is chosen by destination only, so a single socket on port 5000 receives datagrams from every client.

### CN - MCQ - 9.2.20
Difficulty: Medium
Topic: Who supplies ordering

An application needs its data in order, but the network can reorder packets. Which part should restore the order?

A. Each router on the path
B. The cables
C. The first switch
D. The end hosts

Answer: D

Explanation: Routers forward each packet on its own and may deliver them out of order. The end hosts have to number and reorder the data.

### CN - MCQ - 9.2.21
Difficulty: Easy
Topic: What a socket address is

What two values make up a socket address?

A. A route and a metric
B. A MAC address and a port
C. IP address plus port
D. A mask and a prefix

Answer: C

Explanation: The IP address names the host and the port names the program, so together they name one endpoint.

### CN - MCQ - 9.2.22
Difficulty: Medium
Topic: Which job suits UDP

A live voice call suits UDP better than a file download does. Why?

A. Late packets are useless
B. UDP sets up a path first
C. UDP delivers every packet
D. UDP makes the sound clearer

Answer: A

Explanation: In a call, a resent sample arrives too late to play. UDP lets the application carry on past a loss, which is what the call needs.

### CN - MCQ - 9.2.23
Difficulty: Easy
Topic: Port fields in UDP header

Which two port fields appear in every UDP header?

A. Source and destination address
B. Header and payload size
C. Source and destination port
D. Sender and receiver clock

Answer: C

Explanation: The UDP header begins with the source port and the destination port, followed by the length and the checksum.

### CN - MCQ - 9.2.24
Difficulty: Medium
Topic: Two programs bind the same port

Two programs on one host try to bind the same IP address and port for UDP. What happens?

A. The second bind fails
B. The port number changes
C. Both programs get every datagram
D. The first program is closed

Answer: A

Explanation: A local address and port can belong to one socket. The operating system refuses the second request.

### CN - MCQ - 9.2.25
Difficulty: Easy
Topic: What multiplexing does

What does multiplexing at the sender do?

A. Chooses the route
B. Merges data from sockets
C. Removes the port numbers
D. Splits one program into two

Answer: B

Explanation: Data from many sockets leaves the host as one stream of datagrams, each marked with the right port numbers.

### CN - MCQ - 9.2.26
Difficulty: Medium
Topic: Link checks versus end checks

Every link checks the frames it carries. Why does a program that needs complete data still add its own check?

A. Faults occur between links
B. Programs are faster at checking
C. Links remove the headers
D. Links do not check anything

Answer: A

Explanation: A link only protects the data while it crosses that link. Damage inside a router, or loss at a full queue, is invisible to it, so only an end-to-end check covers the journey.

### CN - MCQ - 9.2.27
Difficulty: Hard
Topic: Attempts needed on a lossy path

Each transmission of a datagram is lost with probability 0.2, and acknowledgements are never lost. On average, how many transmissions does one datagram need?

A. 1.2
B. 1.25
C. 1.5
D. 2

Answer: B

Explanation: The chance of success each time is 0.8, so the average number of tries is 1 ÷ 0.8 = 1.25.

### CN - MCQ - 9.2.28
Difficulty: Hard
Topic: Ports in the temporary range

A host gives out temporary ports from 49152 to 65535. How many different temporary ports are there?

A. 16,383
B. 16,384
C. 49,152
D. 65,535

Answer: B

Explanation: The range holds 65,535 − 49,152 + 1 = 16,384 ports. Both ends of the range count.

### CN - MCQ - 9.2.29
Difficulty: Medium
Topic: Payload size from the length field

A UDP header's length field says 108. How many bytes of application data does the datagram carry?

A. 116
B. 88
C. 100
D. 108

Answer: C

Explanation: The length covers the 8-byte header plus the data. The data is 108 − 8 = 100 bytes.

### CN - MCQ - 9.2.30
Difficulty: Easy
Topic: Who uses well-known ports

Ports 0 to 1023 are called well-known ports. What are they used for?

A. Standard server services
B. Temporary client connections
C. Replies to broadcast frames
D. Packets sent to routers

Answer: A

Explanation: Well-known ports are reserved by convention for standard services, so a client can reach a service by knowing its number.
