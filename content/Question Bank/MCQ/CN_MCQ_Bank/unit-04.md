# Unit 4: Data Link Layer & Reliable Transmission

## Set 1

### CN - MCQ - 4.1.1
Difficulty: Medium
Topic: Why windows raise utilisation

Why does allowing a window of several frames raise utilisation on a long link?

A. Frames become shorter as the window grows
B. Acknowledgements are no longer needed
C. Several frames are in flight at once
D. Each frame travels faster along the link

Answer: C

Explanation: The sender keeps transmitting while earlier frames are still being acknowledged, so the link is not idle during the round trip.

### CN - MCQ - 4.1.2
Difficulty: Easy
Topic: Job of the link layer

Which job belongs to the data link layer rather than to the network layer?

A. Choosing the route across several networks
B. Turning bits into electrical signals
C. Delivering data to the right program
D. Delivering data between two neighbours

Answer: D

Explanation: The data link layer moves a frame across one link between two directly connected devices. Choosing a route across networks belongs to the network layer.

### CN - MCQ - 4.1.3
Difficulty: Medium
Topic: Frames resent by Go-Back-N

A Go-Back-N sender has sent frames 0 to 5. Frame 2 is lost and the receiver discards frames 3, 4 and 5. After the timeout, how many frames does the sender retransmit?

A. 6
B. 4
C. 3
D. 1

Answer: B

Explanation: Go-Back-N goes back to the first unacknowledged frame and resends everything after it. That is frames 2, 3, 4 and 5, which is 4 frames.

### CN - MCQ - 4.1.4
Difficulty: Easy
Topic: Hamming distance of two words

The codewords 10110 and 10011 are compared. What is the Hamming distance between them?

A. 1
B. 2
C. 3
D. 4

Answer: B

Explanation: The Hamming distance is the number of positions where the words differ. Here the third and fifth bits differ, so the distance is 2.

### CN - MCQ - 4.1.5
Difficulty: Easy
Topic: What makes ARQ resend a frame

In an ARQ scheme, what makes the sender transmit the same frame again?

A. A NACK or an expired timer
B. A positive acknowledgement of that frame
C. The receiver's buffer becoming empty
D. A change in the link speed

Answer: A

Explanation: The sender resends when the receiver reports a bad frame with a negative acknowledgement, or when no acknowledgement arrives before its timer runs out.

### CN - MCQ - 4.1.6
Difficulty: Medium
Topic: Meaning of a zero CRC remainder

A receiver divides a received frame by the same generator as the sender and gets remainder 0. What does this show?

A. No error can have occurred
B. The generator was chosen wrongly
C. The frame has been corrected
D. No error was detected

Answer: D

Explanation: A zero remainder means the frame is consistent with the check value, so the CRC found no error. A few corrupted frames can still give zero, so it shows detection and not certainty.

### CN - MCQ - 4.1.7
Difficulty: Easy
Topic: Need to mark frame boundaries

Why must the link layer mark where each frame begins and ends?

A. Bits arrive as one unbroken stream
B. Frames must start with the address
C. The sender runs faster than the receiver
D. Each bit must be checked separately

Answer: A

Explanation: The physical layer delivers a continuous stream of bits with no gaps, so the receiver needs markers to know where one frame stops and the next starts.

### CN - MCQ - 4.1.8
Difficulty: Hard
Topic: Window gap between two protocols

Sequence numbers are 3 bits long. By how many frames is the largest Go-Back-N window bigger than the largest Selective Repeat window?

A. 7
B. 4
C. 3
D. 1

Answer: C

Explanation: Three bits give 8 sequence numbers. Go-Back-N can use a window of 8 − 1 = 7, and Selective Repeat only half the numbers, which is 4. The difference is 7 − 4 = 3.

### CN - MCQ - 4.1.9
Difficulty: Medium
Topic: Even parity word

Even parity is used on the 7 data bits 1011001, with the parity bit added at the end. Which 8-bit word is sent?

A. 10110011
B. 10110000
C. 10110100
D. 10110010

Answer: D

Explanation: The data 1011001 has four 1s, which is already an even number. The parity bit must therefore be 0, giving 10110010.

### CN - MCQ - 4.1.10
Difficulty: Hard
Topic: Stop-and-wait utilisation

A stop-and-wait sender transmits 1,000-byte frames on a 4 Mbps link whose one-way propagation delay is 9 ms. Ignore the time to send acknowledgements. What is the link utilisation?

A. 5%
B. 10%
C. 18%
D. 50%

Answer: B

Explanation: A frame takes 8,000 ÷ 4,000,000 = 2 ms to send, and the round trip is 18 ms. The sender is busy 2 ms out of every 2 + 18 = 20 ms, which is 10 per cent.

## Set 2

### CN - MCQ - 4.2.1
Difficulty: Medium
Topic: What a timer catches

Why is a sender timer needed even when the receiver sends NACKs?

A. NACKs are not allowed on a link
B. A lost frame gives no NACK
C. NACKs travel faster than frames
D. Timers keep frames from growing

Answer: B

Explanation: If a frame vanishes completely the receiver never sees it, so it cannot send a NACK. The timer expiring is the only sign the sender gets.

### CN - MCQ - 4.2.2
Difficulty: Hard
Topic: Computing a CRC remainder

The data 1101 is protected with the generator 1011. The sender appends three zeros, divides by the generator using XOR, and keeps the remainder. What is the CRC?

A. 010
B. 011
C. 110
D. 001

Answer: D

Explanation: Dividing 1101000 by 1011 with XOR leaves the remainder 001. The sender transmits the data followed by it, which is 1101001.

### CN - MCQ - 4.2.3
Difficulty: Hard
Topic: Total sends in Go-Back-N

A Go-Back-N sender with a window of 8 sends frames 0 to 7. Frame 3 is lost and frames 4 to 7 are discarded. After one timeout and a clean resend, how many frame transmissions were made in total?

A. 9
B. 12
C. 13
D. 16

Answer: C

Explanation: The first round sends 8 frames. The resend starts at frame 3 and covers frames 3 to 7, which is 5 more, giving 8 + 5 = 13.

### CN - MCQ - 4.2.4
Difficulty: Easy
Topic: Receiver action on an escape byte

In byte stuffing, the sender inserts an escape byte before any data byte that looks like the flag. What does the receiver do with the escape byte?

A. Treats it as the end of the frame
B. Asks the sender to resend the frame
C. Keeps it as part of the data
D. Drops it and keeps the next byte

Answer: D

Explanation: The escape byte only warns the receiver that the next byte is data. The receiver discards the escape byte and passes the following byte on unchanged.

### CN - MCQ - 4.2.5
Difficulty: Medium
Topic: Extra bits from bit stuffing

A payload of 100 bits, all 1s, is sent with bit stuffing that inserts a 0 after every five consecutive 1s. How many extra bits are inserted?

A. 5
B. 10
C. 20
D. 25

Answer: C

Explanation: The payload holds 100 ÷ 5 = 20 groups of five 1s. A 0 is inserted after each group, so 20 extra bits are sent.

### CN - MCQ - 4.2.6
Difficulty: Medium
Topic: Errors a code can correct

A code has a minimum Hamming distance of 5. How many bit errors can it always correct?

A. 4
B. 3
C. 2
D. 1

Answer: C

Explanation: A code corrects up to (d - 1) ÷ 2 errors, rounded down. For d = 5 that is (5 − 1) ÷ 2 = 2.

### CN - MCQ - 4.2.7
Difficulty: Medium
Topic: Reading a cumulative acknowledgement

In Go-Back-N, an acknowledgement numbered 5 means the receiver expects frame 5 next. What does this tell the sender?

A. Frames up to 4 arrived in order
B. Frame 5 arrived correctly
C. Just frame 4 arrived
D. Frames 0 to 5 were lost in transit

Answer: A

Explanation: A cumulative acknowledgement covers every frame before the number it carries. Number 5 therefore confirms frames up to 4.

### CN - MCQ - 4.2.8
Difficulty: Easy
Topic: Why a sender keeps copies

Why does an ARQ sender keep a copy of each frame until it is acknowledged?

A. It may have to send the frame again
B. The receiver asks for the frame twice
C. The cable needs time to clear
D. The frame must be checked by the sender

Answer: A

Explanation: If the frame is damaged or lost, the sender needs the original to retransmit. It can free the copy only after the acknowledgement arrives.

### CN - MCQ - 4.2.9
Difficulty: Hard
Topic: Ones'-complement checksum

A checksum uses 8-bit words and ones'-complement addition: add the words, wrap any carry back into the sum, then invert every bit. What is the checksum of the words 10110110 and 01110101?

A. 11010100
B. 11010011
C. 00101011
D. 00101100

Answer: B

Explanation: The words add to 100101011, which has a carry out of the 8 bits. Wrapping it gives 00101011 + 1 = 00101100, and inverting every bit gives 11010011.

### CN - MCQ - 4.2.10
Difficulty: Medium
Topic: What a parity bit misses

A single even-parity bit protects a block of data. Which damage can it fail to notice?

A. Three flipped bits
B. An even number of flipped bits
C. A single flipped bit anywhere in the word
D. A flipped parity bit

Answer: B

Explanation: Each flipped bit changes the count of 1s by one. Two flips change it twice and restore the original parity, so the error goes unnoticed.

### CN - MCQ - 4.2.11
Difficulty: Easy
Topic: Receiver buffers in Selective Repeat

Why does a Selective Repeat receiver need buffers?

A. To keep a log of all damaged frames
B. To slow down the sender
C. To hold frames that arrive early
D. To copy every frame twice

Answer: C

Explanation: Selective Repeat accepts frames that arrive after a gap. They must be kept until the missing frame comes so the data can be delivered in order.

### CN - MCQ - 4.2.12
Difficulty: Medium
Topic: Window moving forward

A window of 4 frames has frames 0 to 3 outstanding. An acknowledgement arrives covering frames 0 and 1. Which new frames can the sender now transmit?

A. Frame 4
B. Frames 2 and 3
C. Frames 4, 5 and 6
D. Frames 4 and 5

Answer: D

Explanation: Two frames have been acknowledged, so the window slides forward by two. The sender keeps 4 outstanding by adding frames 4 and 5.

### CN - MCQ - 4.2.13
Difficulty: Medium
Topic: Bursts caught by a CRC

A CRC has 16 check bits. Which errors is it guaranteed to detect?

A. Errors in the first 16 bits alone
B. Any burst shorter than 8 bits
C. Any error of any size
D. Any burst of 16 bits or fewer

Answer: D

Explanation: A CRC with n check bits detects every burst of n bits or fewer, which is why it suits noisy links where errors come in clusters.

### CN - MCQ - 4.2.14
Difficulty: Medium
Topic: Result of bit stuffing

A sender inserts a 0 after every five consecutive 1s. What does it send for the data bits 0111110111?

A. 0111110111
B. 01111100111
C. 01111110111
D. 01111010111

Answer: B

Explanation: The data contains five 1s in a row after the first bit, so a 0 is inserted straight after them. The result is 0111110 followed by 0111, which is 01111100111.

### CN - MCQ - 4.2.15
Difficulty: Medium
Topic: Lost acknowledgement

In stop-and-wait ARQ, the receiver gets a frame correctly but its acknowledgement is lost. What happens next?

A. The sender assumes the frame arrived
B. The receiver resends the ACK without being asked
C. Both ends restart the whole transfer
D. Sender resends; receiver drops the repeat

Answer: D

Explanation: The sender times out and sends the frame again. The sequence number lets the receiver recognise it as a duplicate, discard it and acknowledge once more.

### CN - MCQ - 4.2.16
Difficulty: Easy
Topic: Idea of a sliding window

What is the main idea of a sliding-window protocol?

A. Keep several frames outstanding at once
B. Wait for an acknowledgement after every frame
C. Make each frame cross the link faster
D. Send each frame twice for safety

Answer: A

Explanation: The sender may transmit a window of frames before waiting for acknowledgements. As acknowledgements arrive the window moves forward.

### CN - MCQ - 4.2.17
Difficulty: Medium
Topic: Frames resent by Selective Repeat

A Selective Repeat sender sends frames 3 to 7. Frame 3 is lost and frames 4 to 7 arrive intact. How many frames does it resend?

A. 5
B. 4
C. 2
D. 1

Answer: D

Explanation: The receiver stored frames 4 to 7 and acknowledged them individually. Only the lost frame 3 has to be sent again.

### CN - MCQ - 4.2.18
Difficulty: Easy
Topic: Meaning of a positive acknowledgement

In ARQ, what does a positive acknowledgement tell the sender?

A. The receiver's buffer is empty
B. The frame arrived correctly
C. The link has been repaired
D. The frame must be sent again

Answer: B

Explanation: A positive acknowledgement is the receiver's way of saying it got the frame intact, so the sender can move on.

### CN - MCQ - 4.2.19
Difficulty: Easy
Topic: Check bits from a generator

A CRC generator has 9 bits, which means it is a polynomial of degree 8. How many check bits does the sender append?

A. 16
B. 9
C. 8
D. 4

Answer: C

Explanation: A generator of degree n gives a remainder of n bits. A 9-bit generator is degree 8, so 8 check bits are appended.

### CN - MCQ - 4.2.20
Difficulty: Easy
Topic: Out-of-order frame in Go-Back-N

In Go-Back-N, how does the receiver treat a frame that arrives out of order?

A. It discards the frame
B. It stores the frame for later
C. It corrects the frame
D. It delivers the frame at once

Answer: A

Explanation: Go-Back-N receivers accept frames only in order. A frame that arrives after a gap is discarded, and the sender will resend it later.

### CN - MCQ - 4.2.21
Difficulty: Medium
Topic: Why links need flow control

Why does a link need some form of flow control?

A. Frames would otherwise arrive in the wrong order
B. Addresses would otherwise be repeated on a link
C. A fast sender could overwhelm a slow receiver
D. The cable would otherwise carry too much power

Answer: C

Explanation: If the sender transmits faster than the receiver can process frames, the receiver's buffer overflows and frames are lost. Flow control makes the sender match the receiver's pace.

### CN - MCQ - 4.2.22
Difficulty: Easy
Topic: Why one bit is enough

Why can stop-and-wait ARQ get by with a 1-bit sequence number?

A. Frames are one bit long on this link
B. Acknowledgements cannot be lost on a link
C. The link cannot lose any frame
D. At most one frame is outstanding

Answer: D

Explanation: The receiver only has to tell the awaited frame from a repeat of the one it just accepted. Two possibilities need one bit.

### CN - MCQ - 4.2.23
Difficulty: Easy
Topic: Meaning of a parity mismatch

A receiver checks even parity on a received word and finds an odd number of 1s. What does this tell it?

A. No bits changed
B. Exactly one bit changed
C. An odd number of bits changed
D. Every bit in the word has flipped

Answer: C

Explanation: The sender made the number of 1s even. An odd count means the damage flipped an odd number of bits, so the word is corrupt.

### CN - MCQ - 4.2.24
Difficulty: Easy
Topic: What the link layer adds

What does the data link layer add around a packet before sending it on a link?

A. A header and trailer for that link
B. A new signal strength for the cable
C. A route to the final destination
D. A copy of every earlier packet

Answer: A

Explanation: The link layer wraps the packet in a frame with a header and trailer that are used only on that one link.

### CN - MCQ - 4.2.25
Difficulty: Easy
Topic: Recovering from a noisy link

A link between two devices is noisy and damages some frames. Which link-layer service helps recover from this?

A. Choosing a longer route
B. Error checks plus resending
C. Reserving bandwidth for each frame
D. Adding a port number to each frame

Answer: B

Explanation: Error detection lets the receiver notice damaged frames, and retransmission lets the sender supply a good copy.

### CN - MCQ - 4.2.26
Difficulty: Hard
Topic: Hamming codeword for 1011

A Hamming(7,4) code places check bits at positions 1, 2 and 4, and the data bits 1011 at positions 3, 5, 6 and 7. Each check bit gives even parity over the positions it covers. Which codeword is sent?

A. 0110011
B. 1011010
C. 1100110
D. 0111001

Answer: A

Explanation: Check bit 1 covers positions 1, 3, 5, 7 (data 1, 0, 1) and is 0. Check bit 2 covers positions 2, 3, 6, 7 (data 1, 1, 1) and is 1. Check bit 4 covers positions 4, 5, 6, 7 (data 0, 1, 1) and is 0, giving 0110011.

### CN - MCQ - 4.2.27
Difficulty: Easy
Topic: Locating the flipped bit

In a Hamming code, a receiver computes the syndrome 101, which is 5 in decimal. Which bit position is wrong?

A. 7
B. 5
C. 3
D. 1

Answer: B

Explanation: In a Hamming code the syndrome, read as a binary number, is the position of the single flipped bit. Here it is position 5.

### CN - MCQ - 4.2.28
Difficulty: Medium
Topic: Frames needed to fill the link

A frame takes 1 ms to transmit and the round-trip time is 9 ms. How many frames must the sender be allowed to have outstanding to keep the link busy?

A. 11
B. 10
C. 9
D. 5

Answer: B

Explanation: One frame is sent in 1 ms and then the sender must wait for the whole cycle of 1 + 9 = 10 ms before the first acknowledgement returns. Sending a frame every millisecond fills that time with 10 frames.

### CN - MCQ - 4.2.29
Difficulty: Hard
Topic: Frame time for half utilisation

A stop-and-wait link has a round-trip time of 20 ms, and acknowledgement time is negligible. How long must a frame take to transmit for the utilisation to be 50 per cent?

A. 60 ms
B. 40 ms
C. 20 ms
D. 10 ms

Answer: C

Explanation: Utilisation is transmit time divided by transmit time plus round trip. For 50 per cent the two must be equal, so the frame must take 20 ms to transmit.

### CN - MCQ - 4.2.30
Difficulty: Hard
Topic: Danger of too large a window

A Selective Repeat link uses 3-bit sequence numbers with a window of 5. What can go wrong?

A. An old repeated frame may be taken as new
B. The receiver can no longer buffer frames
C. Acknowledgements travel in the wrong direction
D. The sender runs out of timers

Answer: A

Explanation: With only 8 numbers, the receiver's old and new windows overlap after wrap-around. A late repeat of an old frame can then carry a number the receiver expects, and be accepted as new data.
