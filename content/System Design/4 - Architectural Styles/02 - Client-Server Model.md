## Introduction

Ritika builds an attendance app for her department. Students open it in class, it checks that they are connected to the classroom's wifi network, and if they are, it marks them present.

It works for a week. In the second week the attendance figures stop matching the room. Thirty-one present, nineteen visible.

The flaw is not in her logic, which is sound. It is in *where the logic runs*. The check happens on the student's phone, and the phone then tells the server "the check passed, mark me present". A student who understood this simply sent that second message directly, from anywhere, using a tool that took him fifteen minutes to find. He did not break into anything. He used the interface exactly as designed, having noticed that the design asked his phone a question and then believed the answer.

Ritika's mistake has a name and a rule attached to it, and both belong to the oldest arrangement in distributed computing.

**Definition:** The `client-server model` is an architecture in which one party, the `client`, requests a service, and another party, the `server`, provides it, with the server holding authority over shared state and the client holding none.

![Ritika's server records thirty-one students because it trusts client-side Wi-Fi claims even though only nineteen are in the room](images/02_intro_ritika_client_trust.png)

## Asymmetry Is the Point

The essential feature is not that there are two programs. It is that the two are not equals.

```text
  +----------+   1. request  (what I want)     +------------------+
  |          | ------------------------------> |                  |
  |  Client  |                                 |     Server       |
  |          | <------------------------------ |                  |
  +----------+   2. response (what is true)    +------------------+
                                                        |
                                                        v
                                               +------------------+
                                               |  Authoritative   |
                                               |  state           |
                                               +------------------+
```

The client initiates and the server responds. The client may be many, the server is few. And crucially, the server holds the authoritative copy of shared state, while the client holds a view of it that may be stale, incomplete, or deliberately falsified.

That asymmetry is why the model exists at all. The reason a bank does not let your phone keep your balance is not performance, it is authority. When two parties disagree about a fact, somebody must be right, and the client-server model designates who.

## Never Trust the Client

This is the rule Ritika broke, and it deserves stating in its strongest form: **anything running on the client can be read, modified, replayed, or fabricated by whoever controls that device.**

Not "might be", by a sophisticated attacker. Will be, eventually, by an ordinary undergraduate with a free tool. A mobile app can be decompiled. A web page's JavaScript is delivered to the reader in full. Network traffic can be intercepted and replayed. There is no code you can ship to a device you do not control that will remain a secret from its owner.

The consequences are practical and specific:

- **Validation on the client is a courtesy, not a control.** Checking that an amount is positive in the browser gives fast feedback to honest users. The same check must exist on the server, because that is where it is enforceable.
- **The client may state facts about itself, never conclusions.** Ritika's phone may report which network it is on and where it thinks it is; the server decides whether that constitutes presence, and applies its own corroboration.
- **Prices, permissions, and identity are server facts.** A request saying "purchase item 42 for ₹1" specifies which item, and the server looks up the price. A request saying "I am an administrator" is noise.
- **Hidden is not secure.** A disabled button, a removed menu item, and an unguessable URL are all client-side, and none of them is authorisation.

Ritika's fix is architectural rather than defensive. The server, not the phone, must be the one to establish presence, using something the student cannot assert on their own behalf: a code displayed on the classroom projector and rotated every thirty seconds, or a signed token from the network equipment. The general shape of the fix is always the same: **move the decision to the side that has the authority, and give it evidence the other side cannot manufacture.**

![Ritika explains a request-response sequence in which the server validates, authorizes, and owns attendance state](images/02_concept_server_authority.png)

## The Request-Response Cycle, and Who Remembers What

The interaction is a cycle: the client sends a request, the server processes it and replies, and the connection's job is done. Everything about a web system is elaboration on those two steps.

The interesting design question is what happens between cycles, and it splits into two approaches.

A **stateful** server remembers something about each client between requests, typically a session held in the server's memory. It is convenient, since the server can simply recall who you are, and it has one severe consequence at scale: that particular server must handle all your subsequent requests, because it is the only one that remembers you. Add a second server and you now need either sticky sessions, which undermine load balancing, or a shared session store, which is a new component with its own availability problem.

A **stateless** server remembers nothing. Every request carries everything needed to process it, usually a signed token proving identity. Any server can handle any request, so adding capacity is simply adding machines, and losing a machine loses nothing but the requests in flight. The cost is that each request is larger and the token must be verified every time, and that invalidating a token before it expires needs extra machinery.

Statelessness is the property that makes horizontal scaling straightforward, which is why nearly every modern web architecture chooses it and pushes state into a database or cache that is explicitly designed to be shared. This will matter again in the lessons on REST and on load balancing, and it is the single most consequential choice in this lesson.

## Thin and Thick Clients

How much work the client does is a spectrum, and it has swung back and forth over four decades.

A **thin client** does little more than display what the server sends and forward what the user does. A traditional server-rendered web page is close to this. The benefits are that updates happen instantly for everyone, since there is nothing to deploy to devices, and that very little logic is exposed. The costs are a round trip for every interaction and an application that is useless without connectivity.

A **thick client** holds significant logic and state locally: a mobile app, a single-page web application, a desktop program. It is responsive, it can work offline, and it takes load off the server. It also has to be updated on devices you do not control, meaning old versions live for months, and it exposes whatever logic it contains.

The rule that keeps a thick client safe is a distinction worth writing down: **put presentation and convenience logic on the client, and put every rule whose violation would cost you something on the server.** A form that shows "password too short" as you type is convenience, and duplicating that rule on the client is right. A rule that a refund may not exceed the original payment is protection, and it may exist on the client only as a hint, never as the enforcement.

## Tiers, and Where Trust Sits

The model generalises into layers of clients and servers, and the tier language is worth knowing because you will meet it in documents.

**Two-tier** is a client talking straight to a database. It is quick to build, and it is a security problem in almost every real setting, because the client holds database credentials and the database's permission system is the only thing standing between a curious user and every row in every table.

**Three-tier** inserts an application server between them: presentation, application logic, data. The client never touches the database, and business rules have exactly one home. This is the default shape of nearly every system you will build.

**N-tier** extends it further with caches, gateways, and separate services, which is where the rest of this module lives.

The important observation across all three is where the trust boundary sits. It is always the line between what you control and what you do not, and in three-tier architecture that line is at the application server. Everything on the far side of it is input to be validated. Nothing on the far side of it is evidence, unless something on your side signed it.

## Client-Server at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Client</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Server</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who initiates</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Always</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Waits and responds</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Holds authority over shared state</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Never</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Always</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Trusted by the other side</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, ever</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, once its identity is verified</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Right home for validation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">For feedback</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">For enforcement</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effect of failure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One user affected</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Everyone affected</td>
    </tr>
  </tbody>
</table>

That final row names the model's structural weakness. Concentrating authority in one place concentrates failure there too, and a server that is down is a system that is down for everybody. Load balancing and replication, later in this course, exist to soften that, and the peer-to-peer lesson later in this module describes the architecture that rejects the premise altogether.

## Your Turn

Take an app on your phone and work out, from the outside, which decisions it makes locally and which it defers to a server.

The method is simple: turn off your network connection and use the app. Whatever still works is client-side. Whatever fails, or shows stale data, or refuses to proceed, is server-side. Write two lists. Then ask, for every item in the client-side list, what would happen if a user could set that value to anything they liked. Most items will be harmless, a theme preference, a scroll position. One or two will not be, and those are the interesting ones.

Then design Ritika's fix properly. Write down the exact sequence of messages between phone and server that would let the server establish that a student is physically in the room, under the constraint that the phone may lie about anything it knows and the student is a competent programmer who wants a day off. You will find that every workable answer has the same shape: the server issues something short-lived that the student can only obtain by being present, and the phone merely relays it. Recognising that shape is worth more than any specific protocol, and the next lesson turns to the conventions that make client-server exchanges predictable enough to build on.
