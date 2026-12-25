## Introduction

During a routine access review, Priyanka finds that a contract designer who left the company seven months ago can still sign in to three systems.

His main company account was disabled on his last working day. That part of the process worked. But he had also been given a separate login to the design collaboration tool, another to the customer support platform where he had been checking screenshots, and another to the analytics dashboard. Each was created by a different person, at a different time, for a good reason, and each had its own username and its own password, unconnected to anything else.

Nobody was careless. There simply was no single place where the sentence "this person no longer works here" could be said once and be true everywhere. Disabling his account in the company directory did precisely nothing to the other three, because those three had never heard of the company directory.

Priyanka's finding is the most common access control failure in organisations of every size, and its solution is a single architectural idea: every system should ask one authoritative source who a person is, rather than keeping its own private list. That idea is **identity federation**, and the authoritative source is a **directory service**.

**Definition:** A `directory service` is the authoritative store of an organisation's identities, their attributes, and their group memberships. `Identity federation` is the arrangement by which a separate application trusts that directory to perform authentication, so that the application never holds the user's credentials and never maintains its own list of who exists.

![Priyanka replaces three orphaned contractor logins with applications that trust one authoritative directory](images/04_intro_priyanka_orphaned_accounts.png)

## The Directory as the Single Source of Truth

A directory holds an entry for each person, machine, and group, with attributes such as name, employee number, department, manager, job title, and status. Historically this was Microsoft Active Directory, running on a server inside the office, queried using a protocol called LDAP. In cloud environments it is more often Microsoft Entra ID, Google Workspace, Okta, or a similar hosted directory.

Its security value is not storage. It is that it becomes the one place where a fact about a person is recorded, and everything else derives from it.

That derivation is what makes the joiner, mover, leaver lifecycle work at all.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Event</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">With a central directory</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Without one</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Joiner</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One entry created; group membership grants the right access everywhere</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nine accounts created by six people over three weeks</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mover</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Department attribute changes; old access ends, new access begins</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">New access is added, old access is never removed, and privilege creep begins</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Leaver</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One disable ends every session and every login path</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Priyanka's contractor, still able to sign in seven months later</td>
    </tr>
  </tbody>
</table>

The middle row is the quiet one. Leavers get attention because they are visible events with a date. Movers do not, and internal transfers are how an eight-year employee ends up holding the combined permissions of four different jobs, each grant reasonable when it was made.

## How Federation Actually Works

Federation involves two parties, and the vocabulary is simpler than it looks.

The `identity provider`, or IdP, is the system that authenticates the user and vouches for them. That is the directory.

The `service provider`, or the relying party, is the application the user is trying to reach. That is the design tool, the support platform, or the cloud console.

The flow is the same everywhere. The user tries to reach the application. The application, holding no credentials of its own, redirects the user to the identity provider. The identity provider authenticates the user, applying whatever password policy, multi-factor requirement, and conditional access rules the organisation has set, and then issues a signed statement to the application: this is Priyanka, she is in the design group, this statement expires in one hour. The application verifies the signature using the identity provider's public key, and grants access accordingly.

Three consequences follow immediately, and each solves a problem from earlier lessons.

**The application never sees the password**, so a breach of the application cannot leak organisational credentials.

**Authentication policy is set once, centrally.** Turning on phishing-resistant multi-factor authentication in the directory turns it on for every federated application at the same moment, including ones the security team has never heard of.

**Disabling the directory entry ends everything**, because every application asks the directory at every login.

![A federated sign-in sequence passes signed identity proof from an identity provider to an application](images/04_concept_federated_signin_wide.png)

## SAML and OIDC

Two standards implement this, and the difference is generational rather than philosophical.

`SAML` is the older standard, expressed in XML, and it dominates enterprise applications. The signed statement it issues is called an assertion.

`OpenID Connect`, or OIDC, is the newer standard, built on OAuth 2.0, expressed in JSON, and used by essentially everything modern, including mobile applications and cloud provider integrations. Its signed statement is an ID token, in the JWT format from the previous lesson.

There is one distinction here that interviewers ask about and that beginners consistently get wrong.

**OAuth 2.0 is not an authentication protocol.** It is an authorisation protocol: it lets a user grant an application limited access to a resource on their behalf, which is what happens when you allow an app to read your calendar. It answers "may this app do this thing", not "who is this person". OIDC is the thin layer added on top of OAuth 2.0 that answers the identity question properly. Systems that used raw OAuth as a login mechanism, before OIDC existed, produced a series of well-known vulnerabilities for exactly this reason.

## Provisioning: The Half That People Forget

Federation solves authentication. It does not, by itself, create the user's record inside the application or remove it later, and this is where Priyanka's contractor is only half rescued.

`SCIM`, the System for Cross-domain Identity Management, is the standard that handles this. It is an API by which the directory pushes account creation, attribute updates, group membership changes, and deactivation into each connected application automatically.

The distinction is worth being precise about, because it decides whether an offboarding is real.

- **Federation without provisioning:** the leaver cannot sign in, because the identity provider refuses. Their account still exists inside the application, still holds its permissions, still owns documents, and may still be reachable through any local login the application supports.
- **Federation with provisioning:** the account is deactivated inside the application too, sessions are terminated, and the licence is released, which is the argument that persuades finance to fund the work.

The general rule is that an identity should be born and die in exactly one place, and every other system should learn about both events automatically. An organisation that can prove this has largely solved the access review problem that consumes Priyanka's quarter.

## Federating Into the Cloud Itself

The same mechanism removes the most dangerous credentials in a cloud environment.

Rather than creating individual users inside a cloud account, each with a console password and access keys, the cloud account is configured to trust the corporate identity provider. An engineer signs in to the directory, with the organisation's multi-factor policy applied, and is then permitted to assume a role in the cloud account, receiving short-lived credentials that expire within hours.

Nothing long-lived is created. There is no console password to be reused, no access key to be committed to a repository, and no cloud identity to be forgotten at offboarding, because disabling the directory entry ends the ability to assume the role at all.

The same idea extends to workloads, and this is one of the most valuable practices in modern cloud security. A build pipeline running outside your cloud, on a hosted continuous integration platform, can present a signed token from that platform's own identity provider and exchange it for short-lived cloud credentials. The trust policy on the role specifies exactly which repository and which branch may do this. The result is a deployment pipeline with full production access and no stored secret anywhere, which was impossible a few years ago and is now the expected design.

## When the Identity Provider Is the Target

Centralising identity concentrates risk, and it would be dishonest to teach federation without saying so plainly. If everything trusts one directory, then compromising that directory compromises everything at once.

Three attack paths matter, and all three have appeared in major real-world incidents.

**Compromise of a directory administrator.** An attacker who controls the identity provider can create identities, add themselves to groups, weaken multi-factor policies, and grant access to any federated application, all while appearing entirely legitimate in every downstream audit log. This is why directory administrators are the most protected accounts in an organisation and why they belong on hardware keys.

**Signing key theft.** The identity provider vouches for users by signing statements. An attacker who steals the private signing key can forge an assertion for any user, with any group membership, without touching the directory at all. This attack is known in the SAML world as a golden assertion, and it is particularly nasty because the forged login never appears in the identity provider's logs. It looks like a valid session to every application. Signing keys therefore belong in hardware security modules, a subject the next unit takes up.

**Trust misconfiguration.** A role's trust policy that names an external identity provider too loosely, without pinning the specific subject or repository, allows an unintended party to obtain credentials. This has been a recurring mistake in pipeline federation, where a trust condition matching any repository in an organisation is one wildcard away from matching any repository on the platform.

The correct conclusion is not to avoid centralising. A distributed mess of local accounts, as Priyanka found, fails constantly and silently, whereas a well-protected directory fails rarely and visibly. The conclusion is that the identity provider is now the crown jewel, and it should be defended, monitored, and logged accordingly, with particular attention to changes in trust configuration and to any use of the signing key.

## The Vocabulary at a Glance

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Term</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Answers the question</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Directory service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who exists in this organisation, and what are they?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Federation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can this application trust that directory's word about a user?</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Single sign-on</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can the user authenticate once and reach many applications?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SAML and OIDC</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">In what format is the signed statement carried?</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">OAuth 2.0</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">May this application act on the user's behalf, and how far?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SCIM</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How does the application learn that the person joined, moved, or left?</td>
    </tr>
  </tbody>
</table>

## Your Turn

Take your own college or workplace and list every system you log in to, including email, the learning portal, WiFi, the library, any cloud tool, and any code repository.

Mark each one with S if it uses your single central account, and L if it has its own separate username and password. Then answer one question about your L list: if you left the institution tomorrow, who would remember to disable each of those, and how would they know it existed?

Now design the fix on paper for one L entry. Write down which system would become the identity provider, what the login flow would look like step by step, and what would have to be true for your departure to end that access automatically. Distinguish carefully between the account being unable to sign in and the account being deactivated, because those are the two halves of this lesson and only one of them is federation.

Finally, sit with the uncomfortable version. Assume all of your systems are federated to one directory, and an attacker obtains the directory's signing key. Write down which of your systems would detect anything unusual, and what evidence they would have. If your answer is that every application would see a perfectly ordinary, correctly signed login, you have understood why the identity provider is now the thing that needs the most protection in the entire organisation.
