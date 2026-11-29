# Unit 12: DNS, HTTP & Web Networking

## Set 1

### CN - MCQ - 12.1.1
Difficulty: Hard
Topic: Round trips for a web page

A web page needs 1 HTML file and 3 images, each fetched with its own new connection. Setting up a connection takes 1 round trip and a request-reply takes 1 round trip. Fetched one after another, ignoring DNS and transfer time, how many round trips are needed?

A. 12
B. 8
C. 5
D. 4

Answer: B

Explanation: Each of the 4 files costs 1 round trip to set up the connection and 1 for the request and reply, which is 2. The total is 4 × 2 = 8.

### CN - MCQ - 12.1.2
Difficulty: Medium
Topic: Answer from the cache

A resolver cached an answer with a TTL of 300 s. A user asks for the same name 100 s later. What does the resolver do?

A. Deletes the record first
B. Refuses the request
C. Asks the root server again
D. Answers from its cache

Answer: D

Explanation: The cached record is still within its lifetime, so the resolver answers at once without asking other servers.

### CN - MCQ - 12.1.3
Difficulty: Medium
Topic: Method for creating an order

Which HTTP method should a client use to submit a form that creates a new order?

A. POST
B. DELETE
C. GET
D. HEAD

Answer: A

Explanation: POST sends data to the server so that it can create or process something. GET is meant for fetching and should not change anything.

### CN - MCQ - 12.1.4
Difficulty: Easy
Topic: Record for an IPv4 address

Which DNS record maps a name to an IPv4 address?

A. MX
B. CNAME
C. A
D. NS

Answer: C

Explanation: An A record holds the IPv4 address that belongs to a name.

### CN - MCQ - 12.1.5
Difficulty: Easy
Topic: Top-level domain of a name

In the name www.example.com, which part is the top-level domain?

A. com
B. example
C. www
D. the dot

Answer: A

Explanation: A name is read from right to left. The last label, com, is the top-level domain.

### CN - MCQ - 12.1.6
Difficulty: Hard
Topic: Queries with a partly warm cache

A recursive resolver has cached the servers for .com but nothing else. It must resolve a new name under example.com. How many queries does it send to other servers?

A. 4
B. 3
C. 2
D. 1

Answer: C

Explanation: The root step is skipped because .com is cached. It asks a .com server, which refers it to example.com's servers, and then asks one of those. That is 2 queries.

### CN - MCQ - 12.1.7
Difficulty: Medium
Topic: Idea behind cache poisoning

What is an attacker trying to achieve with DNS cache poisoning?

A. A lower TTL for every record
B. Faster answers for users
C. A copy of the root server
D. A forged cached answer

Answer: D

Explanation: The attacker tricks a resolver into caching a forged answer. Every user of that resolver is then sent to the wrong address until it expires.

### CN - MCQ - 12.1.8
Difficulty: Easy
Topic: Why names exist

Why was DNS created?

A. Addresses do not change
B. Names are easier to recall
C. Names are faster to route
D. Routers cannot read numbers

Answer: B

Explanation: Addresses are hard for people to remember and can change. DNS lets users work with names and turns them into addresses.

### CN - MCQ - 12.1.9
Difficulty: Medium
Topic: Spreading load with DNS

A site has three servers behind one name using round-robin DNS. How does DNS spread the load?

A. It measures each server's speed
B. It blocks the busiest server
C. It rotates the address order
D. It copies traffic to all three

Answer: C

Explanation: The authoritative server returns the three addresses in a changing order. Clients usually use the first, so requests spread across the servers.

### CN - MCQ - 12.1.10
Difficulty: Easy
Topic: First server asked

Which server does a user's computer normally ask first for a name?

A. A recursive resolver
B. The web server
C. The authoritative server
D. A root server

Answer: A

Explanation: The computer sends its question to a recursive resolver, usually run by the network or the ISP. The resolver then does the work of finding the answer.

## Set 2

### CN - MCQ - 12.2.1
Difficulty: Easy
Topic: Why not use addresses directly

Why do people use names instead of IP addresses?

A. Names are easier to remember
B. Addresses are not allowed in browsers
C. Addresses use more power
D. Names are shorter on the cable

Answer: A

Explanation: A name such as a company's website is easy to remember, while a string of numbers is not.

### CN - MCQ - 12.2.2
Difficulty: Medium
Topic: What a CNAME does

What does a CNAME record do?

A. Lists the root servers
B. Makes a name an alias
C. Gives a name an IPv6 address
D. Names the mail server

Answer: B

Explanation: A CNAME says that a name is another name for a different one. Lookups continue with the real name.

### CN - MCQ - 12.2.3
Difficulty: Hard
Topic: Longest stale answer time

A record has a TTL of 3,600 s. Resolver 1 cached it at time 0 and resolver 2 cached it at time 1,800 s. The owner changes the address at time 2,000 s. At most, how long after the change can a user still be given the old address?

A. 1,600 s
B. 3,400 s
C. 3,600 s
D. 5,400 s

Answer: B

Explanation: Resolver 2's copy lasts until 1,800 + 3,600 = 5,400 s, which is the later expiry. The longest wait after the change is 5,400 − 2,000 = 3,400 s.

### CN - MCQ - 12.2.4
Difficulty: Hard
Topic: Odds of guessing a query ID

A DNS query carries a 16-bit ID. An attacker sends 1,000 forged replies with different IDs before the real answer arrives. About what chance has one of them of matching?

A. 50%
B. 15%
C. 1.5%
D. 0.15%

Answer: C

Explanation: A 16-bit ID has 65,536 values. One thousand guesses cover 1,000 ÷ 65,536, which is about 1.5 per cent.

### CN - MCQ - 12.2.5
Difficulty: Medium
Topic: DNS and failover

How can DNS help when one of a site's servers fails?

A. The root reassigns the name
B. Its record is removed
C. Browsers repair the server
D. Routers move the server

Answer: B

Explanation: Health checks detect the failure, and the authoritative server stops returning that address. A short TTL makes clients move quickly.

### CN - MCQ - 12.2.6
Difficulty: Medium
Topic: Who manages example.com

Who manages the names below example.com, such as www.example.com?

A. The root servers
B. The browser's vendor
C. The domain's owner
D. The user's ISP

Answer: C

Explanation: Control of each part of the namespace is delegated down. The owner of example.com runs the servers for it.

### CN - MCQ - 12.2.7
Difficulty: Easy
Topic: Record for an IPv6 address

Which DNS record would hold the address 2001:db8::1 for a name?

A. AAAA
B. NS
C. A
D. MX

Answer: A

Explanation: An AAAA record holds the IPv6 address for a name.

### CN - MCQ - 12.2.8
Difficulty: Medium
Topic: What DNSSEC provides

What does DNSSEC give a resolver?

A. Faster lookups
B. Hiding of the questions asked
C. Free cache space
D. Proof of authenticity

Answer: D

Explanation: DNSSEC adds signatures to records so a resolver can check they came from the owner and were not altered. It does not hide who asked.

### CN - MCQ - 12.2.9
Difficulty: Medium
Topic: Following a redirect

A request to /old returns 301 with a Location header of /new, and /new returns 200. How many requests does the client make in total?

A. 1
B. 4
C. 3
D. 2

Answer: D

Explanation: The first request gets the redirect, and the client follows it with a second request to /new.

### CN - MCQ - 12.2.10
Difficulty: Hard
Topic: Bytes read from a response

A response has 200 bytes of headers, a blank line of 2 bytes, and a body announced as 1,000 bytes by its length header. How many bytes does the client read in total?

A. 1,000
B. 1,200
C. 1,202
D. 1,400

Answer: C

Explanation: The client reads the headers, the blank line and the body: 200 + 2 + 1,000 = 1,202 bytes.

### CN - MCQ - 12.2.11
Difficulty: Medium
Topic: Job of a recursive resolver

What does a recursive resolver do for a client?

A. Finds the answer for it
B. Assigns its IP address
C. Holds the client's files
D. Forwards its web pages

Answer: A

Explanation: The client asks once, and the resolver does all the querying needed to find the answer and returns it.

### CN - MCQ - 12.2.12
Difficulty: Medium
Topic: Why a hierarchy

Why does DNS use a hierarchy of names instead of one big list?

A. Names would be too long otherwise
B. Routers need a tree
C. Addresses must be sorted
D. Management and load are shared

Answer: D

Explanation: Each level hands control of its part to others, so no single server or organisation has to know or manage every name.

### CN - MCQ - 12.2.13
Difficulty: Easy
Topic: What an authoritative server is

What is an authoritative DNS server?

A. Holds a domain's records
B. A server run by each browser
C. A server that blocks bad sites
D. A server that just caches answers

Answer: A

Explanation: An authoritative server stores the real records for a domain and gives the official answer.

### CN - MCQ - 12.2.14
Difficulty: Medium
Topic: Changing a server's address

A company moves its website to a new server with a new IP address. Why can users keep using the same name?

A. Users receive the new address by email
B. DNS gives the new address
C. IP addresses cannot change
D. Routers update every browser

Answer: B

Explanation: Users only know the name. The company edits the record, and DNS gives out the new address from then on.

### CN - MCQ - 12.2.15
Difficulty: Easy
Topic: What DNS spoofing is

What is DNS spoofing?

A. Sending a forged answer
B. Copying a zone file
C. Resetting a router
D. Cutting a cable in a data centre

Answer: A

Explanation: The attacker sends a false reply that looks like a real answer, hoping the resolver accepts it.

### CN - MCQ - 12.2.16
Difficulty: Hard
Topic: Messages for a full lookup

A client asks its resolver for a name. The resolver has an empty cache and asks a root server, a .com server and the authoritative server, each answering once. How many DNS messages are sent in total, counting every query and every reply?

A. 4
B. 6
C. 8
D. 10

Answer: C

Explanation: The client and resolver exchange 2 messages. The resolver exchanges 2 messages with each of the 3 servers, which is 6. The total is 2 + 6 = 8.

### CN - MCQ - 12.2.17
Difficulty: Hard
Topic: Retrying PUT but not POST

A network error hides the reply to a request. Why is it safe to repeat a PUT automatically but not a POST?

A. Repeating a PUT changes nothing
B. POST requests lose their body on resend
C. PUT has no status code
D. PUT requests are very small

Answer: A

Explanation: A PUT sets a resource to a given state, so doing it twice has the same effect as once. A POST may create a new item each time, so a repeat could duplicate it.

### CN - MCQ - 12.2.18
Difficulty: Hard
Topic: Time users reach a dead server

A health check notices a failed server 30 s after it fails and removes its record. Resolvers cache the answer for 60 s. In the worst case, for how long after the failure can users still be sent to the dead server?

A. 120 s
B. 90 s
C. 60 s
D. 30 s

Answer: B

Explanation: The record stays published for 30 s, and a resolver may have cached it just before it was removed, for another 60 s. The worst case is 30 + 60 = 90 s.

### CN - MCQ - 12.2.19
Difficulty: Medium
Topic: Record for mail

Which record tells other servers where to deliver email for a domain?

A. A
B. MX
C. NS
D. TXT

Answer: B

Explanation: An MX record names the mail server for the domain.

### CN - MCQ - 12.2.20
Difficulty: Easy
Topic: Top of the DNS hierarchy

What sits at the top of the DNS hierarchy?

A. A host name
B. An authoritative server
C. The root
D. A top-level domain

Answer: C

Explanation: All names hang below the root, which is written as a single dot at the end of a full name.

### CN - MCQ - 12.2.21
Difficulty: Medium
Topic: Lowering a TTL before a move

Why does an administrator lower a record's TTL before moving a site to a new address?

A. The root servers need it to be low
B. Users get faster lookups
C. Old copies expire sooner
D. The record is smaller

Answer: C

Explanation: Cached copies last up to their old TTL. A short TTL set in advance means the change spreads quickly once it is made.

### CN - MCQ - 12.2.22
Difficulty: Easy
Topic: Meaning of TTL

What does the TTL on a DNS record control?

A. Its size in bytes
B. Which server owns it
C. How many hops it travels
D. How long to cache it

Answer: D

Explanation: The TTL is the time in seconds that a resolver may keep the record before asking again.

### CN - MCQ - 12.2.23
Difficulty: Easy
Topic: Top-level domain of a name

What is the top-level domain of shop.example.org?

A. shop.example
B. shop
C. example
D. org

Answer: D

Explanation: The top-level domain is the last label of the name, which is org.

### CN - MCQ - 12.2.24
Difficulty: Medium
Topic: Who does the work

A client sends a recursive query to its resolver. Who must find the full answer?

A. The resolver
B. The client
C. The web server
D. The root server

Answer: A

Explanation: A recursive query asks the resolver to do the whole job and return the final answer.

### CN - MCQ - 12.2.25
Difficulty: Easy
Topic: Number of root server names

How many root server names, lettered A to M, are there?

A. 100
B. 13
C. 5
D. 26

Answer: B

Explanation: There are 13 root server names, A to M. Each is served by many machines around the world.

### CN - MCQ - 12.2.26
Difficulty: Easy
Topic: Who starts an HTTP exchange

Who starts an HTTP exchange?

A. The resolver
B. The server
C. The router
D. The client

Answer: D

Explanation: A client sends a request and the server answers with a response.

### CN - MCQ - 12.2.27
Difficulty: Easy
Topic: Meaning of status class 4xx

What does a status code starting with 4 mean?

A. The client was redirected
B. The server made an error
C. The request succeeded
D. The client made an error

Answer: D

Explanation: Codes from 400 to 499 report a problem with the request itself, such as 404 for a page that does not exist.

### CN - MCQ - 12.2.28
Difficulty: Easy
Topic: What GeoDNS does

What does GeoDNS do?

A. Measures the user's speed
B. Hides the user's location
C. Gives a nearby address
D. Shortens every name

Answer: C

Explanation: GeoDNS gives different answers depending on where the query comes from, so users are sent to a nearby server.

### CN - MCQ - 12.2.29
Difficulty: Medium
Topic: What statelessness means for clients

HTTP is stateless. What follows for each request?

A. The server keeps the client's session open
B. The request is sent twice
C. It must carry what the server needs
D. The client waits for the server to call

Answer: C

Explanation: The server does not remember earlier requests, so every request has to include everything required to handle it.

### CN - MCQ - 12.2.30
Difficulty: Easy
Topic: Reply when answer unknown

In iterative resolution, what does a server return if it does not know the answer?

A. A new domain name
B. A referral
C. An error and nothing else
D. The user's own address

Answer: B

Explanation: The server points the resolver to a server closer to the answer, such as the .com servers, and the resolver asks there.
