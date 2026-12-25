## Introduction

A professor records a four-gigabyte lecture series and puts it on the department server for six hundred students to download before the exam.

The department's uplink is 100 megabits per second. If all six hundred download at once, each gets about 170 kilobits per second, and a four-gigabyte file takes just over two days. The server is not broken and the file is not large by modern standards. The arithmetic is simply fixed: one source, six hundred consumers, one pipe.

A student sets up a torrent instead. The first few students download from the professor's machine, and the moment they have any part of the file, they begin serving that part to others. Within twenty minutes there are two hundred sources. Within an hour most students have the full series.

Look carefully at what changed, because it is not a speed trick. In the client-server version, every additional student made things worse for everyone. In the second version, **every additional student made things better**, because each one brought upload capacity along with their demand. That inversion is the entire reason this architecture exists.

**Definition:** A `peer-to-peer` architecture is one in which every participant, called a `peer`, acts as both client and server, contributing resources to the network as well as consuming them, with no central server holding authority over the shared data.

![A professor compares one server delivering a lecture series to six hundred students with students sharing chunks peer to peer](images/08_intro_lecture_peer_distribution.png)

## Capacity That Grows With Demand

The distinguishing property is worth stating precisely, because it is the only thing peer-to-peer offers that no amount of money spent on client-server will replicate.

In client-server, capacity is provisioned and demand is variable, so the system is either wasting money or falling over. Each new user consumes a share of a fixed resource.

In peer-to-peer, each new user brings resources: bandwidth, storage, sometimes computation. The supply curve rises with the demand curve. A file with a million interested peers is *easier* to obtain than one with three, which is exactly backwards from every other architecture in this module and is why a popular torrent is fast and an obscure one is unavailable.

The second property is the absence of a single point of failure. There is no server to take down, no company to shut off the service, no data centre whose outage stops everything. Whether that is a feature or a liability depends entirely on what the system is for, which the last section returns to.

![A peer mesh continues after one peer fails and finds a distributed hash table key in a few hops](images/08_concept_peer_mesh_dht_wide.png)

## Three Generations of Design

Peer-to-peer systems differ mainly in how a peer finds what it is looking for, and the three approaches are best understood as answers to that one question.

**Centralised index, distributed transfer.** An early design, and Napster's: a central server holds the index of who has what, and peers transfer directly between themselves. Lookup is fast and simple, and the index is a single point of failure and a single point of legal and operational responsibility, which is what ended Napster while the transfers themselves were never centralised.

**Unstructured, with flooding.** Gnutella's answer: no index at all, peers ask their neighbours, who ask their neighbours, up to a hop limit. Nothing is central and nothing can be shut down. The cost is that search traffic grows alarmingly with network size, and, more seriously, **a failed search proves nothing**: a rare file may exist just beyond your hop limit, so the network cannot tell you it is absent, only that you did not find it.

**Structured, with a distributed hash table.** The mature answer, used by Kademlia, Chord, and by modern BitTorrent for trackerless operation. It deserves a proper explanation because it is elegant.

Every peer and every piece of content is assigned an identifier from the same large space, typically a 160-bit hash. A key is stored at the peer whose identifier is numerically closest to it. Each peer keeps a routing table containing not every peer, which would be impossible, but a set of peers at exponentially increasing distances in the identifier space: some very close, fewer further away, a handful far off.

To find a key, a peer forwards the request to whichever peer in its table is closest to the target. That peer does the same. Each hop at least halves the remaining distance, so a network of a million peers is traversed in about twenty hops. **Lookup cost grows logarithmically with network size, and no peer needs global knowledge.** This is the same consistent-hashing idea that appears again in the sharding lesson later in this course, and meeting it twice in different guises is worth noticing.

```text
   Client-server                    Peer-to-peer (DHT)

     [ Server ]                      P --- P --- P
    /  /  |  \ \                     | \  /  \  /|
   C  C   C   C C                    P --P----P--P
                                      \  |    |  /
  fixed capacity                       P-P----P-P
  divided among clients
                                  each peer routes toward the
                                  peer whose id is closest to
                                  the key, ~log(N) hops
```

## What Makes This Genuinely Hard

Peer-to-peer trades a set of easy problems for a set of hard ones, and each is worth knowing before proposing it for anything.

**Churn.** Peers join and leave constantly, without warning, and with no obligation to anyone. A design that assumes a peer holding your data will still be there in an hour is wrong. The standard countermeasure is redundancy: store each item on several peers and continuously repair the replication level as peers vanish, which means the network is doing maintenance work permanently.

**Bootstrapping.** A new peer knows nothing and must find at least one other peer to begin. Almost every real system solves this with a small set of well-known bootstrap nodes, which is a quiet piece of centralisation in an otherwise decentralised design, and a real dependency.

**NAT traversal.** Most peers sit behind home routers that permit outbound connections and block inbound ones, so two peers frequently cannot connect directly at all. The workarounds, hole punching and relays such as STUN and TURN, are the reason WebRTC has such a complex connection setup, and relays reintroduce servers.

**Trust, which is the deepest problem.** With no authority, how do you know a peer sent you the correct data rather than corrupted or malicious content? The answer is cryptographic rather than social: content is addressed by its own hash, so a receiver verifies what arrives against the identifier it asked for, and a liar is detected immediately. This is exactly what BitTorrent's piece hashes and IPFS's content addressing do. It works, and it means the system can only guarantee integrity, not honesty about anything unverifiable.

**Sybil attacks.** Identities are cheap, so an attacker can create thousands of fake peers to dominate routing or voting. Defences involve making identity expensive, which is precisely what proof of work and proof of stake do in blockchain systems.

**Free riding.** Peers that consume without contributing degrade the network for everyone. BitTorrent's tit-for-tat mechanism, preferentially uploading to peers who upload to you, is a well-studied answer, and it works because participation is voluntary and reciprocal.

**No authority means no takedown.** Illegal, harmful, or simply wrong content cannot be removed once distributed, and nobody can be compelled to remove it. This is deliberate in some systems and a serious liability in others.

## Where It Is Actually Used

Worth grounding, since students often think of peer-to-peer as historical.

**BitTorrent** for large file distribution, including entirely legitimate uses such as Linux distributions and game updates. **Blockchain networks**, where the peer-to-peer layer distributes transactions and blocks and the consensus layer decides truth. **IPFS**, content-addressed distributed storage. **WebRTC**, which powers browser-to-browser video calls and is the reason a two-person call can avoid a server entirely while a fifty-person call cannot. **Local device discovery**, such as file sharing between phones on the same network.

The pattern across all of them: peer-to-peer suits distributing large immutable content, and suits systems whose whole purpose is the absence of an authority. It suits almost nothing else.

## Peer-to-Peer at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Client-server</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Peer-to-peer</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Effect of a new user</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Consumes capacity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adds capacity</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authority over data</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The server</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nobody, by design</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity guaranteed by</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Trusting the server</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Content hashes you verify yourself</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Consistent updates</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Straightforward</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very hard, needs consensus</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Best for</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mutable state, transactions, control</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Large immutable content, censorship resistance</td>
    </tr>
  </tbody>
</table>

The fourth row is where most enthusiastic proposals die. Peer-to-peer distributes immutable content beautifully and coordinates changing state very badly, because agreeing on a single current value among untrusted parties with no authority is the hardest problem in distributed systems. Blockchain is an entire architecture built to solve that one problem, and its costs, in energy, latency, and throughput, are a measure of how hard it is.

## Your Turn

Work out the arithmetic that started this lesson for a case of your own. Take a file size, a number of simultaneous recipients, and a server uplink speed, and compute how long the last recipient waits in a client-server model. Then compute the peer-to-peer case roughly, assuming each peer that has finished can upload at a typical home speed, and note how quickly the number of sources grows.

Then take a system you use daily that is client-server, an email service, a messaging app, a bank, and write down honestly what would break if it were peer-to-peer. For each, name the specific mechanism you would need to replace: who decides your balance, who ensures a message is not modified, who removes abusive content, who lets you recover an account when your device is lost.

You will find that the systems where peer-to-peer fails are the ones whose central purpose is authority over changing state, and the ones where it wins are the ones distributing something fixed that anyone may verify. That distinction is the reusable conclusion, and it also explains why hybrids are so common: a central server for identity and coordination, peer-to-peer for the bulk data. The next lesson looks at the component that makes asynchronous, decoupled communication practical in ordinary client-server systems.
