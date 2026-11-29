# Unit 16: Networking for Modern Software Systems

## Set 1

### CN - MCQ - 16.1.1
Difficulty: Easy
Topic: Name to address step

When you type a URL and press Enter, which step turns the site's name into an IP address?

A. A TLS handshake
B. A TCP close
C. An HTTP request
D. A DNS lookup

Answer: D

Explanation: The browser must know the server's IP address before it can connect. A DNS lookup supplies it.

### CN - MCQ - 16.1.2
Difficulty: Medium
Topic: Why add jitter to retries

Why is random jitter added to the delay before a retry?

A. To spread retries out
B. To make the delay shorter
C. To skip the backoff
D. To change the server's address

Answer: A

Explanation: Clients that failed together would otherwise all retry at the same instant and overload the server again. Random delays spread them out.

### CN - MCQ - 16.1.3
Difficulty: Medium
Topic: What limits many connections

A client opens many connections to the same server address and port. What limits how many it can have open?

A. The packet size
B. The free local ports
C. The server's colour
D. The DNS cache

Answer: B

Explanation: Each connection to the same server address and port needs its own source port on the client. The usable range of local ports is limited.

### CN - MCQ - 16.1.4
Difficulty: Easy
Topic: What keep-alive lets a client do

What does keep-alive let a client do?

A. Avoid sending headers
B. Reuse a connection
C. Raise its timeouts
D. Skip the DNS lookup

Answer: B

Explanation: Keep-alive leaves the connection open after a response, so the next request avoids a new handshake.

### CN - MCQ - 16.1.5
Difficulty: Hard
Topic: Time for workers to fill up

A service has 100 worker threads and receives 50 requests per second. It calls a backend that stops answering, with a 10 s timeout. About how soon are all workers stuck?

A. 100 s
B. 10 s
C. 2 s
D. 1 s

Answer: C

Explanation: Each request holds a worker for the whole 10 s wait. Workers are taken at 50 per second, so 100 are gone after 100 ÷ 50 = 2 s.

### CN - MCQ - 16.1.6
Difficulty: Medium
Topic: Reading a name versus address symptom

A request to a service by name times out, but a request to its IP address works. Which part is the likely culprit?

A. Name resolution
B. The cable
C. The packet size
D. The server's disk

Answer: A

Explanation: The path and the server are fine, because the address works. The failing step is the lookup that turns the name into an address.

### CN - MCQ - 16.1.7
Difficulty: Easy
Topic: Key for a repeated request

A client retries a payment request after a lost reply. What lets the server recognise the repeat?

A. An idempotency key
B. A bigger buffer
C. A faster link
D. A longer timeout

Answer: A

Explanation: The client sends the same unique key with each attempt, so the server can return the first result instead of charging twice.

### CN - MCQ - 16.1.8
Difficulty: Medium
Topic: What a circuit breaker does

A circuit breaker sees many failures from a backend. What does it do next?

A. Sends twice as many calls
B. Changes the server's name
C. Doubles the timeout
D. Stops calls for a while

Answer: D

Explanation: The breaker opens and fails calls immediately for a period, which gives the struggling backend time to recover instead of piling on more load.

### CN - MCQ - 16.1.9
Difficulty: Hard
Topic: Page waiting on 100 calls

A page makes 100 backend calls in parallel and waits for all of them. Each call is slow 1% of the time, independently. About how often is the page slow?

A. 99%
B. 63%
C. 10%
D. 1%

Answer: B

Explanation: The page is fast only if all 100 calls are fast, which has probability 0.99^100 ≈ 0.37. So it is slow about 1 − 0.37 = 63% of the time.

### CN - MCQ - 16.1.10
Difficulty: Easy
Topic: Why one loss delays later data

Why does one lost packet on a TCP connection delay data that arrived after it?

A. The server crashes
B. The window becomes zero
C. Delivery must be in order
D. The cable is blocked until it clears

Answer: C

Explanation: TCP gives the application bytes in order. Later data waits in the buffer until the missing segment is retransmitted.

## Set 2

### CN - MCQ - 16.2.1
Difficulty: Easy
Topic: Why idle timeouts matter

A pooled connection sits idle and the server closes it. What happens when the client reuses it?

A. It runs faster
B. It is moved to another server
C. It reconnects without any delay
D. The request fails

Answer: D

Explanation: The client still believes the connection is open, so its next request fails on a closed connection.

### CN - MCQ - 16.2.2
Difficulty: Easy
Topic: First stop for a URL

Before asking DNS for a site's address, what does a browser check first?

A. Its own cache
B. The mail server
C. The server's disk
D. The nearest router

Answer: A

Explanation: Browsers and operating systems keep recent answers, so a name looked up recently needs no network query.

### CN - MCQ - 16.2.3
Difficulty: Medium
Topic: Retry amplification

Three layers of services each try a failing call up to 3 times. How many calls can the bottom service receive for one user request?

A. 6
B. 3
C. 27
D. 9

Answer: C

Explanation: The attempts multiply across layers: 3 × 3 × 3 = 27. This is why retries at every layer can overload a struggling service.

### CN - MCQ - 16.2.4
Difficulty: Medium
Topic: Passing the remaining deadline

A client allows 2 s in total. Service A spends 0.5 s and then calls service B. What timeout should A give B?

A. At most 1.5 s
B. A fresh 2 s
C. No timeout
D. At least 2.5 s

Answer: A

Explanation: Only 1.5 s of the client's budget remains, so waiting longer than that is wasted effort because the client will have given up.

### CN - MCQ - 16.2.5
Difficulty: Easy
Topic: Meaning of head-of-line blocking

What is head-of-line blocking?

A. Packets arrive too early
B. A stall delays those behind
C. The first packet is far too big to send
D. The queue is empty

Answer: B

Explanation: Items must be delivered in order, so one that is lost or late holds back everything queued behind it.

### CN - MCQ - 16.2.6
Difficulty: Easy
Topic: Remote calls versus local calls

How is a call to another service different from a local function call?

A. It needs no address
B. It is instant
C. It can fail
D. It cannot return data

Answer: C

Explanation: A remote call crosses a network, so it may be delayed, lost or refused, which a local call is not.

### CN - MCQ - 16.2.7
Difficulty: Hard
Topic: Running out of ports

A client opens 500 short connections per second to one server address and port. Each leaves TIME_WAIT for 60 s, and the client has 28,000 usable ports. What happens?

A. It runs without trouble
B. It runs out of ports
C. The server runs out of ports
D. The delay halves

Answer: B

Explanation: At steady state about 500 × 60 = 30,000 sockets are waiting, which is more than the 28,000 ports available. New connections start to fail.

### CN - MCQ - 16.2.8
Difficulty: Easy
Topic: Why timeouts exist

Why must every network call have a timeout?

A. A reply may not come
B. Replies are much too slow to read
C. Packets are too long
D. Servers need quiet

Answer: A

Explanation: Without a timeout a caller can wait forever on a dead server, tying up its own threads and memory.

### CN - MCQ - 16.2.9
Difficulty: Easy
Topic: What the four-tuple names

Which four values identify a connection?

A. Source and destination MAC and VLAN
B. Both addresses and both ports
C. Window, sequence, ACK and flags
D. Protocol, length, TTL and checksum

Answer: B

Explanation: A connection is identified by the source IP address and port together with the destination IP address and port.

### CN - MCQ - 16.2.10
Difficulty: Medium
Topic: Order of connection steps

For a first request to a new HTTPS site, which order do the main steps happen in?

A. DNS, TCP, TLS, then HTTP
B. TCP, DNS, HTTP, then TLS
C. TLS, TCP, DNS, then HTTP
D. HTTP, DNS, TLS, then TCP

Answer: A

Explanation: The name is resolved first, then a TCP connection is made, then TLS sets up the protection, and finally the HTTP request is sent.

### CN - MCQ - 16.2.11
Difficulty: Hard
Topic: Combined availability

Service A needs both B and C to answer each request. A, B and C are each 99.9% available. What is the combined availability?

A. 100%
B. 99.9%
C. 99.7%
D. 99.0%

Answer: C

Explanation: All three must be up together, so the availabilities multiply: 0.999 × 0.999 × 0.999 ≈ 0.997, or 99.7%.

### CN - MCQ - 16.2.12
Difficulty: Medium
Topic: Load shedding

A service can handle 100 requests per second but receives 150. It sheds the excess immediately. What share of requests is rejected?

A. None
B. Half
C. About one tenth
D. About one third

Answer: D

Explanation: The service rejects 150 − 100 = 50 requests per second, which is 50 ÷ 150, one third, so the rest are served quickly.

### CN - MCQ - 16.2.13
Difficulty: Hard
Topic: Connections beyond a limit

A server allows 4,096 open file descriptors. 50 clients each keep a pool of 100 connections to it. What happens?

A. All connections work
B. Some connections are refused
C. Latency drops
D. The clients share descriptors

Answer: B

Explanation: The clients want 50 × 100 = 5,000 connections, but the server can hold only 4,096 descriptors. Connections beyond that are refused.

### CN - MCQ - 16.2.14
Difficulty: Medium
Topic: Slow connect, fast transfer

A connection takes a long time to open, but once open, data flows quickly. What does this suggest?

A. A wrong file format
B. A slow disk on the server
C. A tiny buffer
D. Delay or loss at set-up

Answer: D

Explanation: Opening a connection depends on round trips and the first packets. Slowness there, with fast data afterwards, points at delay or loss at the start.

### CN - MCQ - 16.2.15
Difficulty: Medium
Topic: Queueing near full load

A server's utilisation climbs from 70% to 99%. What happens to waiting time?

A. It doubles exactly
B. It rises steeply
C. It stays the same
D. It falls slightly

Answer: B

Explanation: As utilisation approaches 100%, queues build without limit, so waiting time rises far faster than the load.

### CN - MCQ - 16.2.16
Difficulty: Medium
Topic: Stale discovery data

Clients cache the registry's instance list for 30 s. An instance dies. In the worst case, for how long may clients still try it?

A. One second
B. 30 seconds
C. 30 minutes
D. For no time at all

Answer: B

Explanation: A client that cached the list just before the instance died keeps using it until the cache expires.

### CN - MCQ - 16.2.17
Difficulty: Easy
Topic: Tool to follow a route

Which tool shows the routers a packet passes on its way to a server?

A. ls
B. chmod
C. mkdir
D. traceroute

Answer: D

Explanation: traceroute sends packets with growing hop limits and reports each router that answers.

### CN - MCQ - 16.2.18
Difficulty: Easy
Topic: What a bulkhead does

What does a bulkhead pattern do?

A. Separates resources
B. Doubles every timeout
C. Hides the server's address
D. Retries forever

Answer: A

Explanation: Giving each dependency its own pool means one slow dependency cannot use up the resources that others need.

### CN - MCQ - 16.2.19
Difficulty: Hard
Topic: Average of a skewed latency set

Out of 1,000 requests, 990 take 100 ms and 10 take 2,000 ms. What is the average latency?

A. 100 ms
B. 119 ms
C. 200 ms
D. 1,050 ms

Answer: B

Explanation: The total is 990 × 100 + 10 × 2,000 = 99,000 + 20,000 = 119,000 ms. Dividing by 1,000 gives 119 ms.

### CN - MCQ - 16.2.20
Difficulty: Easy
Topic: Purpose of a service registry

What is a service registry used for?

A. Storing user passwords
B. Printing logs
C. Compressing responses
D. Finding live copies

Answer: D

Explanation: Instances start, stop and move. The registry keeps the current list of where a service is running.

### CN - MCQ - 16.2.21
Difficulty: Easy
Topic: Risk of retrying a payment

A payment request times out and the client sends it again. What is the risk?

A. A double charge
B. The DNS entry is lost
C. The cable overheats
D. The price changes

Answer: A

Explanation: The first request may have succeeded with its reply lost. Without protection, the repeat is processed as a second payment.

### CN - MCQ - 16.2.22
Difficulty: Medium
Topic: Pool too small

A client's connection pool is too small for its load. What do requests do?

A. Wait for a free one
B. Use the DNS cache
C. Skip the network
D. Open unlimited connections

Answer: A

Explanation: Each request needs a connection from the pool. When all are busy, extra requests queue until one is free, which adds latency.

### CN - MCQ - 16.2.23
Difficulty: Medium
Topic: Why the first byte is slow

A first visit to a site takes much longer than a repeat visit. What is a main reason?

A. The server forgets the browser's name
B. The cable is slower at first
C. The page is bigger the first time
D. DNS and connection set-up are needed

Answer: D

Explanation: A repeat visit can reuse a cached address and an open connection. A first visit pays for the lookup, the handshake and the protection set-up.

### CN - MCQ - 16.2.24
Difficulty: Easy
Topic: Meaning of p99 latency

What does a p99 latency of 800 ms mean?

A. 99% of requests are faster
B. Requests take 800 ms on average
C. 1% of requests failed
D. 99 requests were slow

Answer: A

Explanation: The p99 is the value that 99 per cent of requests stay under. One request in a hundred is slower than 800 ms.

### CN - MCQ - 16.2.25
Difficulty: Medium
Topic: Why QUIC helps

How does QUIC reduce head-of-line blocking compared with HTTP/2 over TCP?

A. It sends data twice
B. It removes every loss from the path
C. A loss stalls one stream
D. It skips the handshake

Answer: C

Explanation: QUIC recovers losses per stream, so a missing packet delays only its own stream, while TCP holds back every stream on the connection.

### CN - MCQ - 16.2.26
Difficulty: Hard
Topic: Size of a connection pool

A service sends 400 requests per second, and each holds a connection for 0.25 s on average. By Little's law, how many connections are in use on average?

A. 10
B. 100
C. 400
D. 1,600

Answer: B

Explanation: The average number in use equals the arrival rate times the time each is held: 400 × 0.25 = 100.

### CN - MCQ - 16.2.27
Difficulty: Easy
Topic: What exponential backoff is

What is exponential backoff?

A. Retrying on another network
B. Waiting a fixed second
C. Doubling the retry wait
D. Retrying as fast as possible

Answer: C

Explanation: Each failed attempt is followed by a longer wait, which gives an overloaded service room to recover.

### CN - MCQ - 16.2.28
Difficulty: Hard
Topic: Total backoff wait

A client waits 100 ms before its first retry and doubles the wait before each next retry. It makes 5 retries. How much time does it spend waiting in total?

A. 1,600 ms
B. 2,000 ms
C. 3,100 ms
D. 6,400 ms

Answer: C

Explanation: The waits are 100, 200, 400, 800 and 1,600 ms, which add up to 3,100 ms.

### CN - MCQ - 16.2.29
Difficulty: Medium
Topic: Effect of an idempotency key

What does a server do when it receives a request with an idempotency key it has already processed?

A. Closes the connection
B. Processes the request all over again
C. Deletes the key
D. Returns the old result

Answer: D

Explanation: The key shows that this is a repeat of a request already handled, so the server answers with the stored result instead of doing the work again.

### CN - MCQ - 16.2.30
Difficulty: Medium
Topic: Why TIME_WAIT piles up

Why can many short connections leave a client with thousands of sockets in TIME_WAIT?

A. The firewall blocks the last ACK
B. Servers do not close sockets
C. Closed sockets linger
D. Ports are used just once

Answer: C

Explanation: After a close, the closing side keeps the socket for a period so that late packets are not mistaken for a new connection.
