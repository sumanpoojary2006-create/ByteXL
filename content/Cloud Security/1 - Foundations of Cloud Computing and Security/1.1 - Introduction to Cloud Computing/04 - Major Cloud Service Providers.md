## Introduction

Nithya spent eight months of her first job on AWS. She knows what an IAM role is, she can write a bucket policy, and she once spent a full day tracking down why a security group change had not taken effect.

She joins a new company in her second year and discovers on day one that everything runs on Azure. She opens the portal, and almost nothing is where she expects it. There is no "IAM" heading. Buckets are called containers and live inside something called a storage account. Permissions are attached to things called scopes in a hierarchy she has never heard of. Her instinct is that she has lost eight months of learning.

She has not. By the end of the first week she notices something that will serve her for the rest of her career: every question she used to ask on AWS still applies, and only the answers have changed names. Who is this principal? What is this policy attached to? Which network can reach this resource? Where do the audit logs go? Who holds the encryption key?

The providers differ enormously in vocabulary, in their default settings, and in the shape of their account hierarchies. They agree almost completely on the questions. Learning **the major cloud service providers** well means learning that list of questions first and treating each provider's documentation as a translation exercise.

**Definition:** The `major cloud service providers` are the hyperscale vendors that operate global public cloud platforms, principally Amazon Web Services, Microsoft Azure, and Google Cloud Platform, each offering broadly equivalent security capabilities under different names, different organisational hierarchies, and importantly, different default settings.

![Nithya translates identity, permissions, storage, networking, audit, and encryption concepts across a new cloud provider](images/04_intro_nithya_provider_translation.png)

## The Three Platforms, in One Honest Paragraph Each

**Amazon Web Services** launched first, in 2006, and remains the largest by market share. It has the widest catalogue of services and the most mature ecosystem of third-party tooling, and its security model is granular to the point of being intimidating. AWS gives you a great deal of rope, which is excellent when you know what you are doing and unforgiving when you do not.

**Microsoft Azure** is strongest in organisations that already run on Microsoft technology, because its identity system, Microsoft Entra ID, is the same directory that already holds their employees' work accounts. That single fact drives more Azure adoption than any technical feature. Azure's organisational model, built on management groups, subscriptions, and resource groups, is genuinely helpful for large enterprises that need to express a hierarchy.

**Google Cloud Platform** is smaller in market share and often preferred for data and machine learning workloads. Its security model is the most opinionated of the three, and it makes some choices that are simply safer by default, such as encrypting all customer data at rest without you asking. Its resource hierarchy of organisation, folder, project, and resource is the cleanest of the three for expressing inheritance of policy.

There is no correct choice among them for security purposes. Any of the three can host an extremely secure environment or a catastrophic one, and which it becomes depends on the customer.

## The Translation Table

This table is the single most practical thing to keep beside you when you move between providers. Learn the row, not the cell.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The question being asked</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">AWS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Azure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Google Cloud</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who is allowed to do what?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IAM users, roles, policies</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Entra ID plus Azure RBAC</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud IAM roles and bindings</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where do audit logs go?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">CloudTrail</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Azure Activity Log and Monitor</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Audit Logs</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who holds the encryption keys?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">KMS, CloudHSM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Key Vault, Managed HSM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud KMS</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is my private network?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VPC, security groups, NACLs</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VNet, network security groups</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">VPC, firewall rules</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where do I put files?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">S3 buckets</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Blob containers in storage accounts</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cloud Storage buckets</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is misconfigured right now?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Hub, Config</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Defender for Cloud, Azure Policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Command Center</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What suspicious activity is happening?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">GuardDuty</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Defender for Cloud, Sentinel</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security Command Center threat detection</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where do I keep secrets?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Secrets Manager, Parameter Store</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Key Vault</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Secret Manager</td>
    </tr>
  </tbody>
</table>

Nithya's eight months on AWS taught her the left column, and the left column is the part that does not expire.

## Hierarchies Matter More Than Service Names

The deeper difference between the providers is not the service catalogue but how they let you organise accounts, because that hierarchy is what makes a security policy apply to a thousand resources at once instead of one at a time.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Provider</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Hierarchy, outermost first</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where an organisation-wide rule is set</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">AWS</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organisation, organisational unit, account, resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Service control policies on an organisational unit</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Azure</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tenant, management group, subscription, resource group, resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Azure Policy assigned at a management group</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Google Cloud</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organisation, folder, project, resource</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Organisation policy constraints on a folder</td>
    </tr>
  </tbody>
</table>

The security significance is the same in all three. A control set high in the hierarchy is inherited by everything beneath it, including resources that do not exist yet. This is the only realistic way to make a rule such as "no storage in this part of the organisation may ever be made public" survive contact with a hundred engineers creating resources every day. A rule applied resource by resource is a rule that will be missed, because the resource created next Tuesday by a new joiner will not have it.

Remember the elasticity point from the first lesson. The set of resources changes without human involvement, so the control must attach to a container that new resources fall into automatically.

## Regions, Zones, and the Blast Radius

All three providers organise their capacity the same way, and the vocabulary is nearly identical.

A `region` is a geographic area, such as Mumbai or Frankfurt, containing multiple data centres. An `availability zone` is one or more physically separate data centres within a region, with independent power and cooling, connected to the other zones by fast private links.

Two rules follow, and they matter for both reliability and security.

**Spread across zones, not regions, for availability.** Running your application in three zones inside one region protects you from a single data centre failing, without the network latency and data residency headaches of spanning countries.

**Choose the region deliberately, for law.** The region determines which country's laws apply to the data physically stored there. This is the mechanism by which the residency requirements from the previous lesson are actually satisfied. Selecting a region is not a performance decision with a legal side effect; it is a legal decision with a performance side effect.

There is a third rule that beginners learn painfully. Some services are `global` rather than regional. Identity systems and DNS services are usually global, so a change to an identity policy takes effect everywhere at once. A mistake in a regional service affects one region. A mistake in a global identity policy affects everything you own, in every region, immediately.

![Nithya compares common provider capabilities and the failure scopes of regions, availability zones, and global policies](images/04_concept_capabilities_failure_scope.png)

## Defaults Are the Real Difference

If you take one thing from this lesson beyond the translation table, take this: providers differ most in what happens when you do not specify anything, and most breaches are made of defaults nobody examined.

- **Encryption at rest.** Google Cloud encrypts all customer data at rest by default and always has. AWS and Azure now encrypt new storage by default in most services, but older accounts and some services carry different histories, so "it is encrypted" must be verified rather than assumed.
- **Public access to storage.** All three now block public access to new buckets or containers by default. This was not always true, and the great era of exposed buckets happened under the older defaults. An account created years ago may still carry the old posture.
- **Default network permissiveness.** A newly created AWS default security group allows all outbound traffic. Google Cloud's default network historically permitted several inbound protocols within the network. The details shift with each provider's updates, which is precisely why you check rather than recall.
- **Logging.** This is the most important default of all, and the one most commonly wrong. Basic control-plane audit logging is generally on, while data-plane logging, meaning a record of who read which individual object, is usually off because it costs money and generates enormous volume. Organisations discover this during an incident, at the exact moment they need to answer "which records did the attacker actually read" and find that nothing recorded it.

Notice that four of those five bullets are about something being off, cheaper, or more permissive unless you intervene. Provider defaults optimise for a new user getting something working quickly. Your job is to know which of those defaults your organisation cannot live with.

## How to Read a Provider's Security Documentation

Nithya's first week on Azure went well because she read documentation with a specific list of questions rather than browsing. That list is reusable for any provider, including ones that do not exist yet.

1. **Where is the shared responsibility diagram for this specific service?** Every provider publishes one, and it differs per service. A managed database and a virtual machine draw the line in different places.
2. **What compliance certifications does this service hold, and in which regions?** A certification held by the provider globally may not extend to every service in every region.
3. **What is logged by default, what must be enabled, and what does the enabled version cost?**
4. **What is the default encryption behaviour, and can I supply my own key?**
5. **What happens to my data when I delete the resource, and when do backups actually disappear?**
6. **Which controls are inherited from the hierarchy, and which must be set on each resource?**

Answering those six questions for any service, on any provider, tells you more about your real security position than memorising the names of forty security products.

## Your Turn

Choose one provider you have never used. Pick a single service from it, ideally an object storage service or a managed database.

Find that service's documentation and answer the six questions from the previous section in writing, one or two sentences each. Do not attempt to learn the service. The exercise is deliberately about the questions, not the answers.

Then do the part that teaches the most. Take the same six answers for the equivalent service on a provider you already know, and put them side by side. Mark every row where the two providers behave differently by default, and for each such row write one sentence about what would go wrong if an engineer moved from one provider to the other and assumed the behaviour carried over.

The row that usually produces the most uncomfortable answer is logging, and if you find that both providers leave detailed data access logging off unless someone pays for it, you have just discovered why so many breach reports contain the phrase "we were unable to determine which records were accessed".
