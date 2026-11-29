# Unit 14: Internet-Scale & Cloud Networking

## Set 1

### CN - MCQ - 14.1.1
Difficulty: Medium
Topic: Why anycast finds a near site

Why does anycast usually send a user to a nearby site?

A. Routing picks the nearest
B. Each site has its own IP address
C. The user picks the site
D. Sites take turns at random

Answer: A

Explanation: Several sites announce the same address, and normal routing delivers each packet to whichever announcement is closest.

### CN - MCQ - 14.1.2
Difficulty: Medium
Topic: Role of an SDN controller

What does the controller do in a software-defined network?

A. Replaces every cable
B. Assigns MAC addresses
C. Carries the user's data
D. Installs rules

Answer: D

Explanation: The controller holds the control logic and installs forwarding rules in the switches, which then forward packets by those rules.

### CN - MCQ - 14.1.3
Difficulty: Medium
Topic: Failed health checks

A server fails three health checks in a row. What does the load balancer do?

A. Sends it more traffic
B. Takes it out of use
C. Changes its IP address
D. Restarts the whole site

Answer: B

Explanation: Repeated failed probes mark the server unhealthy, and the balancer removes it from rotation until it passes again.

### CN - MCQ - 14.1.4
Difficulty: Easy
Topic: Paying for Internet reach

A small ISP pays a larger ISP to reach the whole Internet. What is this arrangement called?

A. Multicast
B. Peering
C. Tunnelling
D. Transit

Answer: D

Explanation: In transit the customer pays its provider for access to every destination. Peering is an exchange of traffic between networks, usually without payment.

### CN - MCQ - 14.1.5
Difficulty: Hard
Topic: Average latency with a CDN

A CDN edge answers a request in 20 ms when it holds the file. On a miss it must fetch from the origin, which adds 100 ms. With an 80% hit ratio, what is the average latency?

A. 20 ms
B. 40 ms
C. 100 ms
D. 120 ms

Answer: B

Explanation: Every request costs 20 ms, and 20% of them add 100 ms for the origin fetch. The average is 20 + 0.2 × 100 = 40 ms.

### CN - MCQ - 14.1.6
Difficulty: Hard
Topic: Oversubscription of a leaf

A leaf switch has 20 servers at 10 Gbps each below it and 4 uplinks of 40 Gbps above. What is the oversubscription ratio?

A. 5 : 1
B. 2 : 1
C. 1.25 : 1
D. 1 : 1

Answer: C

Explanation: Server capacity is 20 × 10 = 200 Gbps, and uplink capacity is 4 × 40 = 160 Gbps. The ratio is 200 ÷ 160 = 1.25 to 1.

### CN - MCQ - 14.1.7
Difficulty: Easy
Topic: Proxy in front of servers

Which kind of proxy sits in front of servers and receives requests meant for them?

A. A reverse proxy
B. A forward proxy
C. A static proxy
D. A broadcast proxy

Answer: A

Explanation: A reverse proxy stands in for the servers, so clients talk to it instead. A forward proxy stands in for clients.

### CN - MCQ - 14.1.8
Difficulty: Medium
Topic: Virtual networks in VXLAN

VXLAN identifies each virtual network with a 24-bit number. How many virtual networks can it name?

A. 4,094
B. 65,536
C. 16,777,216
D. 4,294,967,296

Answer: C

Explanation: A 24-bit number has 2^24 = 16,777,216 values, far more than the 4,094 of a VLAN.

### CN - MCQ - 14.1.9
Difficulty: Easy
Topic: Balancer that reads the URL

Which kind of load balancer can pick a server by looking at the URL path?

A. A layer 4 balancer
B. A layer 1 repeater
C. A layer 2 switch
D. A layer 7 balancer

Answer: D

Explanation: A layer 7 balancer reads the application request, so it can use the path. Lower layers see only addresses and ports.

### CN - MCQ - 14.1.10
Difficulty: Easy
Topic: Private subnet Internet access

Servers in a private cloud subnet must reach the Internet but not be reached from it. What helps?

A. A longer route table
B. A NAT gateway
C. A public IP on each server
D. A second subnet mask

Answer: B

Explanation: A NAT gateway lets private servers start connections outwards while hiding them from unsolicited inbound traffic.

## Set 2

### CN - MCQ - 14.2.1
Difficulty: Medium
Topic: Why programmable networks help

Why do operators like networks that can be configured through an API?

A. Packets travel faster
B. Changes can be automated
C. Cables become unnecessary
D. Addresses are not needed

Answer: B

Explanation: An API lets software create and change networks quickly and consistently, instead of an engineer configuring each device by hand.

### CN - MCQ - 14.2.2
Difficulty: Hard
Topic: Peering against transit cost

An ISP pays $2 per Mbps per month for transit and sends 4,000 Mbps to one network. A peering link to that network costs $5,000 per month. How much does peering save each month?

A. $1,000
B. $3,000
C. $5,000
D. $8,000

Answer: B

Explanation: Transit costs 4,000 × $2 = $8,000 per month. Peering costs $5,000, so it saves $8,000 − $5,000 = $3,000.

### CN - MCQ - 14.2.3
Difficulty: Medium
Topic: Purpose of an IXP

Why do many networks connect at an Internet exchange point?

A. It removes the need for routers
B. It gives them free addresses
C. One link reaches many peers
D. It makes links faster

Answer: C

Explanation: At an exchange, each network connects once to a shared switch and can then peer with many others across it, which is cheaper than separate links.

### CN - MCQ - 14.2.4
Difficulty: Medium
Topic: Layer 7 balancer ability

What can a layer 7 balancer do that a layer 4 balancer cannot?

A. Route by URL
B. Forward frames
C. Count packets
D. Read the port number

Answer: A

Explanation: A layer 7 balancer understands the request, so it can send /images to one group of servers and /api to another.

### CN - MCQ - 14.2.5
Difficulty: Medium
Topic: Stateful security rules

A cloud security group allows an outgoing request. What happens to the reply?

A. It is let back in
B. It needs its own rule
C. It is sent twice
D. It is dropped

Answer: A

Explanation: Security groups are stateful. They remember the outgoing connection and let the matching reply in.

### CN - MCQ - 14.2.6
Difficulty: Hard
Topic: Uplink for a target ratio

A leaf has 16 servers at 25 Gbps each and the design wants a 2 : 1 oversubscription ratio. How much uplink capacity does it need?

A. 100 Gbps
B. 200 Gbps
C. 400 Gbps
D. 800 Gbps

Answer: B

Explanation: Server capacity is 16 × 25 = 400 Gbps. A 2 to 1 ratio needs half of that in uplinks, which is 200 Gbps.

### CN - MCQ - 14.2.7
Difficulty: Easy
Topic: What a forward proxy serves

Who does a forward proxy act for?

A. The cables
B. The servers
C. The routers
D. The clients

Answer: D

Explanation: A forward proxy sits on the client side, so a company can filter or cache the requests of its users.

### CN - MCQ - 14.2.8
Difficulty: Medium
Topic: Links in a spine-leaf fabric

In a spine-leaf network every leaf connects to every spine. With 4 spines and 8 leaves, how many leaf-to-spine links are there?

A. 64
B. 32
C. 24
D. 12

Answer: B

Explanation: Each of the 8 leaves has one link to each of the 4 spines, so there are 8 × 4 = 32 links.

### CN - MCQ - 14.2.9
Difficulty: Medium
Topic: What makes a subnet public

What mainly makes a cloud subnet public?

A. A gateway route out
B. More servers in it
C. A bigger address range
D. A private DNS zone

Answer: A

Explanation: A subnet is public when its route table sends outside traffic to an Internet gateway. Without that route it is private.

### CN - MCQ - 14.2.10
Difficulty: Easy
Topic: What a layer 4 balancer sees

What does a layer 4 load balancer use to choose a server?

A. The page content
B. The user's name
C. The URL path
D. Addresses and ports

Answer: D

Explanation: A layer 4 balancer works with IP addresses and port numbers. It does not look inside the application data.

### CN - MCQ - 14.2.11
Difficulty: Hard
Topic: Traffic reaching the origin

A CDN has a 95% hit ratio and receives 20,000 requests per second for 500 KB files. How much traffic does the origin see?

A. 400 Gbps
B. 40 Gbps
C. 4 Gbps
D. 0.4 Gbps

Answer: C

Explanation: The 5% of requests that miss are 1,000 per second. That is 1,000 × 500 KB = 500 MB per second, or 4,000 Mbps, which is 4 Gbps.

### CN - MCQ - 14.2.12
Difficulty: Medium
Topic: Why layer 4 is faster

Why is a layer 4 balancer usually faster than a layer 7 one?

A. It caches more pages
B. It skips the network
C. It has fewer cables
D. It reads less

Answer: D

Explanation: A layer 4 device decides from the addresses and ports without parsing the application message, so it does less work per connection.

### CN - MCQ - 14.2.13
Difficulty: Easy
Topic: Why a dedicated link

Why might a company choose a dedicated link to the cloud instead of a VPN over the Internet?

A. No cables are needed at all
B. A free service
C. Steadier performance
D. A shorter address

Answer: C

Explanation: A dedicated link does not share the public Internet's paths, so its delay and bandwidth are steadier, though it costs more.

### CN - MCQ - 14.2.14
Difficulty: Easy
Topic: What an edge cache holds

What does a CDN edge server hold?

A. The origin's whole database
B. Users' passwords
C. A map of every cable
D. Popular content copies

Answer: D

Explanation: Edge servers keep copies of content near users, so most requests are answered without going to the origin.

### CN - MCQ - 14.2.15
Difficulty: Hard
Topic: Time to notice a failed server

A balancer probes every 10 s and marks a server unhealthy after 3 failed probes in a row. A server fails just after a successful probe. How long until it is marked unhealthy?

A. 40 s
B. 30 s
C. 20 s
D. 10 s

Answer: B

Explanation: The next three probes, at 10 s, 20 s and 30 s, all fail. The server is marked unhealthy at 30 s.

### CN - MCQ - 14.2.16
Difficulty: Hard
Topic: Transfer time over a link

A company copies 10 TB to the cloud over a fully used 1 Gbps link. About how many hours does it take?

A. 2.2
B. 8
C. 22
D. 80

Answer: C

Explanation: 10 TB is 80,000 gigabits. At 1 Gbps this takes 80,000 s, which is about 22 hours.

### CN - MCQ - 14.2.17
Difficulty: Hard
Topic: Failover load on anycast

Three anycast sites each carry 100 Mbps. One fails, and its traffic moves evenly to the other two. How much does each remaining site carry?

A. 100 Mbps
B. 150 Mbps
C. 200 Mbps
D. 300 Mbps

Answer: B

Explanation: The total of 300 Mbps is now shared by 2 sites, so each carries 300 ÷ 2 = 150 Mbps. They must have spare capacity for this.

### CN - MCQ - 14.2.18
Difficulty: Easy
Topic: Reason for an overlay

Why are overlay networks used in clouds?

A. To give hosts MAC addresses
B. To remove all routers from the path
C. To share links safely
D. To raise cable speeds

Answer: C

Explanation: An overlay carries each tenant's virtual network traffic inside packets of the shared physical network, so tenants stay separate.

### CN - MCQ - 14.2.19
Difficulty: Easy
Topic: East-west traffic

What is east-west traffic in a data centre?

A. Traffic to the Internet
B. Traffic between data centres
C. Traffic to the user
D. Server-to-server traffic

Answer: D

Explanation: East-west traffic flows between servers within the data centre, as opposed to north-south traffic that enters or leaves it.

### CN - MCQ - 14.2.20
Difficulty: Medium
Topic: Least connections

Servers A, B and C hold 12, 7 and 9 active connections. Where does a least-connections balancer send the next request?

A. Server C
B. Any of them equally
C. Server B
D. Server A

Answer: C

Explanation: Least connections picks the server with the fewest active connections, which is B with 7.

### CN - MCQ - 14.2.21
Difficulty: Easy
Topic: What anycast is

What is anycast?

A. A broadcast to all hosts
B. One site with many addresses
C. One address, many sites
D. A private address range

Answer: C

Explanation: Several sites announce the same IP address, and routing decides which one each user reaches.

### CN - MCQ - 14.2.22
Difficulty: Easy
Topic: IP address of a pod

In Kubernetes, what does each pod get?

A. A shared MAC address
B. Its own IP address
C. A public domain name
D. A copy of the cluster

Answer: B

Explanation: Each pod receives its own IP address, so pods can reach each other directly across the cluster.

### CN - MCQ - 14.2.23
Difficulty: Medium
Topic: Purpose of a Service

Why does Kubernetes put a Service in front of a group of pods?

A. It gives a stable address
B. It stores their files
C. It removes their IP addresses
D. It makes pods run faster

Answer: A

Explanation: Pods come and go and change address. A Service has a stable address and spreads requests across whichever pods are available.

### CN - MCQ - 14.2.24
Difficulty: Easy
Topic: Where SDN control lives

In SDN, where does the control logic live?

A. In every cable
B. In the root servers
C. Central controller
D. In each user's phone

Answer: C

Explanation: SDN separates the control logic from the switches. A controller decides, and the switches follow the rules it installs.

### CN - MCQ - 14.2.25
Difficulty: Easy
Topic: What a VPC is

What is a VPC in a cloud?

A. A kind of virtual PC
B. A shared public network
C. A physical data centre
D. Your private network

Answer: D

Explanation: A virtual private cloud is an isolated network in the provider's cloud with its own address range, subnets and routes.

### CN - MCQ - 14.2.26
Difficulty: Medium
Topic: A cache miss

A CDN edge server does not have the requested file. What happens?

A. It deletes the request
B. It returns an error
C. It asks the user's phone
D. It asks the origin

Answer: D

Explanation: On a miss the edge fetches the file from the origin, passes it to the user and usually keeps a copy for later requests.

### CN - MCQ - 14.2.27
Difficulty: Medium
Topic: What a reverse proxy offers

What can a reverse proxy do for the servers behind it?

A. Share load and hide them
B. Shorten their names
C. Give them public MAC addresses
D. Raise their clock speed

Answer: A

Explanation: Clients only see the proxy, so it can spread requests across servers, cache responses and keep the real servers out of direct view.

### CN - MCQ - 14.2.28
Difficulty: Medium
Topic: Room left under VXLAN

VXLAN adds about 50 bytes of headers to each packet. The physical network carries packets of 1,500 bytes. How large can the inner packet be?

A. 1,400
B. 1,450
C. 1,500
D. 1,550

Answer: B

Explanation: The outer packet limit of 1,500 bytes must also hold the 50 bytes of added headers. That leaves 1,500 − 50 = 1,450 bytes.

### CN - MCQ - 14.2.29
Difficulty: Easy
Topic: What round robin does

What does round-robin balancing do?

A. Gives each server a turn
B. Picks the fastest server each time
C. Sends all traffic to one server
D. Sends traffic to the nearest server

Answer: A

Explanation: Requests are handed to the servers in order, one after another, and the cycle repeats.

### CN - MCQ - 14.2.30
Difficulty: Easy
Topic: What peering is

What is peering between two networks?

A. Trading traffic directly
B. Renting a satellite link
C. Merging their address ranges
D. Buying Internet access

Answer: A

Explanation: Two networks agree to send each other's customer traffic directly, usually without paying each other.
