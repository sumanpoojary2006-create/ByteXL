## Introduction

A security team is asked, in the same quarter, whether it should adopt an AI security product, confidential computing, post-quantum cryptography, and a new identity platform.

Each proposal arrives with urgency attached. Each is backed by a vendor, a conference talk, and a competitor said to be doing it already. The team has capacity for roughly one significant change, and some of these technologies are not yet mature enough to depend on.

Planning for the future is not adopting everything new. It is noticing changes early, connecting them to real business risk, testing the promising ones safely, and keeping current systems able to adapt. A disciplined evaluation protects the roadmap from hype and from complacency, which are failure modes in opposite directions.

**Definition:** `Emerging cloud security trends` are changes in technology, threats, regulation, or operating practice that alter the risk landscape or the design of controls, and which therefore warrant assessment rather than automatic adoption.

![An architecture council uses evidence to choose among simultaneous urgent proposals for AI, confidential computing, post-quantum cryptography, and workload identity](./images/05_intro_future_security_choices.png)

## The Areas Worth Watching, in Plain Terms

Several terms deserve definitions before they can be evaluated.

A **non-human identity** belongs to a workload, service, or automation rather than a person. These now outnumber human identities substantially in most cloud estates, and they are governed far less rigorously, which makes their management the most immediately actionable item on this list rather than a future concern. The standard worth knowing is SPIFFE, with its reference implementation SPIRE, which gives workloads cryptographic identities that are portable across platforms.

**Software supply-chain integrity** is the assurance that the code and artefacts you deploy are what you intended, covering dependencies, build systems, and signing. It moved from specialist concern to mainstream expectation after a series of high-profile compromises.

**AI system security** has two halves that are frequently conflated. Securing your use of AI services asks where prompts, data, and outputs flow, and whether confidential data is leaving through a chat interface. Securing AI-based features you build adds questions about prompt injection, data poisoning, and what an agent with tool access is permitted to do.

**Confidential computing** protects data while it is being processed, using hardware-based isolation, closing the gap left by encryption at rest and in transit that the Module 2 encryption lessons explicitly flagged as unaddressed.

**Cryptographic agility** is the ability to replace algorithms and keys without rebuilding the system. It is the practical response to post-quantum cryptography: rather than predicting timelines, ensure you can change algorithms when you need to.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Trend</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The security question it raises</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Sensible preparation now</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">AI services</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where do prompts, data, and model outputs flow?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Inventory of AI use, a data-handling policy, egress controls</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Non-human identity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How are machine privileges granted, scoped, and retired?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Short-lived workload identity, usage-based permission narrowing</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Supply chain</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can artefacts and dependencies be trusted?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SBOM, signing, provenance, isolated builders</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidential computing</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Must data be protected while in use?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Assess which workloads genuinely require it</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cryptographic change</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can algorithms and keys be replaced?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A cryptographic inventory; avoid hard-coded algorithms</td>
    </tr>
  </tbody>
</table>

Note the pattern in the right column. Almost every sensible preparation is something worth doing on its own merits today, independent of whether the trend materialises as predicted. That is the mark of a good preparatory move.

![An emerging-security funnel evaluates relevance, maturity, risk reduction, integration cost, reversible pilots, and evidence before adopting, watching, or rejecting](./images/05_concept_emerging_trends_funnel.png)

## Post-Quantum Cryptography, Concretely

This is the trend where the timelines are most misunderstood, so it is worth being specific.

A sufficiently capable quantum computer would break the public key algorithms that secure key exchange and signatures today, meaning RSA and elliptic curve cryptography. Symmetric encryption such as AES is far less affected, and doubling the key length addresses it.

NIST published the first standards in 2024: **ML-KEM** for key encapsulation, in FIPS 203, and **ML-DSA** and **SLH-DSA** for signatures, in FIPS 204 and 205. These are real, named, and available, which moves the subject from speculation to migration planning.

The reason to act before the machine exists has a name: **harvest now, decrypt later**. An adversary recording encrypted traffic today can decrypt it whenever the capability arrives. That makes the relevant question not "when will quantum computers work" but "how long must this data stay confidential". For most application traffic the answer is short and the risk is low. For state secrets, long-lived intellectual property, and health records, the answer is decades and the risk is present now.

The migration has already started in places you use. Hybrid key exchange, combining a classical algorithm with ML-KEM so that breaking either alone is insufficient, is deployed in major browsers and content delivery networks, and cloud providers support post-quantum TLS on some service endpoints including AWS KMS.

The practical preparation, and the reason cryptographic agility is the item on the table rather than post-quantum adoption, is straightforward. Build a **cryptographic inventory**: which algorithms are used where, in which libraries, with which key lengths, and how a change would be deployed. Organisations that have one will migrate as a series of upgrades. Organisations with algorithm names hard-coded across two hundred services will migrate as a programme.

![An architecture team prepares for post-quantum migration by inventorying cryptography, prioritising long-lived secrets, piloting hybrid ML-KEM, and making algorithm rotation routine](./images/05_concept_crypto_agility_quantum.png)

## Supply Chain Integrity Has Standards Now

The generic advice to trust your dependencies has been replaced by named frameworks and working tooling, which makes this the most immediately implementable trend on the list.

**SLSA**, the Supply-chain Levels for Software Artifacts framework, defines increasing levels of assurance about how an artefact was built. Its central requirement is `provenance`: a signed statement, produced by the build system rather than by the developer, recording what source was built, by which builder, with what inputs.

**Sigstore** provides signing without long-lived signing keys, using short-lived certificates tied to an identity, which removes the key management problem that made artefact signing rare. The `cosign` tool signs and verifies container images with a couple of commands.

The enforcement point is deployment. Binary Authorization on Google Kubernetes Engine, and equivalent admission controllers elsewhere, refuse to run an image that does not carry the expected signature and provenance.

```bash
# Sign an image at build time, keylessly
cosign sign --yes registry.example.com/orders-api:1.8.3

# Refuse to deploy anything not signed by our build identity
cosign verify registry.example.com/orders-api:1.8.3 \
  --certificate-identity-regexp '^https://github\.com/acme/.+' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

Read the second command as the control it is: this is the deployment gate refusing anything our own pipeline did not build. Combined with the software bill of materials from the vulnerability lesson, it answers both questions an incident raises, which are what is in this artefact and where did it come from.

## AI Security, Both Halves

This is the fastest-moving area and the one where students will be asked to have an opinion soonest, so it is worth separating the two halves properly.

**Securing your use of AI.** Employees paste data into chat interfaces, and teams wire models into products without a review. The controls are ones this course has already built: an inventory of which AI services are in use, a data-handling policy stating what may be sent, egress controls and DLP at the boundary, and preference for enterprise offerings with contractual commitments that inputs are not used for training. This is the shadow IT problem from Module 1 with a new interface.

**Securing AI features you build.** The OWASP Top 10 for Large Language Model Applications is the reference list, and three items dominate practical risk.

`Prompt injection` is the defining vulnerability of the category. Instructions embedded in content the model processes, a web page, a document, an email, are treated by the model as though they came from the user. There is no complete fix, because the model has no reliable way to distinguish instructions from data, which makes this structurally different from injection flaws in databases where parameterisation solves it cleanly.

`Excessive agency` is what turns that into an incident. A model that can only produce text is bounded by what a wrong answer costs. A model given tools, permissions, and the ability to act inherits the blast radius of those permissions, and a successful injection then acts with them.

`Sensitive information disclosure` covers a model revealing data from its context, its training, or another tenant.

The mitigations are recognisably the principles of this course rather than anything novel. Treat all model output as untrusted input, and validate it before it reaches another system. Give an AI agent its own identity with least privilege, scoped exactly to the tools it needs, which is the machine identity discipline from the automation lesson applied to a component that improvises. Require human approval for consequential actions. Log prompts and tool calls as you would any other privileged activity. And use the provider guardrail services, such as Amazon Bedrock Guardrails, Azure AI Content Safety, or Vertex AI safety filters, as one layer rather than as the boundary.

The single most useful sentence to carry into an AI design review is that **an agent's permissions are its blast radius**, and it is the same sentence as least privilege, which is why an engineer who understood Module 2 is already most of the way to securing an AI system.

## Confidential Computing, and When It Is Warranted

The gap it closes is real and was named explicitly in the encryption at rest lesson: data is decrypted in memory while being processed, and anyone with sufficient access to the host can read it there.

Hardware-based trusted execution environments protect that memory from the host operating system, the hypervisor, and therefore the cloud provider's own operators. AWS Nitro Enclaves, Azure Confidential VMs and confidential containers, and Google Confidential VMs and Confidential Space are the mainstream implementations, built on AMD SEV-SNP and Intel TDX.

`Attestation` is the part that makes it more than a claim: the environment can produce a signed statement about what code is running inside it, which a key management service can require before releasing a key. That is a genuinely strong property, and it is the answer to the hospital's question in the cloud key management lesson about whether the provider could decrypt.

The honest assessment is that it matters for a narrow and growing set of cases: multi-party computation where several organisations pool data none will show the others, workloads under regulation that names the infrastructure operator as a threat, and processing of highly sensitive material where the provider must be excluded technically rather than contractually. For the great majority of workloads it adds cost and operational complexity for a threat that ranks well below misconfigured permissions.

## Evaluate Against a Problem, Not a Product

The failure that wastes the most money is choosing a technology before defining the problem, which produces an expensive demonstration that never reaches production.

The order that works is the reverse. Name the business problem or control gap first, in the vocabulary of the risk it creates. Then ask which approaches address it, of which a product may be one. Then assess maturity, dependencies, operating model, required skills, lock-in, and failure modes.

The maturity question deserves specific attention because it is the one enthusiasm skips. A technology can be genuinely promising and still be a poor choice this year, because its operational tooling is immature, its failure modes are not yet documented, and the people who understand it are scarce. Being second is frequently the better position in security infrastructure.

## Run a Bounded Experiment

A **bounded experiment** has a small scope, representative data, defined success criteria, and an exit plan agreed before it starts.

A workable example: adopt platform-issued workload identity for one internal service for four weeks. Measure the operational effort to implement, the number of access failures caused, the resulting credential lifetime compared with the previous static key, and whether incident visibility improved. Decide at the end against criteria set at the beginning.

The exit plan is the part that distinguishes an experiment from a commitment. Pilots without stop conditions become production by default, which is how organisations end up depending on immature technology that nobody formally chose.

Two further disciplines: use **representative data**, since a pilot on synthetic data proves little about operational reality, and **record the decision** with its reasoning and a date to reassess, so that a rejection based on immaturity is revisited when the technology matures rather than becoming permanent.

## Regulation Is a Trend Too

Technical change gets the attention; regulatory change more often forces the roadmap.

Data protection law continues to expand, with more jurisdictions adopting comprehensive regimes and more requirements around residency and cross-border transfer, including India's DPDP Act. Sector rules for operational resilience increasingly mandate specific testing and provider oversight, with the EU's DORA for financial entities and NIS2 for essential sectors as the current examples. And AI-specific regulation is arriving: the EU AI Act imposes obligations that scale with the risk of the system, which means a classification exercise for AI features rather than a single compliance posture.

The preparation is the same for all of them and is worth doing regardless: know what data you hold and where, be able to produce evidence continuously rather than on request, and keep the ability to change where processing happens. Organisations with those three capabilities absorb regulatory change as configuration; those without absorb it as a programme.

## Where to Watch, and How Often

Horizon scanning fails when it is either constant, which consumes attention, or absent, which produces surprise. A quarterly rhythm with a small number of credible sources works for most organisations.

The sources worth weighting are those with evidence behind them: incident reports and post-mortems from organisations that publish them, standards bodies and national security agencies such as NIST and CISA, CERT-In advisories for Indian organisations, the major providers' security roadmaps, and research with reproducible results. Vendor marketing is a signal about what is being sold rather than what is changing, which is useful information provided it is labelled correctly.

Internal signals matter as much and are usually ignored. Recurring findings, repeated exception requests for the same control, and engineering teams independently reaching for the same workaround all indicate that current standards no longer fit, which is a more reliable prompt for change than any external trend.

## Saying No Is Part of the Job

A security function that evaluates every proposal and adopts most of them is not exercising judgement, and the roadmap it produces will be a collection of half-finished pilots.

Declining well is a skill. It means stating which problem the proposal addresses, why that problem ranks below what is already committed, and what would change the answer. A rejection recorded with its reasoning and a reassessment date is a decision; one delivered as reluctance is an argument that will return next quarter unchanged.

It also protects the proposals that deserve to succeed, because an organisation running one change properly does it well, while one running four does none of them.

## Building an Organisation That Can Absorb Change

The durable answer to a shifting landscape is not a prediction; it is a set of capabilities that make change cheaper to absorb whatever arrives.

Four are worth investing in, and each has appeared elsewhere in this course. **A current inventory of assets, data, and identities**, because every response to every new requirement begins with knowing what you have. **Evidence generated automatically**, so that a new obligation is a query rather than a project. **Infrastructure and policy expressed as code**, so a new standard is applied by changing a template rather than by touching every resource. And **the ability to deploy quickly and safely**, since every response to a newly disclosed weakness is ultimately bounded by how fast a change reaches production.

An organisation with those four can adopt a new control, satisfy a new regulation, or respond to a new class of attack in weeks. One without them treats each as a multi-quarter programme, and falls further behind with each cycle.

## What Does Not Change

A closing observation worth carrying out of this course. The technologies on this list will be replaced by others, and several of the specifics here will date.

What does not date is the reasoning. Identity remains the primary control plane, because the perimeter went away in the first lesson and never came back. Least privilege still bounds the damage of any compromise, whether the compromised thing is a person, a service account, or an AI agent. Defaults still decide outcomes at scale. The network still limits who can knock while identity decides whether the door opens. Visibility still determines whether you can detect or respond. Evidence still separates a control that works from one that is believed to work. And every decision is still a trade-off that should be recorded with its assumptions, so that a future team can tell when it has expired.

An engineer who holds those principles can evaluate a technology that does not yet exist. One who has memorised this year's product categories cannot, and that difference is what the whole course has been for.

## Your Turn

Choose one trend from the table, ideally the one someone in your organisation has recently proposed.

Write the specific business problem or control gap it would address, in terms of a risk that exists today. If you cannot name one, that is the finding, and it is the most common outcome of this exercise.

Then assess it honestly on four axes: maturity, the dependencies it introduces, the skills required to operate it, and the lock-in it creates. Note which of these would be a problem for your organisation specifically rather than in general.

Next, do the post-quantum version of the exercise, because it is the one with a real deadline. Pick one dataset you are responsible for and answer a single question: how many years must this stay confidential? Then decide whether harvest-now-decrypt-later is a risk you are actually carrying, and whether you could list every place its encryption algorithm is chosen.

Finally, design a four-week bounded experiment with a defined scope, representative data, measurable success criteria, and an explicit stop condition. Write down what evidence would justify adoption, what would justify delay, and what would justify rejection, and commit to those before you start. The discipline of writing the rejection criteria in advance is what keeps an experiment from quietly becoming an architecture, and it is the last habit this course asks you to take with you.
