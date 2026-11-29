## Introduction

An auditor asks a straightforward question during a review of a hospital group's hybrid environment: is patient data encrypted while it travels between your data centre and your cloud region?

The infrastructure lead answers yes with complete confidence. They have a dedicated connection, a private circuit ordered from a telecommunications provider, not the public internet. He describes it accurately: the traffic never touches the internet, the circuit is theirs, and the whole point of paying for it was that it is private.

The auditor asks a second question. Is it encrypted?

The two men are talking about different properties, and it takes twenty minutes for both to realise it. A dedicated connection is private in the sense that the traffic is not routed across the public internet and does not share a path with strangers' packets. It is not encrypted. The bytes travel as they were handed over, through equipment belonging to a telecommunications carrier, across physical infrastructure the hospital does not own or inspect.

Private and encrypted are different guarantees, and a great many hybrid environments were built by people who believed the first implied the second. Getting the distinction right is the foundation of choosing among **secure connectivity solutions**.

**Definition:** `Secure connectivity` is the set of mechanisms that join networks and services without exposing traffic to the public internet: `VPNs` which encrypt over a shared path, `dedicated connections` which provide a private path, `peering` which joins two cloud networks, and `private endpoints` which bring a cloud service inside your own network.

![A hospital team adds encryption over a dedicated circuit after separating private routing from encrypted transport](images/05_intro_private_not_encrypted.png)

## VPN: Encryption Over a Shared Path

A `site-to-site VPN` builds an encrypted tunnel between your network and your cloud network, over the ordinary internet. Two gateways authenticate each other and encrypt everything that passes between them, so the traffic is unreadable to anyone observing the path.

Its advantages are practical: it can be configured in an afternoon, it costs very little, and it requires no physical work or contract with a carrier. For most organisations, this is where hybrid connectivity begins and often where it stays.

Its limitations follow from the path being the internet. Latency varies with whatever is happening on the internet that day. Bandwidth is bounded by the tunnel's own limits and by your internet connection. Availability depends on a path nobody controls, which is why serious deployments build two tunnels through different providers.

A related and increasingly common form is the `client VPN`, connecting an individual person to a network rather than joining two networks. It is worth noting that this design is being displaced, for good reasons discussed at the end of this lesson.

![VPN, dedicated link, network peering, and private endpoint options are compared by path and encryption properties](images/05_concept_connectivity_options_wide.png)

## Dedicated Connections: A Private Path, Not a Private Conversation

A `dedicated connection`, called Direct Connect, ExpressRoute, or Cloud Interconnect depending on the provider, is a physical circuit between your data centre and the provider's network, arranged through a carrier.

It provides consistent latency, high and predictable bandwidth, lower data transfer costs at volume, and a path that does not traverse the public internet. For workloads that move large volumes continuously, or that require stable performance, it is the correct choice.

It does not provide encryption, which is the hospital's discovery. Traffic travels as it is given, and the parties who can observe it are different from those who could observe internet traffic, but they are not nobody: carrier equipment, cross-connect facilities, and anyone with physical access along the path.

The correct architecture is therefore both, and the sentence is worth memorising: **run a VPN, or application-level TLS, over the dedicated connection.** You get the private path, the predictable performance, and the cryptographic guarantee, and the auditor's two questions both receive a yes.

Some providers now offer encryption on the dedicated link itself, using MACsec at the physical layer, where the equipment supports it. That satisfies the same requirement at lower overhead when it is available.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Option</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Private path</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Encrypted</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Time to obtain</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Site-to-site VPN</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, travels over the internet</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, by construction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hours</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dedicated connection</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, unless you add it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Weeks to months</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Both together</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">As above, and the correct default for regulated data</td>
    </tr>
  </tbody>
</table>

## Joining Cloud Networks

Within the cloud, three mechanisms connect networks to each other, and the choice is mostly about how many networks you have.

`VPC peering` creates a direct connection between two networks. Traffic stays on the provider's backbone and is not exposed to the internet. Peering is not transitive: if A is peered with B and B with C, A cannot reach C, and this is a safety property rather than a defect, because it prevents accidental paths through an intermediary.

The consequence is arithmetic. Connecting ten networks pairwise requires forty-five peering connections, each with its own routes, and nobody can hold that picture in their head.

A `transit gateway`, or virtual WAN, or network connectivity centre, solves this with a hub. Every network connects once to the hub, and routing between them is controlled centrally through route tables on the hub itself. Ten networks require ten attachments rather than forty-five connections.

The security value of the hub is not the reduced count. It is that a hub is a place where policy can be enforced and traffic can be inspected. Route tables on the hub can permit spoke networks to reach shared services while forbidding them from reaching each other, which implements the segmentation of the earlier lesson at an architectural level rather than rule by rule. Traffic can also be steered through an inspection firewall on its way between segments.

The corresponding risk is that a hub connecting everything is a single point where a permissive route table recreates the flat network. Hub route tables deserve the same review discipline as IAM policies, and for the same reason: one broad entry undoes a great deal of careful work elsewhere.

## Private Endpoints, and the Habit Worth Forming

The most valuable connectivity feature for security, and the most consistently underused, is the ability to reach a cloud service privately.

By default, cloud services such as object storage, managed databases, secret stores, and key services have public endpoints. Your application in a private subnet reaches them by going out through the NAT gateway, across the internet, to a public address, and back into the provider's network. The traffic is encrypted by TLS, and it has still left your network and traversed the public internet to reach a service that was, physically, next door.

A `private endpoint`, marketed as PrivateLink, Private Endpoint, or Private Service Connect, places an interface for that service inside your own network with a private address. Your application connects to it as though it were a local resource. The traffic never leaves the provider's network and never touches the internet.

Three benefits follow, and the third is the one that changes designs.

Traffic is no longer exposed to the internet path. NAT gateway costs fall, sometimes substantially, because that traffic no longer flows through it. And, crucially, **the service can be configured to refuse any request that does not arrive through your private endpoint**, which turns a globally reachable service into one reachable only from your network. A storage bucket configured this way cannot be read by an attacker holding valid credentials from a laptop somewhere else, because the network path they would need does not exist for them.

That last property is the strongest available combination of the two halves of this course: identity decides who may act, and the network ensures that only requests originating inside your environment are even considered. An organisation that applies it to its most sensitive stores has closed the single most common cloud attack path, which is valid credentials used from an unexpected place.

The same mechanism works in the other direction, letting you publish your own service privately to a customer's network without either party exposing anything to the internet, which is how many business-to-business integrations are now built.

## DNS, the Part That Breaks

One practical complication accompanies private endpoints, and it consumes an afternoon for everybody the first time.

The service's public name normally resolves to a public address. For the private endpoint to be used, that name must resolve to the private address inside your network, which requires private DNS zones configured to override the public resolution. In a hybrid environment, resolution must also work from the on-premises side, requiring forwarding rules in both directions.

When a private endpoint appears to be ignored and traffic still goes out through the NAT gateway, the cause is DNS resolution nine times out of ten. Knowing this in advance is worth a great deal of debugging time.

## Replacing the Client VPN

The traditional way to give an employee access to internal systems is a client VPN: they connect, they are placed on the network, and they can then reach whatever the network permits.

The weakness is in that sentence. Connecting places the user *on the network*, which grants reachability to everything the network reaches, and the authorisation question is answered once at connection time. A compromised laptop connected to the VPN is an attacker on your internal network, which is precisely the position the segmentation lesson spent its length trying to prevent.

`Zero trust network access`, sometimes called an identity-aware proxy, replaces this. The user is never placed on the network. Instead they authenticate to a proxy for each application, and the proxy evaluates identity, device posture, and context on every request before forwarding it to the specific application. Access to the finance system does not imply the ability to send a packet to the payroll database.

The same idea has already appeared twice in this course, in the managed session services that replace open management ports and in the brokered privileged access of Module 2. It is the same instinct each time: grant access to a specific application, evaluated continuously, rather than access to a network, evaluated once.

## Your Turn

Take the hospital group from the introduction and design their connectivity properly on paper.

They have a data centre with the patient record system, a cloud environment running the appointment booking application and analytics, a hundred and forty staff who work from clinics and from home, and a pathology laboratory partner that must submit results into their cloud environment.

Draw four connections and, for each one, answer three questions: is the path private, is the traffic encrypted, and what does each side authenticate as? Notice that the third question has no answer for a plain network connection, which is the gap that identity-aware access fills.

Then take the laboratory partner and choose between two designs: a site-to-site VPN joining their network to yours, or a private endpoint publishing only the results submission service to them. Write down what the partner can reach under each design if one of their machines is compromised.

The comparison should be uncomfortable in a useful way. The VPN is easier to explain, it is what most organisations have, and it grants the partner's compromised machine a route into your network. The private endpoint exposes one service and nothing else. Write one sentence explaining why the easier option remains so common, and you will have identified the real obstacle to most security improvements, which is rarely the technology.
