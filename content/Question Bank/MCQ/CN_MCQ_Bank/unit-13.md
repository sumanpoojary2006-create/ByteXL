# Unit 13: Web, Application Protocols & Network Programming

## Set 1

### CN - MCQ - 13.1.1
Difficulty: Medium
Topic: What multiplexing gives HTTP/2

What does HTTP/2 multiplexing let a browser do that HTTP/1.1 on one connection could not?

A. Skip the request headers
B. Avoid sending a response
C. Use a different port per file
D. Run requests together

Answer: D

Explanation: HTTP/2 interleaves many streams on a single connection, so a slow response does not hold up the others.

### CN - MCQ - 13.1.2
Difficulty: Easy
Topic: Transport used by HTTP/3

Which transport does HTTP/3 run over?

A. Plain IP packets
B. TCP with extra headers
C. QUIC, carried on UDP
D. A new kind of cable

Answer: C

Explanation: HTTP/3 uses QUIC, which provides reliable streams on top of UDP datagrams.

### CN - MCQ - 13.1.3
Difficulty: Easy
Topic: Call that starts a client

Which socket call does a TCP client use to start a connection to a server?

A. connect
B. accept
C. listen
D. bind

Answer: A

Explanation: A client calls connect with the server's address and port. The server side uses bind, listen and accept.

### CN - MCQ - 13.1.4
Difficulty: Easy
Topic: Header that sets a cookie

Which response header does a server use to give a browser a cookie?

A. Set-Cookie
B. Accept
C. Content-Type
D. Location

Answer: A

Explanation: The server sends Set-Cookie in its response, and the browser sends the cookie back in a Cookie header on later requests.

### CN - MCQ - 13.1.5
Difficulty: Medium
Topic: Live updates in one direction

A page needs live updates from the server, but never sends messages back. Which technique is the simplest fit?

A. WebSocket
B. FTP
C. Repeated page reloads
D. Server-Sent Events

Answer: D

Explanation: Server-Sent Events keep one HTTP response open and let the server stream events to the page. A WebSocket's two-way channel is more than this case needs.

### CN - MCQ - 13.1.6
Difficulty: Easy
Topic: Request without credentials

A client asks for a protected page without sending any credentials. Which status does the server normally return?

A. 404
B. 401
C. 500
D. 200

Answer: B

Explanation: A 401 response tells the client that it must authenticate first. A 403 would mean that the client is known but not permitted.

### CN - MCQ - 13.1.7
Difficulty: Hard
Topic: Bandwidth saved by a compact format

A service handles 10,000 calls per second. Each message is 1,000 bytes as JSON, or 400 bytes in a binary format. How many megabits per second does the binary format save?

A. 6
B. 24
C. 48
D. 80

Answer: C

Explanation: Each call saves 600 bytes, so 10,000 calls save 6,000,000 bytes per second. That is 6,000,000 × 8 = 48,000,000 bits, or 48 Mbps.

### CN - MCQ - 13.1.8
Difficulty: Medium
Topic: Using a fresh cached copy

A response was cached with max-age=60. The browser needs it again 30 s later. What does it do?

A. Uses the cached copy
B. Asks the server again
C. Asks for a smaller copy
D. Deletes the copy

Answer: A

Explanation: The copy is still fresh for another 30 s, so the browser can use it without contacting the server.

### CN - MCQ - 13.1.9
Difficulty: Medium
Topic: Mail kept on the server

Which protocol keeps mail on the server, so several devices see the same folders?

A. SMTP
B. MIME
C. POP3
D. IMAP

Answer: D

Explanation: IMAP works on the mailbox where it is stored, so every device sees the same messages and folders.

### CN - MCQ - 13.1.10
Difficulty: Hard
Topic: Restricted firewall and file transfer

A firewall allows only outbound traffic to port 22. Which file transfer can work through it?

A. Both of them
B. SFTP
C. Neither of them
D. FTP

Answer: B

Explanation: SFTP travels inside an SSH session on port 22. FTP needs separate control and data connections on other ports.

## Set 2

### CN - MCQ - 13.2.1
Difficulty: Hard
Topic: Size of a MIME attachment

MIME writes binary attachments as text using base64, which turns every 3 bytes into 4 characters. How many bytes does a 3,000-byte attachment occupy?

A. 3,000
B. 3,400
C. 4,000
D. 4,500

Answer: C

Explanation: Every 3 bytes become 4, so the size grows by a factor of 4/3. That gives 3,000 × 4 ÷ 3 = 4,000 bytes.

### CN - MCQ - 13.2.2
Difficulty: Easy
Topic: Order of server calls

Which order of socket calls prepares a TCP server to accept clients?

A. connect, bind, listen, accept
B. socket, bind, listen, accept
C. accept, bind, socket, listen
D. listen, socket, accept, bind

Answer: B

Explanation: The server creates a socket, binds it to its address and port, starts listening, and then accepts each incoming connection.

### CN - MCQ - 13.2.3
Difficulty: Medium
Topic: Meaning of 304

A browser asks whether its cached copy is still current, and the server replies 304. What does this mean?

A. Keep using the cached copy
B. The page has moved elsewhere for good
C. The page was deleted
D. The user must log in

Answer: A

Explanation: A 304 Not Modified response has no body. The browser keeps using the copy it already holds.

### CN - MCQ - 13.2.4
Difficulty: Hard
Topic: Sockets held by a busy server

A TCP server has one listening socket and has accepted 3 clients that are still connected. How many sockets does it hold?

A. 1
B. 3
C. 4
D. 6

Answer: C

Explanation: Each accepted client has its own connected socket, which makes 3. Together with the listening socket there are 4.

### CN - MCQ - 13.2.5
Difficulty: Easy
Topic: Why cookies exist

HTTP is stateless. What are cookies used for?

A. To recognise a returning user
B. To choose the server
C. To speed up the cable
D. To store the whole web page you visit

Answer: A

Explanation: Each request is handled on its own, so a cookie gives the server a token it can use to recognise a returning user.

### CN - MCQ - 13.2.6
Difficulty: Medium
Topic: Why SFTP differs from FTP

How does SFTP differ from FTP?

A. It sends just text
B. It uses a separate data port
C. It needs no server
D. It runs inside SSH

Answer: D

Explanation: SFTP carries file commands and data over one SSH connection, which also protects them from eavesdroppers.

### CN - MCQ - 13.2.7
Difficulty: Easy
Topic: What a cache saves

What does an HTTP cache save?

A. The server's disk space
B. The user's password
C. Repeat server trips
D. The DNS records

Answer: C

Explanation: A cached response can be reused instead of fetching the same data again, which saves time and bandwidth.

### CN - MCQ - 13.2.8
Difficulty: Medium
Topic: What a WebSocket gives

What does a WebSocket give that plain request and response does not?

A. Cached pages
B. Faster physical cables in the walls
C. A bigger header
D. Two-way messages

Answer: D

Explanation: After an upgrade handshake, client and server can send messages to each other whenever they like over the same connection.

### CN - MCQ - 13.2.9
Difficulty: Easy
Topic: A head-of-line problem in HTTP/1.1

On one HTTP/1.1 connection, a slow response delays the ones queued behind it. What is this called?

A. Compression of the headers
B. Cache poisoning
C. Connection migration
D. Head-of-line blocking

Answer: D

Explanation: Responses come back in order on one connection, so one slow response holds up the rest.

### CN - MCQ - 13.2.10
Difficulty: Easy
Topic: Protocol for sending mail

Which protocol carries a message from a mail client to its server for delivery?

A. IMAP
B. SMTP
C. POP3
D. FTP

Answer: B

Explanation: SMTP is used to send mail, both from the client to its server and between mail servers.

### CN - MCQ - 13.2.11
Difficulty: Hard
Topic: Load from polling

1,000 browsers each poll a server every 2 s for updates. How many requests per second does the server receive from polling?

A. 2,000
B. 1,000
C. 500
D. 50

Answer: C

Explanation: Each browser makes 1 request every 2 s, which is 0.5 per second. A thousand browsers make 1,000 × 0.5 = 500 requests per second.

### CN - MCQ - 13.2.12
Difficulty: Hard
Topic: Time saved by multiplexing

A page needs 6 small files. HTTP/1.1 on one connection fetches them one after another, and each request-reply takes a 50 ms round trip. HTTP/2 sends all 6 requests together. How much time does HTTP/2 save, ignoring setup and transfer time?

A. 50 ms
B. 250 ms
C. 300 ms
D. 350 ms

Answer: B

Explanation: HTTP/1.1 needs 6 × 50 = 300 ms. HTTP/2 needs one round trip of 50 ms, so it saves 300 − 50 = 250 ms.

### CN - MCQ - 13.2.13
Difficulty: Easy
Topic: Use of a bearer token

A client sends a bearer token in an Authorization header. What does the token represent?

A. The server's address
B. The client's IP address
C. The size of the response
D. Earlier approval

Answer: D

Explanation: The token is handed out after a successful login. Presenting it later shows that the client already proved who it is.

### CN - MCQ - 13.2.14
Difficulty: Easy
Topic: Difference between 401 and 403

What does a 403 response mean?

A. Server crashed
B. Known client, not permitted
C. Unknown client, log in first
D. Page not found

Answer: B

Explanation: A 403 means that the server understood the request, and may know who the client is, but refuses it. A 401 asks the client to authenticate.

### CN - MCQ - 13.2.15
Difficulty: Easy
Topic: Port of SSH

Which port does SSH use by default?

A. 22
B. 80
C. 21
D. 443

Answer: A

Explanation: SSH listens on port 22 unless it is configured otherwise.

### CN - MCQ - 13.2.16
Difficulty: Medium
Topic: Why gRPC suits streaming

Why does gRPC suit calls that stream many messages?

A. It runs on HTTP/2 streams
B. It avoids using the network
C. It uses plain text lines
D. It needs a new connection per message

Answer: A

Explanation: gRPC uses HTTP/2 streams, which can carry many messages in either direction on one connection.

### CN - MCQ - 13.2.17
Difficulty: Medium
Topic: What accept returns

A listening server calls accept when a client connects. What does it get back?

A. A new port number alone
B. The same listening socket
C. A socket for that client
D. A copy of the client's file

Answer: C

Explanation: The listening socket stays open for more clients, and accept returns a separate connected socket for each one.

### CN - MCQ - 13.2.18
Difficulty: Medium
Topic: Purpose of HttpOnly

A cookie is marked HttpOnly. What does this stop?

A. The server setting the cookie
B. The cookie expiring
C. The browser sending the cookie
D. Scripts reading the cookie

Answer: D

Explanation: The browser hides an HttpOnly cookie from scripts in the page, so a script cannot read it, though the browser still sends it with requests.

### CN - MCQ - 13.2.19
Difficulty: Medium
Topic: Why FTP is awkward for firewalls

Why is FTP awkward for firewalls?

A. It runs on a single well-known port
B. It needs several connections
C. It has no passwords
D. It uses no addresses

Answer: B

Explanation: FTP opens a control connection and then separate data connections, so a firewall has to allow and track more than one flow.

### CN - MCQ - 13.2.20
Difficulty: Medium
Topic: POP3 versus IMAP

How does POP3 usually treat mail on the server?

A. Downloads and deletes it
B. Leaves it unread
C. Sends it onward
D. Keeps it and syncs the folders

Answer: A

Explanation: POP3 fetches messages to one device and normally removes them from the server, unlike IMAP.

### CN - MCQ - 13.2.21
Difficulty: Easy
Topic: Format of gRPC messages

Which kind of encoding does gRPC normally use for its messages?

A. Compact binary
B. Spreadsheet files
C. Image files
D. Plain text pages

Answer: A

Explanation: gRPC defaults to Protocol Buffers, a compact binary format that is smaller than JSON.

### CN - MCQ - 13.2.22
Difficulty: Easy
Topic: What QUIC is built on

What does QUIC use to carry its packets?

A. TCP segments
B. Ethernet cables
C. Email messages
D. UDP datagrams

Answer: D

Explanation: QUIC builds its own reliable streams on UDP, which lets it avoid the limits of TCP.

### CN - MCQ - 13.2.23
Difficulty: Medium
Topic: Directive that forbids caching

Which Cache-Control setting tells caches not to store a response at all?

A. public
B. max-age=0
C. must-revalidate
D. no-store

Answer: D

Explanation: The no-store directive asks every cache to keep nothing, which suits private or sensitive responses.

### CN - MCQ - 13.2.24
Difficulty: Medium
Topic: Why HPACK helps

What is the purpose of header compression in HTTP/2?

A. To shrink the response body
B. To hide the headers from routers
C. To avoid repeating headers
D. To change the port

Answer: C

Explanation: Many requests carry nearly the same headers. HTTP/2 sends only what has changed, which saves bytes.

### CN - MCQ - 13.2.25
Difficulty: Medium
Topic: Connection migration

A phone moves from Wi-Fi to mobile data in the middle of a download over HTTP/3. What helps the connection survive?

A. A connection ID
B. A new handshake each time
C. A longer cable
D. The old IP address

Answer: A

Explanation: QUIC identifies a connection by an ID in its packets instead of by the IP addresses and ports, so the connection continues from the new address.

### CN - MCQ - 13.2.26
Difficulty: Hard
Topic: Cost of cookies on requests

A browser sends 5 cookies of 400 bytes each with every request to a site. A page makes 20 requests to that site. How many bytes of cookies are sent for the page?

A. 400,000
B. 40,000
C. 8,000
D. 2,000

Answer: B

Explanation: The cookies add 5 × 400 = 2,000 bytes to each request. Twenty requests carry 20 × 2,000 = 40,000 bytes.

### CN - MCQ - 13.2.27
Difficulty: Easy
Topic: What long polling does

What does a server do in long polling when it has nothing to send yet?

A. Sends an empty page
B. Closes the connection
C. Holds the request
D. Sends the request back

Answer: C

Explanation: The server keeps the request waiting and answers only when an update arrives. The client then asks again.

### CN - MCQ - 13.2.28
Difficulty: Easy
Topic: What a REST URL names

In a REST API, what does a URL such as /orders/42 name?

A. A server
B. A function call
C. A resource
D. A cable

Answer: C

Explanation: REST models the service as resources, each with its own URL, and uses the HTTP methods to act on them.

### CN - MCQ - 13.2.29
Difficulty: Medium
Topic: Basic authentication header

A request carries a Basic authentication header with the username and password written in base64. What does this tell you?

A. Anyone can decode it
B. It is protected from everyone
C. The server cannot read it
D. It works one time

Answer: A

Explanation: Base64 is just a way of writing bytes as text. It hides nothing, so the credentials must be sent over a protected link.

### CN - MCQ - 13.2.30
Difficulty: Hard
Topic: Streams stalled by one loss

Ten streams share one connection and one packet is lost. Over HTTP/2 on TCP all ten streams wait, while over HTTP/3 only the stream with the lost data waits. How many more streams stall under HTTP/2?

A. 10
B. 9
C. 5
D. 1

Answer: B

Explanation: HTTP/2 stalls all 10 streams and HTTP/3 stalls just 1. The difference is 10 − 1 = 9.
