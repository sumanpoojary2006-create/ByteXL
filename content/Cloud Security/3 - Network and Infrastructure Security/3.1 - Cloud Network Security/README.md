# Unit 3.1: Cloud Network Security

**Module 3: Network and Infrastructure Security**

Goal: understand how a private network is built inside a public cloud, which controls decide whether a packet reaches a machine, and what network security can and cannot achieve once identity has become the primary control.

Module 1 argued that the perimeter is gone and Module 2 built the identity and encryption controls that replaced it. This unit is the necessary counterweight. The perimeter is no longer sufficient, and it was never useless: a database that nothing can route to is protected by arithmetic rather than by policy, and that is a materially different kind of protection. Every lesson here is about limiting reachability so that an identity mistake has somewhere to stop.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">#</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Topic</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it settles</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">01</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="01%20-%20Virtual%20Private%20Cloud%20(VPC)%20Architecture.md">Virtual Private Cloud (VPC) Architecture</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Subnets, route tables, gateways, and what actually makes a subnet private</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">02</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="02%20-%20Network%20Segmentation%20and%20Isolation.md">Network Segmentation and Isolation</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tiers, accounts, and microsegmentation as limits on lateral movement</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">03</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="03%20-%20Security%20Groups%20and%20Network%20ACLs.md">Security Groups and Network ACLs</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stateful against stateless filtering, and how to write rules that stay correct</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">04</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="04%20-%20Firewalls%20and%20Intrusion%20Detection%20and%20Prevention.md">Firewalls and Intrusion Detection and Prevention</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Layer 7 inspection, WAFs, IDS and IPS, and egress filtering</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">05</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="05%20-%20Secure%20Connectivity%20Solutions.md">Secure Connectivity Solutions</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VPNs, dedicated links, peering, and private access to cloud services</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">06</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="06%20-%20DDoS%20Protection%20and%20Mitigation.md">DDoS Protection and Mitigation</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Volumetric, protocol, and application attacks, and the bill that arrives instead of downtime</td>
    </tr>
  </tbody>
</table>

**Style:** professional, beginner-friendly, no emojis, no em dashes; standardized Introduction heading, narrative flow, each lesson ends with a paper exercise.
