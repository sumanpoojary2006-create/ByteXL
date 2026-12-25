# Unit 10: TCP & Reliable Transport

## Set 1

### CN - MCQ - 10.1.1
Difficulty: Medium
Topic: Resending without waiting

After which event does TCP resend a segment without waiting for its timer to expire?

A. A window of zero
B. A new connection
C. A slow acknowledgement
D. Three duplicate ACKs

Answer: D

Explanation: Three duplicate acknowledgements for the same number suggest a later segment arrived while one is missing, so the sender resends at once.

### CN - MCQ - 10.1.2
Difficulty: Hard
Topic: Time until the third resend

A segment is sent with a retransmission timeout of 1 s, and the timeout doubles after each expiry. No acknowledgement ever arrives. How long after the first transmission is the third retransmission sent?

A. 8 s
B. 7 s
C. 4 s
D. 3 s

Answer: B

Explanation: The retransmissions are sent after waits of 1 s, 2 s and 4 s. The third retransmission goes out at 1 + 2 + 4 = 7 s.

### CN - MCQ - 10.1.3
Difficulty: Medium
Topic: Acknowledgement for a full segment

A segment carries the bytes numbered 1,000 to 1,499. The receiver gets it in order. What acknowledgement number does it send?

A. 1,000
B. 1,499
C. 1,500
D. 1,501

Answer: C

Explanation: The acknowledgement number is the next byte the receiver expects. The segment ended at byte 1,499, so the next expected byte is 1,500.

### CN - MCQ - 10.1.4
Difficulty: Easy
Topic: What TCP offers beyond UDP

Which service does TCP provide that UDP does not?

A. Delivery to a particular program
B. A reliable, ordered byte stream
C. A checksum on every segment
D. Port numbers for each program

Answer: B

Explanation: UDP and TCP both use ports and a checksum. Only TCP promises that bytes arrive complete and in order.

### CN - MCQ - 10.1.5
Difficulty: Easy
Topic: State of a waiting server

Which state is a server's socket in while it waits for incoming connection requests?

A. TIME_WAIT
B. LISTEN
C. SYN_SENT
D. ESTABLISHED

Answer: B

Explanation: A server socket that has been opened to accept connections sits in LISTEN until a SYN arrives.

### CN - MCQ - 10.1.6
Difficulty: Easy
Topic: Server's handshake reply

In the three-way handshake, which segment does the server send in reply to the client's SYN?

A. A SYN-ACK
B. A FIN
C. A bare ACK
D. A RST

Answer: A

Explanation: The server answers with a segment that both acknowledges the client's SYN and carries its own SYN, which is a SYN-ACK.

### CN - MCQ - 10.1.7
Difficulty: Hard
Topic: Sequence number of the third segment

A connection starts with the initial sequence number 5,000, and the SYN uses up one sequence number. The sender then sends segments of 100 data bytes each. What sequence number does the third data segment carry?

A. 5,301
B. 5,300
C. 5,201
D. 5,200

Answer: C

Explanation: The SYN takes 5,000, so the first data byte is 5,001. The three segments start at 5,001, 5,101 and 5,201.

### CN - MCQ - 10.1.8
Difficulty: Medium
Topic: Computing a timeout

A sender's smoothed RTT is 100 ms and its RTT variation is 10 ms. The timeout is the smoothed RTT plus four times the variation. What is the timeout?

A. 400 ms
B. 200 ms
C. 140 ms
D. 110 ms

Answer: C

Explanation: The timeout is 100 + 4 × 10 = 140 ms.

### CN - MCQ - 10.1.9
Difficulty: Easy
Topic: Field for the receiver's capacity

Which TCP header field tells the sender how much data the receiver can currently accept?

A. Window size
B. Sequence number
C. Checksum
D. Urgent pointer

Answer: A

Explanation: The window field advertises the receiver's free buffer space, so the sender does not send more than the receiver can hold.

### CN - MCQ - 10.1.10
Difficulty: Medium
Topic: Why closing takes four segments

Why does closing a TCP connection often take four segments?

A. A reset must be sent first
B. Four acknowledgements are required
C. Both ends use the same number
D. Each direction closes separately

Answer: D

Explanation: Each side sends its own FIN when it has finished sending, and each FIN is acknowledged. That gives two FINs and two ACKs.

## Set 2

### CN - MCQ - 10.2.1
Difficulty: Easy
Topic: What triggers a timeout resend

What makes a TCP sender resend a segment after a timeout?

A. A duplicate acknowledgement
B. A window update
C. The timer ends unanswered
D. A new connection

Answer: C

Explanation: The sender starts a timer when it sends data. If the acknowledgement has not arrived when it expires, the sender assumes the segment was lost and resends it.

### CN - MCQ - 10.2.2
Difficulty: Easy
Topic: Why TCP measures round-trip time

Why does TCP measure the round-trip time?

A. To number the bytes
B. To set the timeout
C. To set the port
D. To choose the route

Answer: B

Explanation: The timeout must be a little longer than a normal round trip. Measuring the round trip lets TCP follow changing network conditions.

### CN - MCQ - 10.2.3
Difficulty: Medium
Topic: Updating the smoothed RTT

TCP updates its smoothed RTT as 7/8 of the old value plus 1/8 of the new sample. The old value is 80 ms and the sample is 160 ms. What is the new smoothed RTT?

A. 80 ms
B. 90 ms
C. 100 ms
D. 120 ms

Answer: B

Explanation: The new value is (7/8) × 80 + (1/8) × 160 = 70 + 20 = 90 ms.

### CN - MCQ - 10.2.4
Difficulty: Hard
Topic: A full timeout update

Old smoothed RTT is 80 ms and RTT variation is 10 ms. A sample of 160 ms arrives. Variation becomes 3/4 of the old plus 1/4 of the gap between the old smoothed RTT and the sample. Smoothed RTT becomes 90 ms. The timeout is smoothed RTT plus 4 times the variation. What is it?

A. 130 ms
B. 170 ms
C. 200 ms
D. 250 ms

Answer: C

Explanation: The gap is |80 − 160| = 80, so the variation is 0.75 × 10 + 0.25 × 80 = 27.5 ms. The timeout is 90 + 4 × 27.5 = 200 ms.

### CN - MCQ - 10.2.5
Difficulty: Hard
Topic: A cumulative acknowledgement jumps

A receiver gets bytes 0 to 1,999 and then 3,000 to 3,999, so it acknowledges 2,000. Then bytes 2,000 to 2,999 arrive. What does it acknowledge now?

A. 2,000
B. 3,000
C. 4,000
D. 5,000

Answer: C

Explanation: The missing block fills the gap, so all bytes from 0 to 3,999 are now in order. The next byte expected is 4,000.

### CN - MCQ - 10.2.6
Difficulty: Medium
Topic: Reason for TIME_WAIT

Why does the end that closes first wait in TIME_WAIT before the connection disappears?

A. To measure the round trip
B. To free the port at once
C. To reopen the connection sooner
D. The last ACK may be lost

Answer: D

Explanation: If the final ACK is lost, the other end resends its FIN. The waiting end must still be there to acknowledge it again.

### CN - MCQ - 10.2.7
Difficulty: Medium
Topic: Header length from the offset

The data offset field of a TCP header holds 8, counted in 32-bit words. How long is the header in bytes?

A. 8
B. 20
C. 32
D. 64

Answer: C

Explanation: Each word is 4 bytes, so 8 words are 8 × 4 = 32 bytes.

### CN - MCQ - 10.2.8
Difficulty: Medium
Topic: Which job needs TCP most

Which job needs TCP's guarantees more, a file download or a live voice call?

A. Neither
B. The file download
C. The live voice call
D. Both equally

Answer: B

Explanation: A file is wrong if any byte is missing, so it needs complete, ordered delivery. A voice call prefers a small gap to a delay.

### CN - MCQ - 10.2.9
Difficulty: Easy
Topic: What SACK adds

What does a selective acknowledgement add to a normal TCP acknowledgement?

A. Out-of-order ranges
B. A copy of the data
C. A new window size
D. The connection's state

Answer: A

Explanation: A SACK block list shows blocks of bytes that arrived beyond the gap, so the sender knows exactly what is missing.

### CN - MCQ - 10.2.10
Difficulty: Hard
Topic: Arrival time of the first data

The round-trip time is 40 ms, with 20 ms each way. A client sends a SYN at time 0 and sends its first data together with the final handshake ACK as soon as the SYN-ACK arrives. When does the server receive that data?

A. 100 ms
B. 80 ms
C. 60 ms
D. 40 ms

Answer: C

Explanation: The SYN-ACK reaches the client at 40 ms. The data then needs another 20 ms to reach the server, so it arrives at 60 ms.

### CN - MCQ - 10.2.11
Difficulty: Easy
Topic: Meaning of the acknowledgement number

What does the acknowledgement number in a TCP segment mean?

A. The next byte expected
B. The last byte sent
C. The number of segments lost
D. The size of the window

Answer: A

Explanation: The receiver reports the number of the next byte it wants. Everything before it has arrived.

### CN - MCQ - 10.2.12
Difficulty: Medium
Topic: Skipping retransmitted segments

Why does TCP not use a round-trip sample from a segment that was retransmitted?

A. The timer stops working
B. The acknowledged copy is unclear
C. Retransmitted segments are slower to arrive
D. The window shrinks to zero

Answer: B

Explanation: An acknowledgement for a resent segment might answer the original or the copy. The sample could be badly wrong, so it is ignored.

### CN - MCQ - 10.2.13
Difficulty: Easy
Topic: State after sending a SYN

In which state is a client right after it sends its SYN?

A. FIN_WAIT_1
B. SYN_SENT
C. CLOSE_WAIT
D. LISTEN

Answer: B

Explanation: The client has sent a SYN and is waiting for the server's SYN-ACK, which is the SYN_SENT state.

### CN - MCQ - 10.2.14
Difficulty: Easy
Topic: Flag that ends a direction

Which flag does a TCP end send when it has finished sending data?

A. URG
B. RST
C. SYN
D. FIN

Answer: D

Explanation: A FIN says that the sender has no more data to send in that direction.

### CN - MCQ - 10.2.15
Difficulty: Medium
Topic: Why duplicates hint at loss

Why does a duplicate acknowledgement suggest a segment was lost?

A. The sender sent the data twice
B. The link changed speed
C. The receiver ran out of memory
D. A later segment arrived

Answer: D

Explanation: A receiver repeats its last acknowledgement when a segment arrives after a missing one. That repeated number points at the gap.

### CN - MCQ - 10.2.16
Difficulty: Hard
Topic: Ranges to retransmit with SACK

A receiver holds bytes 0 to 999, 2,000 to 2,999 and 4,000 to 4,999. It sends an acknowledgement of 1,000 with SACK blocks for the other two ranges. Which ranges must the sender retransmit?

A. 1,000–1,999 and 3,000–3,999
B. 2,000–2,999 and 4,000–4,999
C. 1,000 to 4,999 as a single range
D. 0–999 and 2,000–2,999

Answer: A

Explanation: The SACK blocks show which ranges arrived. The holes are the bytes between them, 1,000 to 1,999 and 3,000 to 3,999.

### CN - MCQ - 10.2.17
Difficulty: Easy
Topic: State of a working connection

Which state is a connection in while both ends are exchanging data?

A. LISTEN
B. ESTABLISHED
C. SYN_RCVD
D. TIME_WAIT

Answer: B

Explanation: After the handshake completes, both ends are in ESTABLISHED and can send data.

### CN - MCQ - 10.2.18
Difficulty: Easy
Topic: Purpose of the window field

What is the TCP window field used for?

A. To number the bytes in the stream
B. To mark the last segment of a message
C. To name the receiving program
D. To limit what the sender sends

Answer: D

Explanation: The receiver advertises how much buffer space it has, which stops the sender from overrunning it.

### CN - MCQ - 10.2.19
Difficulty: Medium
Topic: Why a third segment

Why is the third segment of the handshake needed?

A. To confirm the server's number
B. To carry the port number
C. To close the connection
D. To announce the receiver's window size

Answer: A

Explanation: The server sent its own starting number in the SYN-ACK. The client's final ACK tells the server that this number was received.

### CN - MCQ - 10.2.20
Difficulty: Medium
Topic: Why SACK helps with many losses

Why does SACK help when several segments in one window are lost?

A. The receiver stores nothing
B. The window becomes larger
C. The sender repairs each gap
D. Acknowledgements need no numbers

Answer: C

Explanation: A plain acknowledgement reveals only the first gap. SACK reports every gap, so the sender repairs them all without resending data that arrived.

### CN - MCQ - 10.2.21
Difficulty: Medium
Topic: Next sequence number

A segment with sequence number 2,000 carries 300 bytes of data. What sequence number does the next segment have?

A. 2,301
B. 2,300
C. 2,299
D. 2,000

Answer: B

Explanation: The segment covers bytes 2,000 to 2,299, so the next byte is 2,300.

### CN - MCQ - 10.2.22
Difficulty: Hard
Topic: Sockets in TIME_WAIT

A client closes 1,000 connections every second, and each stays in TIME_WAIT for 60 s. About how many sockets are in TIME_WAIT in steady state?

A. 60,000
B. 30,000
C. 6,000
D. 1,000

Answer: A

Explanation: Each second adds 1,000 sockets, and each one stays for 60 s. In steady state about 1,000 × 60 = 60,000 are waiting at any moment.

### CN - MCQ - 10.2.23
Difficulty: Easy
Topic: Meaning of a byte stream

TCP gives the application a byte stream. What does this mean?

A. Every message has its own header
B. Each write is sent as one packet
C. The data is sent in fixed blocks
D. No message boundaries are kept

Answer: D

Explanation: TCP delivers bytes in order but does not remember where each write began or ended, so the receiver may read them in different-sized pieces.

### CN - MCQ - 10.2.24
Difficulty: Easy
Topic: First segment of the handshake

Which segment starts the three-way handshake?

A. A SYN from the client
B. A data segment
C. A FIN from the client
D. A SYN-ACK from the server

Answer: A

Explanation: The client opens the connection by sending a SYN.

### CN - MCQ - 10.2.25
Difficulty: Hard
Topic: Duplicate ACKs from one loss

A sender sends segments 1 to 5 and segment 2 is lost. Segments 1, 3, 4 and 5 arrive. How many duplicate acknowledgements does the receiver send?

A. 1
B. 2
C. 3
D. 4

Answer: C

Explanation: Segment 1 gets a normal acknowledgement. Each of segments 3, 4 and 5 arrives with segment 2 still missing, so each triggers a duplicate acknowledgement: 3 in total.

### CN - MCQ - 10.2.26
Difficulty: Easy
Topic: Meaning of connection-oriented

Why is TCP called connection-oriented?

A. It uses one cable
B. It reserves a path through routers
C. It needs no addresses
D. Both ends keep state about it

Answer: D

Explanation: TCP's connection is a record kept at the two end hosts, such as sequence numbers and the window. The network between them knows nothing of it.

### CN - MCQ - 10.2.27
Difficulty: Medium
Topic: State after receiving a FIN

A server receives a FIN from the client but its program has not yet closed the socket. Which state is the server in?

A. LAST_ACK
B. TIME_WAIT
C. CLOSE_WAIT
D. FIN_WAIT_2

Answer: C

Explanation: The server has acknowledged the client's FIN and is waiting for its own program to close, which is CLOSE_WAIT.

### CN - MCQ - 10.2.28
Difficulty: Easy
Topic: Flag that opens a connection

Which TCP flag is set in the first segment of a new connection?

A. SYN
B. FIN
C. PSH
D. RST

Answer: A

Explanation: A client starts a connection by sending a segment with the SYN flag set.

### CN - MCQ - 10.2.29
Difficulty: Medium
Topic: Why bytes are numbered

Why does TCP number bytes instead of segments?

A. Segments have no headers
B. Bytes are easier to count
C. Routers need byte numbers
D. Data may be repacked

Answer: D

Explanation: A retransmission may repackage the data into different segments. Byte numbers stay meaningful however the data is divided.

### CN - MCQ - 10.2.30
Difficulty: Medium
Topic: Acknowledging the SYN

A client's SYN carries the initial sequence number 1,000. What acknowledgement number does the server's SYN-ACK carry?

A. 1,002
B. 1,001
C. 1,000
D. 999

Answer: B

Explanation: A SYN uses up one sequence number, so the next number the server expects is 1,001.
