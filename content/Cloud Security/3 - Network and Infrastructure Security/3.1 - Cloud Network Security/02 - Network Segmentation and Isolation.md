## Introduction

A manufacturing company runs a small marketing website: a content management system, updated twice a month by an agency, holding nothing more sensitive than press releases and product photographs.

An unpatched plugin in that content management system gives an attacker code execution on the server. This is a minor incident, and it should have ended there.

It does not. From that server the attacker can reach, on the internal network, the file share holding engineering drawings, the internal wiki, the human resources system, the build server, and the database behind the customer portal. None of these had anything to do with marketing. They were reachable because the company had one network, into which everything was placed as it was built, over eleven years, by people who each solved their own problem.

Nine days later the company is negotiating over encrypted backups and stolen design files, all of it originating from a website about press releases.

The lesson is not about the plugin. Vulnerabilities in some component are certain over a long enough period, and a security design that assumes otherwise is not a design. The question that mattered was what an attacker could reach from the first thing they compromised, and the discipline that answers it is **network segmentation**.

**Definition:** `Segmentation` divides an environment into zones with controlled paths between them, so that compromising one zone does not grant access to the others. `Isolation` is the strongest form, where no path exists at all. The purpose of both is to bound `blast radius`, which is the damage reachable from any single point of failure.

![A compromised marketing website reaches the whole flat network but is contained by segmented zones](images/02_intro_flat_network_blast_radius.png)

## North-South and East-West

Two terms make the rest of this lesson easier to discuss.

`North-south` traffic crosses the boundary between your environment and the outside world: a user reaching your website, your application calling an external API. This is the traffic everyone thinks about, and it is where firewalls have traditionally been placed.

`East-west` traffic moves between systems inside your environment: the application server talking to the database, the build server talking to the artefact store, the marketing website talking to absolutely nothing it should have been talking to.

The manufacturing company had good north-south control. Their internet-facing boundary was firewalled and monitored. Their east-west traffic was entirely unrestricted, because inside was assumed to be safe.

Every serious intrusion of the last decade has followed the same shape: a modest north-south entry, followed by extensive east-west movement. The initial foothold is rarely the valuable system, because valuable systems are usually better defended. The attacker's real work is the journey from the thing they could reach to the thing they wanted, and segmentation is the discipline of making that journey impossible or noisy.

![North-south perimeter controls and east-west microsegmentation allow required flows while denying lateral movement](images/02_concept_microsegmentation.png)

## The Levels of Separation

Segmentation is available at several strengths, and choosing the right one is a matter of what you are protecting against.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Boundary</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Strength</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Crossed by a mistake in</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separate accounts, subscriptions, or projects</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strongest</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A deliberate cross-account grant, reviewable</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separate VPCs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strong</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A peering connection or a route table entry</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Separate subnets in one VPC</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Moderate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A permissive rule; routing between subnets is automatic</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Firewall rules between workloads</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fine-grained</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One over-broad rule, changed in seconds</td>
    </tr>
  </tbody>
</table>

The third row surprises people who are new to cloud networking, so it is worth stating directly: **subnets within a VPC route to each other by default.** Creating a subnet does not create a barrier. It creates an address grouping to which barriers can be applied. If the only thing between your marketing site and your payroll database is that they are in different subnets, there is nothing between them.

The first row is the one worth building your organisation around. Separating production from development into different accounts means a mistake in development cannot reach production, because they are not merely differently configured, they are different administrative worlds with different identities and no default trust. This costs some operational overhead and it is the highest-value structural decision available, which is why every provider's recommended landing zone begins with multiple accounts rather than one large one.

## Segmenting by What, Exactly

Deciding where to draw lines is the real work. Four dimensions are common, and mature environments use several at once.

**By environment.** Production, staging, and development, separated at the account level. This is the first segmentation any organisation should implement, because development environments are less carefully controlled by design, and they frequently hold copies of production data.

**By sensitivity.** Systems holding regulated data are separated from those that do not, which shrinks the scope of compliance work dramatically. A payment environment isolated behind a narrow, documented interface may bring a handful of systems into scope for an audit; a flat network brings everything.

**By tier.** Web, application, and data, as in the previous lesson, with traffic permitted only in one direction between adjacent tiers.

**By blast radius.** Explicitly separating anything that is exposed and low-value from anything that is internal and high-value. The manufacturing company's marketing site is the textbook candidate: internet-facing, maintained by an external agency, running third-party plugins, and containing nothing worth protecting. It belongs in its own account, its own network, with a route to nothing.

That last example is worth dwelling on, because it costs almost nothing. Nobody would have argued against putting the press release website somewhere separate. It happened to sit on the corporate network because that was where servers went in 2014, and no one revisited it.

## Microsegmentation

Traditional segmentation draws boundaries around groups of machines. `Microsegmentation` draws them around individual workloads, so that policy is expressed per service rather than per network range.

The policy stops being "the application subnet may reach the database subnet on port 5432" and becomes "the orders service may reach the orders database, and nothing else may". A compromised reporting service, sitting in the same subnet, has no path to the orders database at all.

This is implemented in three common ways. Cloud-native firewall rules can be attached to workload identities or tags rather than to addresses. Container platforms provide network policies that permit traffic between labelled workloads. A `service mesh` goes furthest, giving each service a cryptographic identity through mutual TLS and enforcing policy on identity rather than on network position, which connects this lesson directly to the zero trust material in Module 6.

Two honest caveats belong with the enthusiasm. Microsegmentation requires knowing which service genuinely talks to which, and most organisations do not know, which is why the work usually begins with a period of observing traffic rather than writing policy. And a policy set that is too fine-grained becomes unmaintainable, generating incidents whenever a legitimate new dependency appears. Start at the level of services that matter, not at the level of every process.

## Identity-Based Segmentation

There is a deeper shift underneath microsegmentation that is worth naming explicitly, because it resolves an apparent contradiction with Module 2.

Traditional segmentation asks where a packet came from. Identity-based segmentation asks who sent it. The first is an address, which can be spoofed, reassigned by autoscaling, or inherited by a different workload ten minutes later. The second is a cryptographic identity presented by the workload itself.

In an elastic environment, address-based rules age badly for the reasons Module 1 gave: the set of machines changes constantly, so a rule written about `10.0.3.0/24` is a rule about whatever happens to be there. Identity-based rules survive that churn.

The two are complements rather than competitors, and the layered position is the correct one. Network boundaries prevent packets from arriving. Identity policy decides whether an arriving request is honoured. The manufacturing company needed the first; a modern microservice environment needs both.

![A platform engineer shows why address-only rules become stale under autoscaling while workload identity persists, with network and identity controls layered together](images/02_concept_identity_based_segmentation.png)

## The Traps

Three failure modes appear repeatedly once segmentation is attempted.

**The management network that reaches everything.** A monitoring system, a backup agent, or an administrative jump host is given access to every segment so it can do its job, and becomes a bridge that dissolves every boundary you built. If one system can reach all segments, an attacker who compromises it inherits your entire network. These systems need the same segmentation discipline, with narrow, specific paths, and they belong high on the privileged access list from Module 2.

**Peering sprawl.** VPC peering is not transitive, which is often described as a limitation and is actually a safety property. Teams that work around it by connecting everything to everything, or by routing all traffic through a transit hub with permissive rules, recreate the flat network with extra steps and a more complicated diagram.

**Segmentation that exists only in the diagram.** The architecture document shows three tiers. The rules permit any workload to reach any other, because that is what was needed during the migration and nobody narrowed it afterwards. This is why the reachability analysis from the previous lesson matters: the question is not what the design says, but what the configuration permits.

## What the Manufacturing Company Should Have Had

Their incident becomes a minor one under a specific and unremarkable design.

The marketing website lives in its own cloud account, in its own VPC, with no connection to the corporate network. It reaches the internet and nothing else. The agency's access is to that account only.

The corporate systems live in separate accounts by function, with paths between them that are explicit, narrow, and reviewed: the payroll system accepts connections from the human resources application and nothing else, and the engineering file share is reachable from engineering workstations through an authenticated gateway rather than by anything on the network.

Under that arrangement, the plugin vulnerability results in an attacker controlling a server that hosts press releases. It is still an incident, requiring rebuilding and investigation, and it costs a day rather than a quarter.

Notice that nothing in this design is expensive or advanced. It is a set of boundaries drawn at the beginning, when drawing them was free, rather than after eleven years of accumulation, when redrawing them is a project.

## Your Turn

Take any organisation you can observe, including your own college, and list six systems it runs. Include at least one that is internet-facing and unimportant, and at least one that is internal and critical.

Draw them as boxes and then draw an arrow for every path you believe exists between them today. Be honest about the arrows you are unsure of, and mark those with a question mark, because uncertainty is itself a finding.

Now pick the least important internet-facing system and assume it is fully compromised. Trace every box an attacker can reach by following your arrows, and shade them. The shaded area is your blast radius, and in most first drawings it is nearly the whole page.

Finally, delete the smallest number of arrows that would leave the critical system unshaded, and write down for each deleted arrow what would break operationally and who would complain. That last column is what makes this exercise real, because segmentation is never blocked by technology. It is blocked by the four people who need that path for something, and the engineer who can name them in advance is the one whose segmentation project actually finishes.
