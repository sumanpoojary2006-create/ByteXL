## Introduction

A cloud application uses managed databases, serverless functions, and provider-maintained infrastructure, and the team assumes this makes it secure.

Then three things are found. An API returns another customer's order when the numeric identifier in the URL is changed. A deployment file contains a long-lived secret, committed eight months ago. The runtime role attached to the service can modify far more data than the service has ever needed.

The provider secures the data centre and operates the database. It cannot decide which customer should be able to read which order. Application logic, identities, configuration, dependencies, and data handling remain entirely the team's responsibility, and none of the three findings is something a managed service could have prevented.

**Definition:** `Cloud application security` protects code, dependencies, APIs, identities, runtime configuration, and data across the software lifecycle, in the layers the provider's shared responsibility model leaves to the customer.

![Managed infrastructure still leaves customer authorization, secrets, and runtime privilege as application-team responsibilities](./images/03_intro_managed_infra_app_risk.png)

## Authentication Is Not Authorisation

The first finding is the most common serious vulnerability in web applications, and it rests on a distinction worth stating precisely.

**Authentication** asks who you are. **Authorisation** asks whether you may perform this specific action on this specific object.

A valid login answers only the first. If the code checks that a user is signed in and then fetches whatever order number the request names, every signed-in user can read every order. This is broken object-level authorisation, and it is common because the normal interface never generates such a request, so it is never encountered in testing.

The remedy is structural rather than vigilant. Authorisation should be enforced where the data is fetched, using the requesting identity, so that the unsafe query cannot be written. A repository method that requires a caller identity and filters by ownership makes the mistake impossible; a convention that developers should remember to check makes it inevitable.

## The Attack Surface Is a Chain

The **attack surface** is every place an attacker can interact with the application: public pages, APIs, upload fields, background queues, administrative tools, third-party callbacks, and any cloud resource exposed directly.

Mapping it makes clear that application security is a chain rather than a wall. A strong login cannot compensate for an unprotected API, and neither can compensate for a runtime identity that may read the entire database.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Risk</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Control</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How it is verified</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">API</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Broken object-level authorisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Ownership enforced at data access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A test where user A requests user B's object</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Injection or logic flaw</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Parameterised queries, review, security testing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Adversarial input tests in the pipeline</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dependency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Known vulnerability in a library</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Inventory and update policy</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dependency scan with an owner for findings</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Pipeline</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Artefact tampering</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Isolated build, signed releases</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Signature verification at deployment</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Runtime</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Privilege abuse after compromise</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Minimal workload identity, sandboxing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Permission review against actual usage</td>
    </tr>
  </tbody>
</table>

![The cloud application security chain protects code, dependencies, API authorization, secrets, artifacts, configuration, identity, runtime, and data](./images/03_concept_application_security_chain.png)

## Secrets and Runtime Identity

The second and third findings share a root cause: the application holds standing credentials it does not need.

A secret in a repository is compromised from the moment it is committed, because it exists in the history even after removal, and the history is copied to every clone. Rotation, not deletion, is the response. The structural fix is that applications should not hold long-lived secrets at all. Cloud platforms issue short-lived workload identities to running compute, so the credential is minted on demand, expires in minutes, and never exists in a file.

The runtime permission problem is the same idea applied to scope. A service that reads one table should hold a role that permits reading one table. The practical method for getting there is to grant narrowly and then widen based on observed denials, rather than granting broadly and intending to narrow later, which never happens because nothing forces it.

Both of these determine what an attacker gets **after** they find a flaw, which is why they matter even in an application with no known vulnerabilities.

## What a Clean Scan Does Not Prove

A dependency scan reporting zero findings is worth having and proves less than teams assume.

It says nothing about whether authorisation is enforced, because that is business logic and no scanner knows which customer owns which order. It says nothing about business-rule abuse, such as applying a discount twice or refunding more than was paid. It says nothing about long-lived secrets, excessive runtime permissions, containers running as root, or logs that record security events nobody reads.

The general point is that automated tools find known classes of flaw in known places. The findings in the opening scenario are all outside that set, which is why they survived to production in an application that presumably passed its scans.

## The Failure Categories That Dominate in Cloud

Application security has a long catalogue, and in cloud environments a small number of categories account for most serious findings. Knowing which ones to prioritise is more useful than knowing the whole list.

**Broken access control** leads, as it did in the OWASP lesson, and the object-level variant described above is its most common form. It is first because it cannot be found by scanners and is not visible through the normal interface.

**Server-side request forgery** deserves specific attention in cloud because of a detail that does not exist elsewhere. If an application fetches a URL supplied by a user, an attacker can point it at the cloud instance metadata service, which returns credentials for the workload's own role. A vulnerability that looks like a minor URL-fetching feature becomes credential theft. The defences are to require the newer metadata service version that resists this, to restrict outbound requests to an allow-list, and never to fetch user-supplied URLs from a workload holding privileged identity.

**Injection** persists, and in cloud it extends beyond SQL to query languages of managed services, template engines, and command interfaces.

**Insecure deserialisation and dependency flaws** matter because a single vulnerable library can be reachable from an internet-facing endpoint, which is the difference between a scan finding and an incident.

**Security misconfiguration** is the category cloud amplifies most, because a single setting can expose a data store to the entire internet in a way no on-premises equivalent could.

## Testing That Finds What Scanners Cannot

Automated tools find known flaws in known shapes. The findings that end up in incident reports are usually business-logic flaws, and finding those needs deliberate design.

Three techniques are worth building into the pipeline. **Authorisation matrix tests** enumerate roles against resources and assert both what each may do and what each may not; the negative assertions are the ones that catch regressions. **Abuse-case tests** encode the adversarial user stories from the design phase, such as applying a discount twice, refunding more than was paid, or advancing an order state without payment. And **fuzzing** feeds malformed and boundary inputs to APIs to find handling that assumes well-formed data.

To these, add a periodic **manual review of the highest-risk paths**, since a human reading the authorisation logic for the payment flow will notice things no tool encodes. The point is not that automation is inadequate but that it covers a specific band, and the residual band is where the expensive failures live.

## Data Handling Is Part of Application Security

Applications leak sensitive data in ways that have nothing to do with access control, and these paths are consistently under-examined because they are not where anyone looks for a vulnerability.

**Logs** are the most common. An application that logs the full request body for failed requests will log passwords, tokens, card numbers, and health information, into a system with broader access than the database and longer retention than anyone intends. Redaction belongs in the logging layer, applied by default to known-sensitive field names, rather than being remembered at each call site.

**Error messages** returned to clients frequently include stack traces, query fragments, or internal identifiers, each of which tells an attacker about the system's structure. Return a correlation identifier to the user and keep the detail server-side.

**Third-party scripts** in a browser page can read anything on that page, which is why a payment form with an analytics tag on it is a different risk from one without.

**Backups, exports, and test fixtures** carry production data into environments with weaker controls, which is the same finding the HIPAA lesson recorded as the most common one in engineering organisations.

The unifying question is where data goes that is not the database, and asking it explicitly during design usually surfaces two or three paths nobody had considered.

## Where Responsibility Actually Sits

The shared responsibility model is stated in every cloud course and applied inconsistently, usually because it is remembered as a diagram rather than as a set of specific questions.

The reliable way to use it is per service and per concern. For a managed database, the provider patches the engine, secures the host, and encrypts the storage volume. You decide who may connect, what the network path is, which identity the application uses, whether the data is classified correctly, whether backups exist and have been restored, and which queries the application is permitted to run.

The pattern generalises: the provider secures the service, and you secure your use of it. Every finding in this lesson's opening scenario falls on the customer side of that line, which is why a fully managed stack offered no protection against any of them.

One practical consequence worth stating. Moving to a more managed service reduces the surface you must secure and never reduces it to nothing, and the residual surface is the one that contains your business logic and your data, which is where the incidents that matter come from.

## Your Turn

Trace one request end to end in an application you know, "view my order" or its equivalent, from the browser through the API, the application code, the runtime identity, and the database.

At each step, write down the security decision that must succeed for the request to be safe. Most people find between four and six, and most find at least one where the answer is that nothing is actually checked.

Then write the test that matters: sign in as one user and request another user's object. Run it. This single test finds the most common serious vulnerability in web applications, and it takes ten minutes.

Finally, look at the runtime identity your application uses and compare its permissions against what the code actually calls. Write down the gap. That gap is precisely what an attacker inherits after exploiting any flaw anywhere in the application, and narrowing it is usually the highest-value change available.
