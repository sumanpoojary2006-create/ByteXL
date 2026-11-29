# Unit 15: Network Security

## Set 1

### CN - MCQ - 15.1.1
Difficulty: Medium
Topic: Sending a secret with public keys

Alice wants to send Bob a secret message using public-key encryption. Which key does she use to encrypt?

A. Bob's private key
B. Bob's public key
C. Her own private key
D. A key made from a hash

Answer: B

Explanation: Anyone may encrypt with Bob's public key, but only Bob's private key can decrypt the result.

### CN - MCQ - 15.1.2
Difficulty: Easy
Topic: Altered payment message

An attacker changes the amount in a payment message while it travels. Which security goal is broken?

A. Anonymity
B. Confidentiality
C. Availability
D. Integrity

Answer: D

Explanation: Integrity means data cannot be changed without detection. Altering a message in transit breaks it.

### CN - MCQ - 15.1.3
Difficulty: Medium
Topic: Token for the wrong service

A service receives a valid, unexpired token that was issued for a different service. Which check should reject it?

A. The issuer's name
B. The audience
C. The signature
D. The expiry time

Answer: B

Explanation: The audience says which service a token is meant for. A token whose audience is another service must be refused even if everything else is correct.

### CN - MCQ - 15.1.4
Difficulty: Hard
Topic: ARP spoofing and its defence

An attacker on a LAN answers ARP requests for the router's address with the attacker's own MAC address. What position does it gain, and which switch feature helps defend?

A. Off the path; spanning tree
B. On the path; ARP inspection
C. Server control; VLAN trunking
D. Router control; port mirroring

Answer: B

Explanation: Hosts now send their traffic to the attacker, which sits on the path between them and the router. Dynamic ARP inspection on the switch drops replies that do not match known address bindings.

### CN - MCQ - 15.1.5
Difficulty: Easy
Topic: Policy that blocks by default

Which firewall policy blocks everything that is not explicitly allowed?

A. Default deny
B. Open relay
C. Packet mirroring
D. Default allow

Answer: A

Explanation: A default-deny policy lets through only what a rule permits, so anything unexpected is blocked.

### CN - MCQ - 15.1.6
Difficulty: Medium
Topic: What the TLS handshake sets up

What does the TLS handshake set up between client and server?

A. A new IP address
B. A copy of the page
C. Session keys
D. A route to the server

Answer: C

Explanation: During the handshake the two sides agree on the settings and derive keys. The rest of the connection is protected with those keys.

### CN - MCQ - 15.1.7
Difficulty: Easy
Topic: Keys in symmetric encryption

How many keys do two parties use in symmetric encryption?

A. A new key for every bit
B. A public and a private key each
C. Two different secret keys
D. One shared key

Answer: D

Explanation: Both sides use the same secret key to encrypt and decrypt, so they must find a safe way to share it.

### CN - MCQ - 15.1.8
Difficulty: Medium
Topic: Effect of changing one bit

One bit of a message is changed. What happens to its hash?

A. It changes a lot
B. It gets longer
C. It changes by one bit
D. It stays the same

Answer: A

Explanation: A good hash function spreads any change across the whole output, so even a one-bit change gives a very different hash. That makes tampering easy to notice.

### CN - MCQ - 15.1.9
Difficulty: Easy
Topic: What a certificate binds

What does a certificate bind together?

A. An IP address and a port
B. A hash and a file
C. A password and a user
D. A key and an identity

Answer: D

Explanation: A certificate states that a given public key belongs to a named site or person, and a trusted authority vouches for it.

### CN - MCQ - 15.1.10
Difficulty: Hard
Topic: Traffic from a reflection attack

A 60-byte DNS query with a forged source address triggers a 3,000-byte reply to the victim. The attacker sends such queries at 1 Mbps. How much traffic reaches the victim?

A. 1 Mbps
B. 3 Mbps
C. 50 Mbps
D. 3,000 Mbps

Answer: C

Explanation: Each reply is 3,000 ÷ 60 = 50 times the size of its query. The victim receives 1 × 50 = 50 Mbps.

## Set 2

### CN - MCQ - 15.2.1
Difficulty: Medium
Topic: What a signature proves

A message carries a digital signature made with the sender's private key. What does a valid signature show?

A. The sender is online
B. The message is long
C. The message is secret from all
D. Who signed, and no changes

Answer: D

Explanation: Anyone can check the signature with the sender's public key. It shows who signed and that the content was not altered afterwards.

### CN - MCQ - 15.2.2
Difficulty: Medium
Topic: Registrar takeover

An attacker takes over a domain's registrar account and changes the name servers. Why can DNSSEC not help?

A. The attacker holds the keys
B. DNSSEC hides the name servers
C. Name servers cannot be signed
D. DNSSEC works in browsers alone

Answer: A

Explanation: DNSSEC proves that records came from whoever controls the domain's keys. After a registrar takeover, the attacker controls them.

### CN - MCQ - 15.2.3
Difficulty: Medium
Topic: Trusting a site's certificate

How does a browser decide to trust a site's certificate?

A. The site says it is perfectly safe
B. The page loads quickly
C. The address is short
D. A chain to a trusted root

Answer: D

Explanation: The site's certificate is signed by an intermediate, which is signed by a root that the browser already trusts. Each link in the chain is checked.

### CN - MCQ - 15.2.4
Difficulty: Easy
Topic: Role of a certificate authority

What does a certificate authority do?

A. Vouches for a key's owner
B. Routes the traffic
C. Stores every user's password
D. Assigns IP addresses

Answer: A

Explanation: A certificate authority checks the owner of a key and signs a certificate, so others can trust that the key belongs to them.

### CN - MCQ - 15.2.5
Difficulty: Easy
Topic: What a stateful firewall tracks

What does a stateful firewall track?

A. Each user's password
B. The cable's quality
C. The server's disk
D. Open connections

Answer: D

Explanation: A stateful firewall remembers connections that started from inside, so it can allow their replies and block unsolicited packets.

### CN - MCQ - 15.2.6
Difficulty: Medium
Topic: Passive versus active attacker

Which attacker can alter messages in transit, a passive one or an active one?

A. Neither of them
B. An active one
C. A passive one
D. Both equally

Answer: B

Explanation: A passive attacker only listens. An active attacker can also insert, modify or delete messages.

### CN - MCQ - 15.2.7
Difficulty: Medium
Topic: What DHCP snooping does

What does DHCP snooping on a switch do?

A. Sends the DHCP replies
B. Hides the DHCP server
C. Trusts chosen ports
D. Assigns the DHCP leases

Answer: C

Explanation: The switch accepts DHCP server messages only from trusted ports, so a rogue server plugged into another port is ignored.

### CN - MCQ - 15.2.8
Difficulty: Easy
Topic: Key that decrypts

A message was encrypted with Bob's public key. Which key decrypts it?

A. Bob's private key
B. Alice's private key
C. Bob's public key
D. Alice's public key

Answer: A

Explanation: Only the matching private key, which Bob keeps secret, can reverse encryption done with his public key.

### CN - MCQ - 15.2.9
Difficulty: Easy
Topic: What ARP spoofing does

What does an attacker achieve with ARP spoofing on a LAN?

A. The DNS is changed
B. The cables are cut at the switch
C. Passwords are reset
D. Traffic goes via attacker

Answer: D

Explanation: False ARP replies make hosts map another device's IP address to the attacker's MAC, so frames meant for it arrive at the attacker.

### CN - MCQ - 15.2.10
Difficulty: Medium
Topic: Mixed content

An HTTPS page loads an image over plain HTTP. What is this problem called?

A. A redirect loop
B. Mixed content
C. A cache miss
D. A certificate chain

Answer: B

Explanation: A protected page that pulls in unprotected resources can have them tampered with, so browsers warn or block them.

### CN - MCQ - 15.2.11
Difficulty: Medium
Topic: Weakness of ECB mode

What is the weakness of encrypting each block separately in ECB mode?

A. It is too slow to use
B. It makes the data longer
C. It needs two keys
D. Equal blocks look equal

Answer: D

Explanation: Identical plaintext blocks produce identical ciphertext blocks, so patterns in the data can show through.

### CN - MCQ - 15.2.12
Difficulty: Easy
Topic: Type of AES

AES encrypts data in fixed-size pieces. What kind of cipher is it?

A. A signature scheme
B. A block cipher
C. A stream cipher
D. A hash function

Answer: B

Explanation: A block cipher works on blocks of data. AES uses blocks of 128 bits.

### CN - MCQ - 15.2.13
Difficulty: Hard
Topic: A toy Diffie-Hellman

Alice and Bob use the numbers 23 and 5 in Diffie-Hellman, with secrets 6 and 15. Alice sends 5^6 mod 23 = 8 and Bob sends 5^15 mod 23 = 19. What shared secret results?

A. 2
B. 8
C. 13
D. 19

Answer: A

Explanation: Alice computes 19^6 mod 23 = 2. Bob computes 8^15 mod 23, which also equals 2.

### CN - MCQ - 15.2.14
Difficulty: Medium
Topic: First TLS message

Which message does a client send first in a TLS handshake?

A. Finished
B. Alert
C. ClientHello
D. ServerHello

Answer: C

Explanation: The client starts by sending a ClientHello that lists the versions and ciphers it supports.

### CN - MCQ - 15.2.15
Difficulty: Hard
Topic: Rate needed to fill the table

A server holds 10,000 half-open connection slots, each kept for 60 s. About how many forged connection requests per second must an attacker send to keep every slot full?

A. 17
B. 167
C. 600
D. 10,000

Answer: B

Explanation: Each slot frees up after 60 s, so refilling 10,000 slots needs about 10,000 ÷ 60 ≈ 167 requests per second.

### CN - MCQ - 15.2.16
Difficulty: Easy
Topic: Meaning of confidentiality

What does confidentiality mean?

A. Unauthorised people cannot read it
B. The data is stored twice
C. The data cannot be altered by anyone
D. The data stays available

Answer: A

Explanation: Confidentiality protects data from being read by anyone who is not allowed to.

### CN - MCQ - 15.2.17
Difficulty: Medium
Topic: Purpose of Diffie-Hellman

What does the Diffie-Hellman exchange achieve?

A. A faster cable
B. A signed certificate
C. A copy of a private key
D. A shared secret

Answer: D

Explanation: Two parties exchange public values and each combines them with its own secret to reach the same secret, even though an eavesdropper sees the public values.

### CN - MCQ - 15.2.18
Difficulty: Easy
Topic: Why tokens name an audience

Why does a token name its audience?

A. To restrict who accepts it
B. To set its colour
C. To hide the user's name from others
D. To make it shorter

Answer: A

Explanation: The audience stops a token meant for one service from being replayed to another.

### CN - MCQ - 15.2.19
Difficulty: Medium
Topic: Why tokens expire quickly

Why are access tokens usually short-lived?

A. They are cheaper to store
B. Servers cannot measure elapsed time
C. A stolen token expires soon
D. Users forget them

Answer: C

Explanation: A short lifetime limits how long a stolen token can be abused.

### CN - MCQ - 15.2.20
Difficulty: Easy
Topic: What a DoS attack does

What is the goal of a denial-of-service attack?

A. To change a company's web page
B. To block use of a service
C. To steal passwords
D. To read private mail

Answer: B

Explanation: The attacker overwhelms a service so that legitimate users cannot use it.

### CN - MCQ - 15.2.21
Difficulty: Hard
Topic: Brute-forcing a short key

A cipher has a 40-bit key, which means about 1.1 trillion keys. An attacker tries 1 trillion keys per second. About how long does it take to try them all?

A. 1,100 s
B. 11 s
C. 1.1 s
D. 0.1 s

Answer: C

Explanation: The total is about 1.1 × 10^12 keys. At 10^12 keys per second, trying them all takes about 1.1 s.

### CN - MCQ - 15.2.22
Difficulty: Hard
Topic: Time before the first request

A client opens a TCP connection, which takes 1 round trip, and then completes a TLS 1.3 handshake, which takes 1 round trip. With a round trip of 50 ms, how long until the client can send its first request?

A. 50 ms
B. 100 ms
C. 150 ms
D. 200 ms

Answer: B

Explanation: The TCP connection takes 50 ms and the TLS handshake another 50 ms. The first request can leave after 100 ms.

### CN - MCQ - 15.2.23
Difficulty: Easy
Topic: Defence against cache poisoning

Which defence makes DNS cache poisoning harder by making answers harder to forge?

A. Random IDs and ports
B. Longer TTLs
C. Shorter domain names for everyone
D. More root servers

Answer: A

Explanation: An attacker must guess both the ID and the source port of a query. Randomising them makes a forged answer unlikely to be accepted.

### CN - MCQ - 15.2.24
Difficulty: Medium
Topic: Why a hash cannot be reversed

Why is it hard to recover a message from its hash?

A. The hash is too short to read
B. Hashes are secret keys
C. The hash function is one-way
D. The message was deleted

Answer: C

Explanation: A hash function is designed so that computing it is easy but finding an input that produces a given output is infeasible.

### CN - MCQ - 15.2.25
Difficulty: Hard
Topic: Real alerts from a detector

An intrusion detector catches 99% of attacks and wrongly flags 1% of harmless events. Only 1 in 1,000 events is an attack. Of the alerts it raises, about what share are real attacks?

A. 1%
B. 9%
C. 50%
D. 99%

Answer: B

Explanation: Out of 100,000 events, 100 are attacks and 99 are caught. Of the 99,900 harmless ones, 1% or 999 are flagged. Real alerts are 99 ÷ (99 + 999), about 9 per cent.

### CN - MCQ - 15.2.26
Difficulty: Medium
Topic: What a MAC needs

What does a MAC need that a plain hash does not?

A. A faster computer
B. A public certificate
C. A shared secret key
D. A longer message

Answer: C

Explanation: A message authentication code mixes a secret key into the hash. Only someone with the key can create or check it.

### CN - MCQ - 15.2.27
Difficulty: Easy
Topic: Job of the TLS record layer

After the handshake, what does the TLS record layer do?

A. Protects the data
B. Finds the address
C. Assigns the port
D. Chooses the route

Answer: A

Explanation: The record layer splits data into records and encrypts and authenticates each one using the negotiated keys.

### CN - MCQ - 15.2.28
Difficulty: Hard
Topic: Size after IPsec tunnelling

An IPsec tunnel wraps a 1,400-byte packet. The new outer IP header is 20 bytes and the ESP header, trailer and authentication data add 30 bytes. How large is the outer packet?

A. 1,420
B. 1,430
C. 1,450
D. 1,500

Answer: C

Explanation: The outer packet holds the 1,400-byte original plus 20 bytes of new header and 30 bytes of ESP data: 1,400 + 20 + 30 = 1,450 bytes.

### CN - MCQ - 15.2.29
Difficulty: Easy
Topic: Purpose of a VPN

What does a VPN give users?

A. A new IP range for free
B. A second router
C. A faster Internet cable
D. A protected tunnel

Answer: D

Explanation: A VPN sets up a protected tunnel between two points across an untrusted network, so the traffic inside cannot be read or changed on the way.

### CN - MCQ - 15.2.30
Difficulty: Easy
Topic: Purpose of HSTS

What does HSTS tell a browser to do?

A. Use a faster server
B. Use HTTPS for the site
C. Block all cookies
D. Cache the page for a whole year

Answer: B

Explanation: HSTS makes the browser refuse plain HTTP for the site and upgrade every request to HTTPS.
