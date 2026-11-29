# Unit 11: Congestion Control & Network Performance

## Set 1

### CN - MCQ - 11.1.1
Difficulty: Medium
Topic: Tahoe after three duplicate ACKs

On three duplicate ACKs, what does TCP Tahoe do with its window?

A. Halves it and carries on sending
B. Leaves it unchanged
C. Falls back to one segment
D. Doubles it

Answer: C

Explanation: Tahoe treats any loss as a serious signal. It sets the window back to one segment and restarts slow start.

### CN - MCQ - 11.1.2
Difficulty: Easy
Topic: Flow control versus congestion control

Which statement correctly separates flow control from congestion control?

A. Flow control protects the receiver
B. They both protect the sender
C. Flow control protects the routers
D. Congestion control protects the receiver

Answer: A

Explanation: Flow control stops a fast sender from overrunning a slow receiver. Congestion control stops senders from overloading the network between them.

### CN - MCQ - 11.1.3
Difficulty: Medium
Topic: How BBR differs

How does BBR choose its sending rate differently from loss-based algorithms?

A. It copies the receiver's window
B. It uses a fixed rate
C. It waits for packet loss
D. It measures path capacity

Answer: D

Explanation: BBR measures the bottleneck bandwidth and the minimum round-trip time and aims to keep about one bandwidth-delay product in flight, without waiting for losses.

### CN - MCQ - 11.1.4
Difficulty: Medium
Topic: Window after slow start

A sender starts slow start with a window of 1 segment, and the window doubles every round trip with no loss. What is the window after 4 round trips?

A. 32
B. 16
C. 8
D. 4

Answer: B

Explanation: The window goes 1, 2, 4, 8, 16 over the four round trips, so it is 16 segments.

### CN - MCQ - 11.1.5
Difficulty: Easy
Topic: Cause of congestion

What causes congestion in a network?

A. Routers with too many ports
B. Hosts using different addresses
C. Arrivals beyond the link rate
D. Packets that are too small

Answer: C

Explanation: When packets arrive at a router faster than its outgoing link can send them, the queue grows and eventually overflows.

### CN - MCQ - 11.1.6
Difficulty: Easy
Topic: What AIMD does on loss

In AIMD, what happens to the window when a loss is detected?

A. It is cut in half
B. It is doubled
C. It is set to zero
D. It stays the same

Answer: A

Explanation: AIMD adds a little to the window while all is well and multiplies it by one half on loss.

### CN - MCQ - 11.1.7
Difficulty: Medium
Topic: Why a big buffer slows traffic

Why can a very large router buffer make a connection feel slower?

A. Packets wait in a long queue
B. Links run at a lower speed
C. Acknowledgements are not sent
D. Packets are dropped more often

Answer: A

Explanation: A big buffer rarely drops, but a full one holds many packets ahead of each new arrival. The waiting time adds directly to the delay.

### CN - MCQ - 11.1.8
Difficulty: Easy
Topic: What ECN lets a router do

Instead of dropping a packet in a growing queue, what can an ECN-capable router do?

A. Change its address
B. Delay the sender
C. Copy the packet
D. Mark the packet

Answer: D

Explanation: The router sets a congestion mark in the packet header. The receiver echoes it and the sender slows down without any data being lost.

### CN - MCQ - 11.1.9
Difficulty: Hard
Topic: Window to fill a link

A link runs at 100 Mbps and the round-trip time is 80 ms. What window, in bytes, lets one connection fill the link?

A. 100,000
B. 800,000
C. 1,000,000
D. 8,000,000

Answer: C

Explanation: The window must equal the bandwidth-delay product: 100,000,000 × 0.08 = 8,000,000 bits, which is 1,000,000 bytes.

### CN - MCQ - 11.1.10
Difficulty: Hard
Topic: Window after seven round trips

A window starts at 1 segment, doubles every round trip until it reaches a threshold of 16, then grows by 1 segment per round trip. What is it after 7 round trips?

A. 20
B. 19
C. 18
D. 17

Answer: B

Explanation: The window reaches 16 after 4 round trips. The three remaining round trips each add 1, giving 17, 18 and 19.

## Set 2

### CN - MCQ - 11.2.1
Difficulty: Easy
Topic: Which control limits a busy link

A receiver is fast, but a link on the path is overloaded by many senders. Which control slows each sender?

A. Flow control
B. Port numbering
C. Congestion control
D. Framing

Answer: C

Explanation: The problem lies in the network, not in the receiver, so senders must slow down to protect the network. That is congestion control.

### CN - MCQ - 11.2.2
Difficulty: Easy
Topic: What the congestion window is

What does the congestion window limit?

A. The speed of the cable
B. Unacknowledged data allowed
C. The number of packets a router holds
D. The size of each packet

Answer: B

Explanation: The sender may have only that much data in flight without acknowledgement. It rises and falls with the network's condition.

### CN - MCQ - 11.2.3
Difficulty: Easy
Topic: Meaning of bufferbloat

What is bufferbloat?

A. A buffer that loses packets
B. Packets too large for buffers
C. A router with no buffer
D. Needless queuing delay

Answer: D

Explanation: Very large buffers fill up under load and hold packets in long queues. This adds delay without improving throughput.

### CN - MCQ - 11.2.4
Difficulty: Medium
Topic: Window after a fast loss

A Reno sender with a window of 20 segments sees three duplicate ACKs. What is its window after cutting it in half?

A. 5
B. 10
C. 15
D. 19

Answer: B

Explanation: Multiplicative decrease halves the window, and 20 ÷ 2 = 10 segments.

### CN - MCQ - 11.2.5
Difficulty: Easy
Topic: Congestion collapse

What is congestion collapse?

A. Busy links, little goodput
B. Links run faster than expected
C. Hosts forget their addresses
D. Routers lose power

Answer: A

Explanation: When overload causes drops and retransmissions, the links stay full of repeated data. Useful throughput falls to a fraction of the capacity.

### CN - MCQ - 11.2.6
Difficulty: Easy
Topic: Throughput from the window

A sender's throughput is roughly its window divided by what?

A. The round-trip time
B. The number of routers
C. The packet size
D. The port number

Answer: A

Explanation: One window of data is delivered per round trip, so throughput is about window divided by RTT.

### CN - MCQ - 11.2.7
Difficulty: Easy
Topic: Where drops happen

Where are packets usually dropped when a network is congested?

A. On the cable itself
B. At the receiver's screen
C. In the sender's program
D. In full router queues

Answer: D

Explanation: A router's queue has limited space. When it is full, newly arriving packets are discarded.

### CN - MCQ - 11.2.8
Difficulty: Easy
Topic: Why slow start has its name

Why is slow start called slow?

A. It sends one packet per minute
B. It waits for the cable to warm up
C. It reuses old routes
D. It starts with a small window

Answer: D

Explanation: The sender begins with a window of one or a few segments and grows it step by step. Despite the name, the growth is exponential.

### CN - MCQ - 11.2.9
Difficulty: Hard
Topic: Delay of a full buffer

A router's buffer holds 500 packets of 1,500 bytes each, and its link runs at 12 Mbps. How long does a packet wait if the buffer is full?

A. 2 s
B. 1 s
C. 0.5 s
D. 0.25 s

Answer: C

Explanation: The buffer holds 500 × 12,000 bits = 6,000,000 bits. Sending it at 12 Mbps takes 6,000,000 ÷ 12,000,000 = 0.5 s.

### CN - MCQ - 11.2.10
Difficulty: Hard
Topic: Time to regrow the window

After a loss the window is 10 segments and grows by 1 segment per round trip. The round trip is 50 ms. How long until it is back at 20 segments?

A. 2,000 ms
B. 1,000 ms
C. 500 ms
D. 200 ms

Answer: C

Explanation: It needs 20 − 10 = 10 round trips. At 50 ms each that takes 500 ms.

### CN - MCQ - 11.2.11
Difficulty: Medium
Topic: Which signal is worse

Which signal suggests heavier congestion, a timeout or three duplicate ACKs?

A. Neither says anything
B. Three duplicate ACKs
C. They mean the same
D. A timeout

Answer: D

Explanation: Duplicate ACKs show that later segments are still getting through. A timeout means nothing came back, so the situation is worse.

### CN - MCQ - 11.2.12
Difficulty: Easy
Topic: Who the receive window protects

Whom does the receiver's advertised window protect?

A. The receiver
B. The routers
C. The cables
D. The sender's disk

Answer: A

Explanation: The advertised window stops the sender from sending more than the receiver has room to hold.

### CN - MCQ - 11.2.13
Difficulty: Medium
Topic: Why resending makes it worse

Why can retransmitting lost packets make congestion worse?

A. Routers ignore resent packets
B. Retransmitted packets are larger
C. Extra copies add to the load
D. Links shut down after resends

Answer: C

Explanation: Resending adds more traffic to links that are already overloaded, which causes yet more drops.

### CN - MCQ - 11.2.14
Difficulty: Medium
Topic: Which control limits a slow receiver

A fast sender is connected through an empty network to a slow receiver. Which control limits the sender?

A. Addressing
B. Congestion control
C. Flow control
D. Routing

Answer: C

Explanation: The network is free, so only the receiver's ability to keep up limits the sender. That is flow control.

### CN - MCQ - 11.2.15
Difficulty: Easy
Topic: Who sets an ECN mark

Which device sets the congestion mark in ECN?

A. A congested router
B. The receiver's disk
C. The destination's disk
D. The sender's program

Answer: A

Explanation: A router that sees its queue growing sets a bit in the packet header instead of dropping it.

### CN - MCQ - 11.2.16
Difficulty: Medium
Topic: Effect of a longer round trip

A sender's window stays the same but the round-trip time doubles. What happens to its throughput?

A. It halves
B. It stays the same
C. It falls to zero
D. It doubles

Answer: A

Explanation: Throughput is window divided by round-trip time, so doubling the round trip halves the throughput.

### CN - MCQ - 11.2.17
Difficulty: Medium
Topic: Trade-off of a deep buffer

What does a deep buffer trade away?

A. More loss and less delay
B. Speed given up for security
C. Cost given up for range
D. Less loss, more delay

Answer: D

Explanation: A deep buffer absorbs bursts without dropping, but each packet may wait a long time in the queue.

### CN - MCQ - 11.2.18
Difficulty: Hard
Topic: Data BBR keeps in flight

BBR measures a bottleneck of 20 Mbps and a minimum round-trip time of 40 ms. How many bytes does it aim to keep in flight?

A. 10,000
B. 50,000
C. 100,000
D. 800,000

Answer: C

Explanation: The bandwidth-delay product is 20,000,000 × 0.04 = 800,000 bits, which is 100,000 bytes.

### CN - MCQ - 11.2.19
Difficulty: Medium
Topic: Growth in congestion avoidance

How much does the window grow per round trip in congestion avoidance?

A. About one segment
B. It halves
C. It doubles
D. It stays constant

Answer: A

Explanation: Past the threshold, growth is linear. Each round trip adds about one segment.

### CN - MCQ - 11.2.20
Difficulty: Medium
Topic: Reaction to an ECN echo

A sender receives an acknowledgement echoing an ECN mark. What does it do?

A. Closes the connection
B. Opens a new connection
C. Resends the last packet
D. Cuts its window

Answer: D

Explanation: The mark means the path is congested. The sender cuts its window just as it would after a loss, but without resending.

### CN - MCQ - 11.2.21
Difficulty: Hard
Topic: Round trips to regain the threshold

A Tahoe sender with a window of 16 segments suffers a loss. The threshold becomes 8 and the window restarts at 1 with slow start. After how many round trips does the window reach 8?

A. 2
B. 3
C. 4
D. 8

Answer: B

Explanation: Slow start doubles the window each round trip: 1, 2, 4, 8. It reaches the threshold of 8 after 3 round trips.

### CN - MCQ - 11.2.22
Difficulty: Medium
Topic: Window after one more round trip

In slow start the window is 4 segments and every acknowledgement grows it by 1 segment. If all 4 segments are acknowledged, what is the window after this round trip?

A. 16
B. 8
C. 6
D. 5

Answer: B

Explanation: Each of the 4 acknowledgements adds 1 segment, so the window grows to 4 + 4 = 8. Slow start doubles every round trip.

### CN - MCQ - 11.2.23
Difficulty: Hard
Topic: Reaction to a timeout

A sender with a window of 24 segments suffers a timeout. TCP sets the threshold to half the window and restarts at 1 segment. What are the threshold and window now?

A. Threshold 12, window 1
B. Threshold 1, window 12
C. Threshold 24, window 1
D. Threshold 12, window 12

Answer: A

Explanation: A timeout is treated as serious congestion. The threshold becomes 24 ÷ 2 = 12 and the window returns to 1 segment.

### CN - MCQ - 11.2.24
Difficulty: Hard
Topic: Window for a fair share

Two connections share a 10 Mbps bottleneck equally and the round trip is 50 ms. What window, in bytes, lets each fill its share?

A. 125,000
B. 62,500
C. 31,250
D. 12,500

Answer: C

Explanation: Each gets 5 Mbps. The window equals 5,000,000 × 0.05 = 250,000 bits, which is 31,250 bytes.

### CN - MCQ - 11.2.25
Difficulty: Easy
Topic: What CUBIC is based on

CUBIC grows its window as a function of what?

A. The packet's size
B. The router's name
C. The sender's address
D. Time since a loss

Answer: D

Explanation: CUBIC grows quickly after a loss, flattens near the old window, and then probes beyond it, all as a cubic curve of elapsed time.

### CN - MCQ - 11.2.26
Difficulty: Easy
Topic: Which variant recovers faster

After three duplicate ACKs, which variant keeps sending at a reduced window instead of restarting at one segment?

A. Both do exactly the same
B. Tahoe
C. Neither
D. Reno

Answer: D

Explanation: Reno uses fast recovery, so it halves the window and carries on. Tahoe falls back to a window of one segment.

### CN - MCQ - 11.2.27
Difficulty: Medium
Topic: What BBR measures

Which two quantities does BBR estimate to set its rate?

A. Packet size and the port in use
B. Bottleneck rate and minimum RTT
C. Window size and the loss rate
D. Buffer size and the host address

Answer: B

Explanation: BBR multiplies the measured bottleneck bandwidth by the smallest round-trip time seen to find how much data the path can hold.

### CN - MCQ - 11.2.28
Difficulty: Medium
Topic: Why mark instead of drop

What is the advantage of ECN marking over dropping a packet?

A. The signal costs no data
B. Packets travel faster
C. Acknowledgements are not needed
D. Routers need fewer queues

Answer: A

Explanation: The sender still learns of congestion, but the marked packet is delivered, so nothing has to be resent.

### CN - MCQ - 11.2.29
Difficulty: Easy
Topic: Meaning of AIMD

What does the window do in AIMD?

A. Doubles every round trip
B. Rises slowly, drops by half
C. Drops slowly and then doubles
D. Stays fixed until loss

Answer: B

Explanation: AIMD grows the window by a fixed amount per round trip and cuts it by a fraction, usually one half, on loss.

### CN - MCQ - 11.2.30
Difficulty: Medium
Topic: Throughput from a window

A sender's window is 20,000 bytes and the round-trip time is 80 ms. About what throughput does it reach?

A. 0.2 Mbps
B. 2 Mbps
C. 20 Mbps
D. 200 Mbps

Answer: B

Explanation: It delivers 20,000 × 8 = 160,000 bits per 0.08 s, which is 2,000,000 bits per second, or 2 Mbps.
