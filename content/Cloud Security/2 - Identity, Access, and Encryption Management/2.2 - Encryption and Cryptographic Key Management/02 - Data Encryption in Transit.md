## Introduction

A penetration testing team is hired by an insurance company for a two-week assessment. On day three they report something the company's engineers initially refuse to believe.

The company's website has an excellent security rating. Its certificate is valid, it uses a current version of TLS, it scores highly on every public scanner, and the padlock appears correctly in every browser. All of that is true.

What the testers found is that the encryption ends at the load balancer. From there, the request travels to the application servers as ordinary unencrypted HTTP, because the internal network is private and the engineers reasoned, quite sincerely, that traffic inside their own network did not need protecting. The application then queries the policy database over an unencrypted connection for the same reason.

The testers had earlier compromised a low-value container running an outdated image processing service in the same network segment. From there, they simply watched the traffic going past, and collected policy numbers, dates of birth, and claim histories in plain text, for two days, without touching the database or defeating a single access control.

The company had encryption in transit. It had it for the part of the journey that a scanner can see from the internet, which is the part attackers had already decided not to attack. **Encryption in transit** is a property of a whole path, not of its first hop.

**Definition:** `Encryption in transit` protects data while it moves between systems, so that any party able to observe the network sees only ciphertext. In practice this means `TLS`, the protocol underneath HTTPS, applied to every connection on the path rather than only to the connection facing the public internet.

![An insurance company discovers that TLS protects the public hop but leaves two internal hops in plaintext](images/02_intro_tls_every_hop.png)

## What TLS Actually Provides

`TLS`, or Transport Layer Security, is the successor to SSL, and the word SSL survives in conversation and in product names long after the protocol itself was retired. When somebody says SSL certificate today, they mean a TLS certificate.

A TLS connection provides three things, and it is worth separating them because people usually name only the first.

**Confidentiality.** An observer sees encrypted bytes.

**Integrity.** Any modification of the data in flight is detected, so an attacker cannot alter a request even without reading it.

**Server authentication.** The client verifies that the server genuinely is the domain it claims to be, using a certificate signed by an authority the client trusts. This is the part that matters most and gets the least attention, because encryption to an impostor is worthless. An attacker who can make you connect to them, and can present a certificate you accept, gains everything.

## How a Connection Gets Established

The handshake is worth understanding in outline, because several security decisions become obvious once you have seen it.

1. The client says hello, listing the TLS versions and cipher suites it supports.
2. The server chooses from that list and presents its certificate.
3. The client validates the certificate: is it signed by an authority I trust, is it for the domain I asked for, is it within its validity dates, and has it been revoked?
4. The two sides perform a key exchange that produces a shared symmetric key which no observer can derive.
5. All subsequent traffic uses fast symmetric encryption with that key.

This is the hybrid pattern from the previous lesson, in the wild. Asymmetric cryptography establishes trust and agrees a key; symmetric cryptography does the actual work.

Step four has a property worth naming, because it is a genuine improvement of the last decade. Modern key exchange provides `forward secrecy`, meaning the session key is generated fresh and is not recoverable from the server's private key afterwards. An attacker who records encrypted traffic today and steals the server's private key in three years still cannot decrypt what they recorded. Older configurations lacked this, which is one of several reasons TLS 1.2 with modern cipher suites, or TLS 1.3, is the minimum acceptable configuration and older versions must be disabled rather than merely discouraged.

![A TLS handshake validates the certificate chain, creates a fresh session key, and preserves forward secrecy](images/02_concept_tls_handshake_trust.png)

## Certificates and the Trust Chain

A certificate binds a public key to an identity, and it is believable because a `certificate authority` signed it, and your operating system or browser ships with a list of authorities it trusts.

The chain runs from a root authority, whose certificate is in your trust store, through one or more intermediates, to the certificate for the specific domain. Validation walks the chain to a trusted root, and fails if any link is missing, expired, or untrusted.

Three practical points follow.

**Free is fine.** Automated authorities issue domain-validated certificates at no cost, and the encryption they provide is identical to that of an expensive certificate. What you pay more for is a stronger verification of organisational identity, not stronger cryptography.

**Expiry is an outage.** Certificate lifetimes have been shortening deliberately, and are now measured in weeks rather than years. Any process that depends on a person remembering to renew will eventually fail on a holiday, and several very large public outages have had exactly this cause. Automated issuance and renewal is not an optimisation, it is the only sustainable approach.

**Private certificate authorities are for internal use.** For service-to-service traffic inside your own environment, you run your own authority, issuing certificates that only your own workloads trust. Cloud providers offer this as a managed service, which removes the considerable difficulty of operating one safely.

## The Internal Network Is Not Safe

The insurance company's mistake is common enough to deserve a direct treatment, because it rests on an assumption that used to be defensible.

The assumption is that traffic inside a private network cannot be observed, so encrypting it adds cost for no benefit. In a data centre with physical cables and controlled access, that was roughly true. In a cloud environment it is not, for three specific reasons.

**Your network contains workloads you do not fully control.** Containers, third-party agents, vendor integrations, and code from dependencies all run inside the boundary. The testers' foothold was an outdated image processing service, not a break through the firewall.

**The boundary is soft.** A single compromised workload, a misconfigured security group, or an exposed management port puts an attacker inside a network where everything speaks plain text.

**Encryption in transit is evidence.** Regulations and contracts increasingly require it end to end, and "the internal segment was private" is not an argument a regulator accepts after an incident.

The modern position, and the one that Module 6's zero trust lesson formalises, is that the network provides no trust at all. Every connection authenticates and encrypts, regardless of where its endpoints sit. In practice this means internal service-to-service calls use TLS with certificates from an internal authority, and often `mutual TLS`, where both sides present certificates so each service proves its identity to the other.

## Where the Encryption Stops

The single most useful habit from this lesson is to draw the full path of a request and mark every hop, then ask what protects each one.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Hop</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Commonly protected?</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What is usually missing</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Browser to load balancer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Almost always</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nothing; this is the hop everyone tests</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Load balancer to application</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Often not</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">TLS re-established after termination</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application to database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Frequently not</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">TLS available and not enabled in the connection string</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application to internal service</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Frequently not</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Internal certificate authority never set up</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application to third-party API</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Usually</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Certificate validation disabled to fix an error once</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Backup or log shipping</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Rarely examined</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nobody thought of it as a data path</td>
    </tr>
  </tbody>
</table>

The last row of that table repeats a warning from the deployment models lesson, and it repeats because it keeps happening. Logs, backups, metrics, and analytics extracts are data paths, and they are the ones no assessment scope includes.

The fifth row deserves a sentence of its own because it is the most damaging one-line change in this entire subject. Disabling certificate verification, whether by a flag on a command, a setting in a client library, or a call that trusts all certificates, turns TLS into encryption with no authentication. The connection is still encrypted, to whoever answered, which means an attacker who can redirect the connection reads and modifies everything while the padlock logic in your code reports success. This change is almost always made once, during development, to get past an error, and it is almost never reverted.

## Termination, Passthrough, and Re-encryption

The load balancer decision has a vocabulary worth knowing, since it is the hop where the insurance company failed.

**TLS termination** means the load balancer decrypts, then forwards in plain text. This gives the load balancer visibility for routing and inspection, and it leaves the internal hop exposed.

**TLS passthrough** means the encrypted connection continues untouched to the backend. It is the most private and prevents the load balancer from doing anything that requires reading the request.

**Re-encryption**, sometimes called bridging, means the load balancer decrypts, inspects or routes, then opens a fresh TLS connection to the backend. This is usually the right answer: you keep the routing and inspection capabilities, and no hop travels in the clear.

The cost of re-encryption is a small amount of computation and one more certificate lifecycle to automate, which is a modest price for removing the exact gap the testers exploited.

![A security engineer compares TLS termination, passthrough, and re-encryption by marking the encryption state of every browser, load-balancer, and application hop](images/02_concept_tls_termination_modes.png)

## Other Paths That Need the Same Question

Two more mechanisms are worth naming because they encrypt paths that TLS does not naturally cover.

A `VPN` creates an encrypted tunnel between networks or between a user and a network, which is how the private connection in the hybrid cloud lesson is secured. It protects everything inside the tunnel regardless of whether each protocol supports TLS, which makes it valuable for older systems.

`Private connectivity services`, offered by every major provider under names such as PrivateLink or Private Service Connect, keep traffic between your network and a cloud service on the provider's internal network rather than routing over the public internet. This is not a substitute for TLS, and it is a strong complement: the traffic is both encrypted and never exposed to the internet at all.

For users on untrusted networks, a further detail matters. `HSTS` is a response header that instructs a browser to only ever contact a site over HTTPS, which closes the small window where a first request goes out unencrypted and can be intercepted and downgraded.

## Your Turn

Choose one request in a system you know, ideally one you have built, and follow it from a user's device to the data and back.

Draw every hop as a box and an arrow. Do not stop at the application: include the database, any cache, any queue, any external API, the log shipper, and the backup process. Most people find between five and nine hops, and most people are surprised by two of them.

For each arrow, write down what protects it: a TLS version, or nothing. Then mark the arrows you have personally verified rather than assumed, and notice how few they are. Verification for most hops is a single command or a single configuration line, and assumption is what the insurance company's engineers had.

Finally, take the hop you are least sure about and answer this: if an attacker had a foothold on one ordinary workload in that network, positioned to observe that arrow, what would they collect in an hour? Write the answer as a list of fields, not as a sentence. Seeing the words policy number, date of birth, and claim history written in your own handwriting is what turns this lesson from a rule into a habit.
