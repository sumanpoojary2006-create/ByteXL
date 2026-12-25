## Introduction

Ritu is tightening the network rules on a staging environment before it becomes production. She adds a subnet-level rule set that allows inbound HTTPS on port 443 and denies everything else, which is exactly what she wants: the web servers should accept web traffic and nothing more.

She applies it. The site stops working.

Not partially. Completely. The load balancer reports every backend as unhealthy, and the servers themselves can no longer download updates, resolve names, or reach anything at all. Ritu checks her rule three times. It permits 443 inbound, and the traffic arriving is on 443, and it is being allowed. She can see it being allowed in the logs.

What she cannot see, because she has not yet met the idea, is that her rule set is `stateless`. It evaluates each packet independently and has no memory of the conversation. The request arrives on port 443 and is allowed. The server's reply goes back to the requester on a high-numbered port that the client chose at random, and the reply is evaluated as a brand new packet against a rule set that says deny everything except 443, so it is dropped.

Her rule was not too strict. It was written as though the mechanism remembered conversations, and this particular mechanism does not. The distinction between mechanisms that remember and mechanisms that do not is the first thing to learn about **security groups and network ACLs**.

**Definition:** A `security group` is a stateful firewall attached to a resource, which automatically permits return traffic for connections it allowed. A `network ACL` is a stateless filter attached to a subnet, which evaluates every packet in both directions independently against numbered rules.

![Ritu's stateless subnet rule allows an HTTPS request but drops the independently evaluated reply](images/03_intro_ritu_stateless_reply.png)

## Stateful and Stateless

The difference is one sentence and its consequences fill this lesson.

A `stateful` firewall tracks connections. When it allows an inbound request, it records the conversation, and the reply is permitted automatically because it belongs to a connection that was already approved. You write one rule, describing the direction that matters.

A `stateless` filter has no such memory. Every packet is judged alone. Allowing a conversation therefore requires two rules: one for the request and one for the reply, and the reply's rule must cover the `ephemeral port range`, which is the band of high-numbered ports, roughly 32768 to 65535 on Linux systems, that clients pick at random for the return path.

Ritu's fix is an outbound rule allowing traffic to that ephemeral range. It looks alarmingly broad to anyone seeing it for the first time, and it is the standard, correct configuration for a stateless filter.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Security group</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Network ACL</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attaches to</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A resource, such as an instance or a database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A subnet, affecting everything inside it</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Remembers connections</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes; return traffic is automatic</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No; both directions need rules</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can deny specifically</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No; only allow rules, everything else is implicitly denied</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes; allow and deny rules, evaluated in number order</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can reference another group</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, and this is its best feature</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No; addresses only</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Best used for</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The everyday control that expresses what may talk to what</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Coarse subnet-wide guardrails and explicit blocks</td>
    </tr>
  </tbody>
</table>

The vocabulary differs by provider. Azure network security groups are stateful and, unlike AWS security groups, support both allow and deny rules with numeric priorities, so they occupy a middle position between the two columns. Google Cloud firewall rules are stateful, apply at the network level, and target workloads by tag or service account rather than by subnet. The underlying question in every case is the same: is this mechanism stateful, and what does it attach to?

![Security groups and network ACLs are compared by scope, state, rule type, evaluation, and return traffic](images/03_concept_sg_nacl_comparison.png)

## Referencing Groups Instead of Addresses

The fourth row of that table is where security groups become genuinely powerful, and it is underused by people who arrive from traditional networking.

A security group rule can name another security group as its source. Read the resulting rule as a sentence about roles rather than about addresses: *the database group accepts connections on port 5432 from the application group.*

This is the correct way to write cloud firewall rules, for a reason that goes back to elasticity in Module 1. Address-based rules describe a world where machines are stable. When autoscaling creates six new application servers at nine in the morning, an address-based rule knows nothing about them, and somebody must remember to update it. A group-based rule covers them automatically, because they join the application group at launch and the rule was always about the group.

It also makes the rule set readable. A reviewer looking at `allow 5432 from sg-app` understands the intent instantly. A reviewer looking at `allow 5432 from 10.0.3.0/24` has to go and find out what lives in that range today, which may not be what lived there when the rule was written.

## Egress Rules, the Half Everyone Skips

Both mechanisms control outbound traffic as well as inbound, and the default outbound rule at most providers permits everything.

Almost nobody changes it, and that is a mistake worth correcting deliberately, for reasons the segmentation lesson introduced. An attacker who compromises a workload needs to do two things: reach a command and control server to receive instructions, and send your data somewhere. Both are outbound connections. A workload permitted to reach the entire internet on any port makes both trivial.

Restricting egress is genuinely more work than restricting ingress, because you must know what your workload legitimately talks to, and the answer usually includes package repositories, a monitoring vendor, a payment provider, and several things nobody documented. The practical path is to start with the tiers where the answer is short and the value is highest.

- **The database tier** should usually have no outbound internet access at all. A database has no legitimate reason to open connections to the internet, so this rule is easy to justify and easy to write.
- **Application servers** can often be limited to a specific list of destinations plus private endpoints for cloud services.
- **The web tier** is the hardest and the least valuable to restrict tightly.

Doing the database tier alone removes the most convenient exfiltration path from the most valuable data, which is a good return for one afternoon.

## Writing Rules That Stay Correct

Five habits distinguish a rule set that remains meaningful after two years from one that decays into permissiveness.

**Never open a management port to the world.** Remote access ports reachable from `0.0.0.0/0` are the most exploited misconfiguration in cloud computing, and the modern answer is not to restrict them to an office address range, but to remove them. Managed session services let an engineer reach an instance through an authenticated, logged, IAM-controlled path with no inbound port open at all. This also solves the problem that office address ranges change and remote work exists.

**Name the intent.** Every rule should carry a description saying why it exists and, ideally, who asked for it. A rule set full of undescribed entries becomes unremovable, because nobody can prove any given rule is unnecessary, and the safe action is always to leave it.

**Prefer narrow ports to port ranges.** A rule permitting 1024 to 65535 because the application "uses high ports" is a rule permitting almost everything.

**Watch for group sprawl.** Environments accumulate groups named `temp-debug`, `sg-copy-of-web`, and `test-2`, several of which are attached to production resources. A quarterly review that lists every group, what it is attached to, and what references it, catches this while it is still small.

**Delete rather than disable.** A rule that is present but unused is a rule that will be re-enabled by someone in a hurry.

## Layering the Two

Since both mechanisms exist, the sensible practice is to use each for what it is good at.

Security groups carry the everyday policy: this service accepts traffic from that service on this port. They are precise, they follow the workload, and they express intent.

Network ACLs carry a small number of coarse guardrails that nobody should be able to undo by editing a group: a data subnet that denies all traffic from outside the VPC's own range, or an explicit block on a range of addresses during an active incident. Because they are attached to the subnet and evaluated before the group, they cannot be bypassed by a resource-level change, which is what makes them useful as a backstop.

Keep ACL rule sets short. Their numbered evaluation and stateless behaviour make complex sets difficult to reason about, and complexity in a backstop defeats its purpose. If you find yourself writing thirty ACL rules, the policy you are expressing probably belongs in security groups.

## Debugging Connectivity, Systematically

When something cannot reach something else, the same ordered check answers it in a couple of minutes, and it mirrors the IAM evaluation walk from Module 2.

1. **Is there a route?** Check the route table. If no route exists, no rule matters.
2. **Does the subnet-level filter allow it, in both directions?** This is where Ritu's failure sat, and the return direction is the half people forget.
3. **Does the source's outbound group rule allow it?** Often permissive by default, and often the culprit once egress has been tightened.
4. **Does the destination's inbound group rule allow it?** The layer everyone checks first.
5. **Is the application listening, on that address and that port?** A surprising share of firewall investigations end with a service bound only to localhost.

Working downward through this list is faster than guessing, and each provider's reachability analyser will now do steps one to four for you and name the exact rule responsible. Using it converts a common argument between two teams into a single screenshot.

## Your Turn

Take the online store design you drew in the first lesson of this unit, or draw a fresh three-tier application.

Write the complete security group rules as a table with four columns: group, direction, port, and source or destination. Use group references rather than addresses wherever you can. You should end up with fewer rules than you expect, and a web tier that accepts 443 from the internet, an application tier that accepts one port from the web group, and a data tier that accepts one port from the application group.

Now write the egress rules, which is the part that will take longer. For each tier, list every destination it genuinely needs to reach, including package repositories, cloud services, and any external API. Mark the tier where your list is empty, and notice that this is the tier holding your most valuable data.

Finally, take your data tier's inbound rule and ask what would change if the application tier were compromised. The rule permits the application group, and the attacker is inside the application group, so the network permits them entirely. Write one sentence about what stops them at that point, and if your answer draws on Module 2 rather than this unit, you have understood the correct relationship between the two: the network limits who can knock, and identity decides whether the door opens.
