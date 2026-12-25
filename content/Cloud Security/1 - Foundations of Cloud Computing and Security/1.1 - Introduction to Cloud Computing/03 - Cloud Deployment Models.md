## Introduction

Ravi is the head of technology at a district cooperative bank in Kerala with fourteen branches and about two hundred thousand account holders. He has two problems on his desk on the same morning, and they point in opposite directions.

The first is the new mobile banking app. Usage triples on the first of every month when salaries and pensions land, and the servers in the bank's own machine room, which is a converted storeroom behind the head office, cannot handle it. He needs elasticity, and he needs it cheaply.

The second is a letter from the regulator reminding him that the bank's core account ledger is subject to specific requirements about where the data is stored, who can physically reach the machine, and how quickly an auditor can be shown evidence of every access.

Ravi's instinct is to conclude that one of the two problems has to lose. It does not. The two workloads can live in two different places, under two different arrangements, connected to each other, and the choice of where each thing lives is called a **cloud deployment model**.

**Definition:** A `cloud deployment model` describes who owns the underlying infrastructure and who else shares it. The main models are `public cloud`, where a provider's shared infrastructure serves many unrelated customers; `private cloud`, where infrastructure is dedicated to a single organisation; `hybrid cloud`, where the two are deliberately combined; and `multi-cloud`, where more than one public provider is used at once.

![Ravi places an elastic mobile banking app in public cloud while keeping the regulated core ledger under private control](images/03_intro_ravi_hybrid_cloud.png)

## Public Cloud

In a `public cloud`, the infrastructure belongs to a provider such as AWS, Azure, or Google Cloud, and it is shared among every customer who signs up. Your virtual machine runs on a physical host that is also running workloads for a fashion retailer, a games studio, and a government department, isolated from each of them by the hypervisor.

The advantages are the ones that made cloud famous: no capital expense, essentially unlimited capacity available in minutes, global regions you can deploy into without owning anything, and a very large security engineering team working on the layers below you around the clock.

That last point is worth stating plainly, because beginners often assume public cloud is the least secure option. For most organisations the opposite is true. AWS employs more full-time security engineers on physical and hypervisor security than Ravi's bank employs people. His converted storeroom, with a door that is propped open in summer because the air conditioning struggles, is not more secure than a purpose-built data centre with biometric access control and continuous monitoring. It merely feels more secure, because he can see it.

The genuine concerns with public cloud are different and more subtle.

- **Multi-tenancy.** Your isolation from strangers is enforced by software, and software has bugs. Hypervisor escape vulnerabilities are rare and severe, and they are a real category rather than a theoretical one.
- **Loss of physical control.** You cannot inspect the machine, and you cannot be certain a decommissioned disk was destroyed rather than resold. You are trusting an audit report instead of your own eyes.
- **Jurisdiction.** Data stored in a foreign region may be subject to that country's laws, including access requests that your own regulator never anticipated.
- **Concentration risk.** When a major provider's region has a bad day, a surprising fraction of the internet has a bad day with it, and your incident response plan cannot include "call the provider and ask them to prioritise us".

## Private Cloud

A `private cloud` is cloud infrastructure dedicated to one organisation. The important word is dedicated, not on-premises, and this trips up many students.

There are two quite different things called private cloud.

**On-premises private cloud.** The organisation builds cloud-like infrastructure in its own data centre, using a platform such as OpenStack or VMware, so that internal teams get self-service, pooling, elasticity within the limits of the hardware, and metering. Ravi could do this in a proper data centre, though not in a storeroom.

**Hosted private cloud.** A provider dedicates physical hardware to one customer alone, in the provider's data centre. Nobody else's workloads run on that hardware. This gives dedicated isolation without the organisation owning the building, and it is considerably more expensive than shared public cloud for the same computing power.

Private cloud buys three things: physical control, guaranteed isolation from other tenants, and the ability to satisfy a regulator or contract that specifically requires dedicated infrastructure.

It costs three things, and they are routinely underestimated. First, capital: you buy for peak load again, which is the problem the cloud was invented to solve. Second, expertise: every layer the public provider was securing is now yours, including the physical and hypervisor layers, and you must staff for that permanently. Third, elasticity: your "unlimited" capacity is exactly as unlimited as the hardware you bought, so the first of the month will still hurt.

The honest summary is that a private cloud is more secure than a public cloud only if you are prepared to fund and staff it properly. A badly run private cloud is considerably less secure than a well-configured public one, and there are a great many badly run private clouds.

## Hybrid Cloud

A `hybrid cloud` connects a private environment and a public one so that a single application or business process can span both, with data and workloads moving between them under a deliberate policy.

This is Ravi's answer, and it is worth walking through concretely.

The core banking ledger stays in the bank's private environment, where the regulator's requirements about physical access and dedicated infrastructure are met. The mobile app's front end, its API layer, its notification service, and its caching layer run in a public cloud region inside India, where they can scale from four instances to forty on the first of the month and back down on the third.

Between them sits a private connection, not the public internet: a dedicated network link, with the ledger reachable only from a specific set of public-cloud subnets, only over a defined protocol, only for a defined set of operations, and every request logged. When the app needs a balance, it calls a narrowly defined interface rather than querying the ledger directly.

Hybrid is the most common enterprise arrangement in practice, because most organisations are not starting from nothing. They have existing systems that work, that cost money to move, and that sometimes cannot be moved at all, alongside new work that would be absurd to build in a storeroom.

The security cost of hybrid is real and specific: you now have two environments with different security models, different identity systems, different logging formats, and different tooling, plus a connection between them that is itself a target. The bridge is the interesting part for an attacker. Compromise something small and public-facing, then use the trusted connection to reach the ledger that was supposed to be protected.

This is why the identity strategy in a hybrid environment matters more than any individual firewall rule. If the public-cloud workloads authenticate to the private environment using a single shared credential embedded in a configuration file, the isolation you paid for is decorative.

## Community and Multi-Cloud

Two further arrangements complete the picture.

A `community cloud` is shared infrastructure serving several organisations with common requirements, such as a group of hospitals, universities, or government departments, with the compliance controls they all need built in once. It sits between public and private in both cost and isolation, and it is far more common in the public sector than in commercial industry.

`Multi-cloud` means using more than one public provider at the same time, and it is increasingly the norm rather than the exception. Organisations arrive at it for good reasons, such as avoiding lock-in to one vendor's pricing, using a specific provider's strength in one area, or meeting a regulator's requirement for resilience against a single provider's failure. They also arrive at it by accident, when three teams each picked a favourite provider and nobody consolidated.

Multi-cloud is where security teams quietly suffer, and it is worth being blunt about why. Every provider has its own identity model, its own policy language, its own logging service, its own encryption key service, and its own default behaviours. A rule expressed as an AWS IAM policy does not exist in Azure. An engineer who is expert in one provider is a competent beginner in the second. Your monitoring must aggregate two or three incompatible log formats before anyone can answer a simple question such as "did this person access customer data anywhere this week".

The security value of multi-cloud is genuine but narrower than the marketing suggests. It protects against one provider's outage. It does not protect against your own misconfiguration, and it multiplies the surfaces on which you can misconfigure something.

## The Four Models at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Model</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Who shares the hardware</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Strongest security argument</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Biggest security cost</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Public</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many unrelated customers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider's security investment exceeds what you could fund</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Multi-tenancy, jurisdiction, no physical control</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Private</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nobody outside your organisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dedicated isolation and physical control, provable to a regulator</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You now secure every layer, permanently, with your own staff</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hybrid</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Depends on which half</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Sensitive data stays put while elastic workloads scale</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Two security models plus a trusted bridge between them</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Multi-cloud</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many customers, on two or more providers</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Survives one provider's failure or price change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Every control must be built and verified two or three times</td>
    </tr>
  </tbody>
</table>

## Data Residency, the Constraint That Decides Most Arguments

In practice, the deployment model debate in Indian organisations is settled less often by philosophy than by one legal question: where, physically, is the data allowed to sit.

`Data residency` requirements state that certain data must remain within a country's borders. India's Digital Personal Data Protection Act, the Reserve Bank of India's directions on payment system data, and sector-specific rules in health and defence all impose versions of this. The European Union's GDPR imposes its own constraints on moving personal data outside its area.

The practical effect is simple and often surprising to students. A public cloud region located inside India can satisfy a residency requirement perfectly well, while a private cloud whose backups replicate to a disaster recovery site in Singapore can violate one. The model does not determine compliance. The physical location of every copy of the data, including backups, replicas, logs, and analytics extracts, determines it.

That parenthetical list is where organisations get caught. The primary database is dutifully kept in the Mumbai region, and a monitoring tool ships application logs containing customer identifiers to a vendor's servers in another country, because nobody thought of logs as data.

![Ravi compares public, private, hybrid, and multi-cloud deployment models and the effect of configuration on data residency](images/03_concept_deployment_models.png)

## Your Turn

Take Ravi's bank and add a third requirement: the fraud analytics team wants to run heavy machine learning jobs over two years of transaction history, for four hours every night, using far more computing power than the bank owns.

On paper, decide where that workload should run, and justify the decision in three sentences that name a specific risk you are accepting. Then answer these two questions.

First, does the analytics job need real account numbers and customer names, or would tokenised identifiers work just as well? Notice how much of the deployment problem dissolves if the answer is the second one, and remember that instinct, because reducing the sensitivity of the data is almost always cheaper than defending it.

Second, list every place a copy of that transaction history will exist once the job is running: the source ledger, the extract, the analytics storage, the intermediate results, the trained model, the logs, and the backups of each. For a bank under a residency requirement, which of those copies would an auditor ask about, and which one do you think most organisations forget?
