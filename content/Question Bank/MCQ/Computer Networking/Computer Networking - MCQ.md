# Computer Networking - MCQ

Section 3 of the assessment: 10 questions, 1 mark each.
Subject `tactical`, no tags. Topics and subtopics use ByteXL's existing networking taxonomy. Explanations below are the authoring record; the uploaded questions carry none.

## Question 1 (easy / understand / networking-fundamentals / physical-and-data-link-layers)

A campus network engineer opens a packet capture taken on a wired switch port. The outermost header of each record carries a source and destination MAC address; inside it sits an IP header, and inside that a TCP header. Which layer of the OSI model does the header carrying the MAC addresses belong to?

1. The physical layer, because MAC addresses are burned into the hardware
2. The network layer, which is responsible for addressing in general
3. The data link layer, which addresses devices on the same physical segment **(correct)**
4. The transport layer, since that header sits ahead of the TCP header

**Answer:** 3

**Explanation:** MAC addresses are used by the data link layer to deliver a frame to the next device on the same physical network, which is exactly what the outermost header is doing here. The physical-layer answer is the tempting one because the address really is stored in the network card's hardware, but where an identifier is stored says nothing about which layer uses it to make delivery decisions; the physical layer deals only in signals and bits and cannot read an address at all. The network layer does addressing too, but with IP addresses, which is the header sitting one level in. Position in the capture is not evidence of layer either: the ordering runs outermost-first, so a header ahead of TCP is below it, not above.

## Question 2 (medium / analyze / network-protocols-and-services / subnetting-and-cidr)

Two lab machines sit on the same physical switch. One is configured as 192.168.10.70 with a /26 mask, the other as 192.168.10.130 with the same /26 mask, and both have the correct default gateway. When the first machine sends traffic to the second, does the frame go straight across the switch, or must the router forward it?

1. Straight across; the first three octets match, so the subnet is the same
2. Straight across; a /26 spans 128 addresses, so both hosts fit inside one
3. The router must forward it; two hosts always need a router in between
4. The router must forward it; .70 and .130 fall in different /26 blocks **(correct)**

**Answer:** 4

**Explanation:** A /26 mask splits the third-octet range into blocks of 64, so the addresses group as .0-.63, .64-.127, .128-.191 and .192-.255. Address .70 lands in the second block and .130 in the third, which makes them different subnets, and a host that finds the destination outside its own subnet hands the packet to its gateway. The matching first three octets is the tempting answer, and it would be decisive under the /24 mask people assume by habit, but the mask in use here is what defines the boundary. The 128-address claim misreads /26, which gives 64. The answer that two hosts always need a router states the opposite of how a LAN works: within one subnet, hosts reach each other directly.

## Question 3 (medium / understand / network-protocols-and-services / udp-and-icmp-protocols)

A stadium streams the live camera feed of a match to spectators' phones over the venue Wi-Fi. The engineering team carries the video over UDP rather than TCP, knowing that some packets will be lost and those frames will never arrive. What is the sound reasoning behind that choice?

1. A frame that arrives late is worthless to a live viewer anyway **(correct)**
2. UDP resends a lost video frame faster than TCP manages to
3. UDP encrypts the stream, so the video needs no other protection
4. TCP carries only web pages and text, never audio or video data

**Answer:** 1

**Explanation:** Live video is only useful in step with the moment it depicts. TCP would hold later frames back while it recovers a lost one, and by the time the replacement arrives the picture has moved on, so the recovery costs a stall and buys nothing. UDP simply moves on, trading a brief glitch for staying current. The idea that UDP retransmits faster is the tempting answer, because UDP is loosely described as the fast protocol, but it does not retransmit at all: it has no acknowledgements to detect loss with. UDP also provides no encryption, and TCP happily carries video, which is what on-demand streaming services use.

## Question 4 (hard / analyze / network-protocols-and-services / tcp-protocol-deep-dive)

An engineer copies a 2 GB archive between two offices over a link that is quietly dropping about 2% of packets. The transfer finishes and the checksum of the received file matches the original exactly, but it took roughly four times as long as the same copy did last month. Which explanation fits both observations?

1. TCP disabled its checksums after the losses, which slowed verification
2. TCP resent each lost segment and shrank its window after every loss **(correct)**
3. The application restarted the whole file from the beginning each time
4. TCP switched over to UDP mid-transfer to recover the missing bytes

**Answer:** 2

**Explanation:** TCP treats loss as a congestion signal: it retransmits the missing segment and cuts its sending window, then grows it again slowly. That is what preserves the file byte for byte while stretching the elapsed time far out of proportion to the 2% lost, because the window spends most of the transfer recovering rather than at full size. The restart-from-scratch answer is the tempting one, since it would also explain a much longer transfer, but TCP recovers at the segment level and the application never learns that anything was lost. TCP does not turn its checksums off, and no protocol swaps itself for UDP part-way through a connection.

## Question 5 (medium / analyze / network-protocols-and-services / dns-domain-name-system)

A user reports that the company intranet is down. From the same desk, typing the server's IP address into the browser loads the site normally, but typing intranet.company.local returns an error before any page appears. Where does the fault most likely lie?

1. The web server is down, and the IP address is served from cache
2. The browser refuses the site because HTTPS is unavailable on it
3. The route to the server is broken somewhere along the path
4. Name resolution: the DNS lookup is failing, not the server **(correct)**

**Answer:** 4

**Explanation:** Reaching the site by IP proves that the server is running, that the path to it works, and that the browser is willing to load it. The only step the failing attempt adds is turning the name into an address, so that step is where the fault is. The caching answer is the tempting one because browsers really do cache pages, but a cached copy would not explain a live, working session against an address, and it gets the direction backwards anyway. A broken route or an unavailable server would break the IP attempt too, and the missing-HTTPS story would apply equally to both attempts.

## Question 6 (medium / understand / networking-fundamentals / network-and-transport-layers)

A workstation is about to send a packet to another machine on the same LAN. It already knows the destination IP address, but the frame it puts on the wire also needs a destination MAC address, which it does not have. Which protocol does the workstation use to obtain that MAC address?

1. DNS, which maps human-readable names to numeric IP addresses
2. DHCP, which hands out configuration when a host joins a network
3. ARP, which maps an IP address to a MAC on the local network **(correct)**
4. ICMP, which carries delivery problem reports back to the sender

**Answer:** 3

**Explanation:** ARP exists for precisely this gap: the host broadcasts a request asking who holds the target IP, and the owner replies with its MAC, which the sender then caches. DNS is the tempting answer because it is the address-lookup protocol most people meet first, but it works one level up, turning names into IP addresses, and the host already has the IP here. DHCP configures the host's own address when it joins and says nothing about other machines. ICMP reports failures after the fact rather than resolving addresses before a send.

## Question 7 (hard / analyze / network-protocols-and-services / ip-addressing-fundamentals)

An office runs 60 PCs addressed from 192.168.1.0/24, all browsing the internet through one router. A website the staff use shares its access logs, and every request from that office appears to come from a single public IP address. Which mechanism accounts for this?

1. All 60 PCs share one MAC address that the ISP assigned to the office
2. NAT on the router rewrites the private source address of packets **(correct)**
3. The private addresses are routable, but the firewall hides them
4. The site groups requests that arrive close together in time

**Answer:** 2

**Explanation:** Addresses in 192.168.0.0/16 are private and are not routed across the internet, so the router replaces the private source address with its own public one on the way out and keeps a table to send the replies back to the right PC. That is why the site sees one address for 60 machines. The firewall answer is the tempting one, since firewalls are commonly described as hiding internal machines, but the premise is wrong: private addresses are not routable, so hiding them is not what makes this work. MAC addresses never leave the local segment and are not issued by an ISP, and log grouping by timing would be guesswork, not a mechanism.

## Question 8 (medium / apply / network-management-cloud-and-emerging-technologies / network-troubleshooting-methodology)

While tracing the path to a remote server, an engineer sees hops 1 and 2 reply normally, hop 3 print three asterisks with no address, hops 4 through 8 reply normally, and the final line confirm that the destination was reached. What do the asterisks at hop 3 tell the engineer?

1. That router stayed silent, but the traffic still passed through it **(correct)**
2. The packets were dropped at hop 3, so the trace failed there
3. Hop 3 is physically down and the traffic detoured around it
4. The destination is unreachable and the output is incomplete

**Answer:** 1

**Explanation:** The later hops and the successful final line prove that packets travelled through hop 3, so the only thing the asterisks show is that the device there did not send the reply the trace was hoping for, which many routers are deliberately configured not to do. The dropped-packets answer is the tempting one, because asterisks do mean no response arrived, but a genuine drop at hop 3 would leave every hop after it silent as well. A router that is down cannot be hop 3 at all, and the unreachable-destination answer contradicts the final line of the output.

## Question 9 (easy / understand / wired-wireless-and-network-security / firewalls-and-access-control)

A branch office firewall permits outbound TCP traffic on ports 80 and 443 only. Staff browse websites without trouble, but a newly installed reporting tool that connects to a database at head office on TCP port 3306 times out every time. What explains the difference?

1. Database traffic has to be tunnelled inside HTTPS before it will work
2. Port 3306 is a UDP port, and the rule only covers TCP traffic
3. The firewall blocks 3306, since it is not one of the allowed ports **(correct)**
4. The database is unreachable because DNS resolves only web names

**Answer:** 3

**Explanation:** A rule that permits two ports denies everything else by implication, and 3306 is not among them, so the connection attempt never leaves the office. The browsing that works uses exactly the two ports that were allowed, which is the contrast the scenario is built on. The tunnelling answer is the tempting one because tunnelling really is a common workaround for restrictive firewalls, but it describes a possible fix rather than the cause. Port 3306 is reached over TCP, and DNS resolves any name it has a record for, without regard to what the service behind it does.

## Question 10 (hard / evaluate / network-management-cloud-and-emerging-technologies / network-monitoring-and-performance)

A remote site is connected by a satellite link rated at 100 Mbps with a round-trip time of about 600 ms. Large file copies to head office run at close to the rated speed, but the ticketing web app and remote terminal sessions feel painfully sluggish. The IT team proposes buying a 200 Mbps satellite plan. How sound is that proposal?

1. Sound: sluggish performance always means the link is saturated
2. Sound: doubling the capacity halves the round-trip delay too
3. Unsound: satellite links are unable to carry interactive traffic
4. Unsound: the round-trip delay, not capacity, is what users feel **(correct)**

**Answer:** 4

**Explanation:** Bulk copies running near 100 Mbps show that capacity is not the constraint. Interactive work is different: each click waits for a round trip, and a page needing a handful of sequential requests spends seconds waiting on a 600 ms path no matter how wide it is. The saturation answer is the tempting one, because a congested link is the usual cause of slowness, but the file-copy evidence rules it out here. Capacity and delay are independent properties, so more bandwidth does not shorten the trip, and satellite links do carry interactive traffic, just with a delay users can feel.
