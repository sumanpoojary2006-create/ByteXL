## Introduction

Ishan builds the infrastructure for a school management platform over two weekends. He is careful, and he has read enough to know the shape of a correct design: web servers in one place, application servers in another, the database somewhere private.

He creates three subnets and names them `public-web`, `private-app`, and `private-db`. He places the database in `private-db`, which is exactly right, and he is pleased with himself.

Nineteen days later, an automated scanner finds the database open on the internet. It has an address anyone can reach, and it is running a version with a known vulnerability that was patched eight months earlier.

Ishan is bewildered, because he checks his own configuration and the database is unambiguously in the subnet called `private-db`. Which is when he learns the sentence that makes this lesson necessary: **a subnet is not private because of its name.** It is private because of what is in its route table, and his three subnets all shared the default route table, which carried a route to the internet gateway. The database also received a public address automatically, because the setting that assigns one was inherited and he never looked at it.

Nothing was hidden from him. Every piece of it was visible in the console, in fields he did not yet know how to read. Learning to read them is what **VPC architecture** means.

**Definition:** A `virtual private cloud`, or VPC, is a logically isolated section of a provider's network in which you define your own address range, subdivide it into subnets, and control routing. Azure calls it a virtual network and Google Cloud calls it a VPC network; the components and the reasoning are the same.

![Ishan discovers that a subnet named private is internet-reachable because of its route table and public address](images/01_intro_ishan_route_table.png)

## The Address Space

A VPC begins with a private address range, written in `CIDR` notation, such as `10.0.0.0/16`. The number after the slash says how many bits are fixed, so a `/16` fixes the first sixteen bits and leaves the remaining sixteen for your own use, giving roughly sixty-five thousand addresses.

Two decisions here have consequences that arrive years later.

**Choose from the private ranges** defined for internal use: `10.0.0.0/8`, `172.16.0.0/12`, and `192.168.0.0/16`. These are not routable on the public internet, which means an address in your VPC is meaningless to the outside world by construction.

**Do not overlap with anything you might ever connect to.** Two networks with overlapping ranges cannot be peered or joined by a VPN, because a packet addressed to `10.0.1.5` becomes ambiguous. Organisations that gave every team `10.0.0.0/16` because it was the default discover this during their first merger or their first hybrid connection, and the remedy is renumbering a live environment, which nobody enjoys. Allocating ranges centrally, with a written plan, costs an afternoon now and saves a quarter later.

## Subnets and Availability Zones

A `subnet` is a slice of the VPC's range, and it lives in exactly one availability zone. This is the mechanism by which the zone-spreading advice from Module 1 is implemented: to run across three zones, you create at least one subnet per zone and place instances in each.

Subnets are also the unit at which routing is decided, which is where Ishan's problem lives.

Every subnet is associated with one `route table`, a list of destinations and where to send traffic for each. The single most important entry in the whole of cloud networking is the default route, `0.0.0.0/0`, which means everything not matched by a more specific rule.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where 0.0.0.0/0 points</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The subnet is</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Consequence</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An internet gateway</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Public</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resources with a public address are reachable from the internet</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A NAT gateway</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private with outbound access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Resources can reach out; nothing can initiate a connection inward</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nowhere</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fully isolated</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Only reachable within the VPC and by explicitly connected paths</td>
    </tr>
  </tbody>
</table>

That table is the definition of public and private in a cloud network. Nothing else decides it, and no name on a subnet influences it in any way.

## The Gateways

Three components attach a VPC to the world, and each does one job.

An `internet gateway` is the door. It permits two-way traffic between the VPC and the internet, for resources that hold a public address. It is worth being precise: attaching an internet gateway does not expose anything by itself. Exposure requires the combination of a gateway, a route to it, a public address on the resource, and a permitting firewall rule. Ishan had all four, which is why the scanner succeeded, and any one of them absent would have prevented it.

A `NAT gateway` provides one-way outbound access. Resources in a private subnet send traffic to it, and it forwards on their behalf using its own public address, keeping track of the conversations so that replies find their way home. Something on the internet cannot use the NAT gateway to start a conversation, because there is no mapping until an internal resource creates one.

This is what allows a private application server to download operating system updates or call a payment provider's API while remaining unreachable from outside. It is also, in most cloud bills, a surprisingly expensive line item, and the cost is worth knowing because it shapes design: teams often reduce NAT traffic by using private endpoints to reach cloud services directly rather than routing that traffic out and back.

A `VPC endpoint`, or private endpoint, is the third component and the most underused. It creates a private path from your VPC to a cloud service such as object storage, so that traffic never traverses the internet at all. The security benefit is substantial and gets a fuller treatment in the connectivity lesson, and the point to hold now is that reaching a cloud service does not require internet access.

## The Reference Architecture

Assembling those pieces produces a pattern you will see repeatedly, and it is worth being able to draw from memory.

The VPC spans at least two availability zones. In each zone there are three subnets.

**The public subnet** holds only what must accept traffic from the internet: the load balancer, and possibly a NAT gateway. It is deliberately almost empty. A common mistake is to place application servers here because they need outbound access, which confuses two different needs.

**The private application subnet** holds the application servers. They have no public addresses. Traffic reaches them only from the load balancer, and their outbound traffic goes through the NAT gateway or a private endpoint.

**The private data subnet** holds databases and caches. It has no route to a NAT gateway either, in a strict design, because a database has no legitimate reason to originate connections to the internet. This is the tier where isolation is worth the operational inconvenience.

Reading the design as an attacker makes its value obvious. An attacker on the internet can reach the load balancer, and nothing else. Compromising the load balancer yields a path to the application tier on one port. Compromising an application server yields a path to the database on one port, and no route outward through which to exfiltrate data conveniently. Each layer converts a total compromise into a partial one, which is defence in depth expressed as routing.

The last point in that paragraph deserves emphasis, because beginners consistently think of firewalls as inbound devices. **Removing outbound access is often the more valuable control.** An attacker who reaches your database still has to get the data out, and a data tier that cannot originate a connection to the internet makes that considerably harder.

![A secure multi-zone VPC separates public, private application, and isolated database subnets](images/01_concept_secure_vpc.png)

## Where It Goes Wrong

Four failures account for most exposed cloud resources, and Ishan managed two of them.

**Everything in the default network.** Every provider creates a default VPC or network, with public subnets, an internet gateway, and permissive defaults, so that a beginner's first virtual machine works immediately. It is a convenience for learning and a poor foundation for anything real. Production environments should use a VPC that somebody designed.

**Automatic public addresses.** A subnet setting can assign a public address to every resource launched in it. Combined with a route to an internet gateway, this exposes things nobody intended to expose. This setting should be off, and public addresses should be attached deliberately, one at a time, by someone who can say why.

**One shared route table.** Creating subnets without creating route tables leaves them all associated with the main route table, so the careful separation exists in the names only. This was Ishan's actual error.

**Management ports open to the world.** Remote access ports reachable from `0.0.0.0/0` remain among the most commonly exploited misconfigurations in cloud environments, and the honest reason they persist is that they are convenient. The next lesson's segmentation and the following lesson's rules both address this, and the modern answer is to remove the need entirely by using a managed session service rather than opening a port.

## Watching the Network

Two capabilities turn a VPC from a static design into something you can reason about after the fact, and both are off or partially on by default.

`Flow logs` record metadata about every connection: source, destination, port, protocol, bytes, and whether the traffic was accepted or rejected. They do not capture content, which keeps them affordable and privacy-preserving, and they answer questions that nothing else can: what talked to this database in the last month, is anything still connecting to the service we thought was decommissioned, did this instance start sending large volumes to an unfamiliar address at two in the morning.

`Network reachability analysis` is the more recently available and more useful of the two for design work. Each major provider offers a tool that answers, by evaluating the actual routes and rules, whether a packet could travel from one point to another. This converts Ishan's nineteen-day gap into a question he could have asked in ninety seconds: is my database reachable from the internet? The answer would have been yes, with the exact route and rule that permitted it.

Any environment that has grown for more than a year contains a path somebody would swear does not exist. Asking the tool rather than the team is the difference between believing your architecture diagram and knowing your network.

## Infrastructure as Code, Briefly

One practice belongs here even though it is not a network control.

A VPC defined in a template, stored in version control, and applied through a pipeline can be reviewed before it exists. A reviewer can see that a route table points at an internet gateway, and can ask why, before a scanner does. It also makes the environment reproducible, so the staging network genuinely resembles production rather than approximating it.

Ishan built his by clicking, over two weekends, in an order he no longer remembers. Nobody reviewed it, because there was nothing to review, and that is the underlying reason the mistake survived nineteen days rather than nineteen minutes. This idea returns in the DevSecOps and posture management lessons of Module 6, where it becomes the primary mechanism for keeping a cloud environment correct over time.

## Your Turn

Draw a VPC on paper for a small online store with a web tier, an application tier, a database, and a nightly job that uploads a sales report to a cloud storage bucket and calls a courier company's API.

Mark two availability zones, place every component in a subnet, and then do the part that matters: for each subnet, write down explicitly where its default route points. If you cannot answer that for a subnet, you have not yet decided whether it is public.

Now answer three questions about your own drawing.

Which components have a public address, and could you remove any of them by putting a load balancer in front instead? Most designs can remove all but one.

How does the nightly job reach the storage bucket and the courier API, and are those two answers the same? They should not be: the bucket is a cloud service reachable privately, and the courier API is genuinely external and needs the NAT gateway.

Finally, assume an attacker gets code execution on one application server. List every destination they can now reach, and every one they cannot. If your list of unreachable destinations is short, redraw the design until it is long, because that list is the entire security value of the network you have just built.
