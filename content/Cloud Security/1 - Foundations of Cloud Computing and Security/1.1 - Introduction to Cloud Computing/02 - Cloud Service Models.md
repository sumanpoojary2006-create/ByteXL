## Introduction

Meera is the only engineer at a three-person diagnostics startup in Pune. The company collects blood samples at home, tests them in a partner lab, and needs a portal where a patient can log in and download the report.

She has to decide how to run it, and she has three genuinely different options in front of her.

She can rent bare virtual servers and build everything herself: install the operating system updates, the web server, the database, configure backups, and keep all of it patched at two in the morning when a vulnerability is announced. She can rent a platform where she uploads her application code and the provider runs it, patches the operating system, and manages the database. Or she can skip building a portal at all and pay a monthly fee for a ready-made patient-report product that already exists, configuring it with her company's logo and her lab's report formats.

All three are cloud. All three will work. What differs is how much of the stack Meera operates, and therefore how much of the security she is answerable for. Those three options have names, `IaaS`, `PaaS`, and `SaaS`, and choosing between them is the single most consequential security decision Meera will make this year, because it silently decides which failures are hers.

**Definition:** The `cloud service models` describe how much of the computing stack the provider operates on your behalf. `Infrastructure as a Service` gives you virtual hardware, `Platform as a Service` gives you a managed runtime for your code, and `Software as a Service` gives you a finished application. Everything the provider does not operate remains your security responsibility, a division known as the `shared responsibility model`.

![Meera compares how much she operates and secures under IaaS, PaaS, and SaaS](images/02_intro_meera_service_models.png)

## One Meal, Three Ways to Get It

Before the formal definitions, a comparison that makes the models stick.

Suppose you want a dosa. You can buy rice, urad dal, and fenugreek, soak them overnight, grind the batter, ferment it, heat your own tawa, and cook it. You control everything, including the fermentation time, and you also own every way it can go wrong. That is IaaS.

You can buy ready-made batter from the shop and cook it on your own tawa. Somebody else guarantees the batter is properly fermented; you still decide the shape, the thickness, and when to take it off the heat. That is PaaS.

You can walk into a restaurant and order a dosa. It arrives finished. You choose masala or plain, and nothing else. That is SaaS.

Notice what changes across the three. Your control drops, and so does your workload, and the two drop together in exactly the same proportion. There is no option that gives you full control with none of the work, and any vendor promising one is selling something. The whole art of the choice is deciding which parts you genuinely need to control.

## Infrastructure as a Service

With `IaaS`, the provider gives you virtualised hardware: compute instances, block storage, virtual networks, and load balancers. Amazon EC2, Azure Virtual Machines, and Google Compute Engine are the standard examples.

The provider operates the physical data centre, the physical servers, the storage hardware, the physical network, and the hypervisor that carves one machine into many. From the operating system upwards, everything is yours. You choose the Linux distribution, you install the packages, you configure the firewall rules, you apply the security patches, you set up the database, you write the application, and you decide who may log in.

Meera's IaaS version of the patient portal means she is personally responsible for the security of the operating system on every instance. When a serious vulnerability in a common library is announced on a Friday evening, nobody at the provider patches her machines. She does, or she remains vulnerable.

IaaS is the right choice when you need unusual control: specific kernel modules, licensed software that must run on a machine you configure, legacy applications that were never designed for a managed platform, or strict regulatory requirements about exactly how a host is hardened. It is the wrong choice for a three-person startup that simply wants a web portal to exist, because it hands Meera a full-time operating system administration job she has no time to do.

## Platform as a Service

With `PaaS`, the provider operates everything up to and including the runtime. You supply your application code and its configuration. Azure App Service, Google App Engine, AWS Elastic Beanstalk, and managed database services such as Amazon RDS all sit here.

Now the provider patches the operating system, maintains the language runtime, manages the database engine, and usually handles scaling and backups too. Meera supplies her Python application and the settings that say which database it talks to and who is allowed in.

This deletes an entire category of failure from her life. She will never again be the reason an unpatched operating system was exploited, because she does not operate one. What remains hers is significant and often underestimated: her own application code, its dependencies, the data inside the database, and every access decision the platform exposes as a setting.

That last item deserves emphasis, because it is where PaaS users actually get breached. A managed database is not automatically a private database. If Meera enables public network access on her managed database instance because it made local testing easier, the provider will do exactly as instructed, patch it faithfully every month, and serve patient reports to anyone on the internet who guesses the password. The platform being managed says nothing about whether it is configured safely.

## Software as a Service

With `SaaS`, the provider operates the entire stack including the application. Gmail, Salesforce, Zoom, and Microsoft 365 are the familiar examples, and so is the ready-made patient-report product Meera is considering.

There is no code to write, no server to patch, no runtime to maintain. What is left to the customer looks small and is not. In SaaS, your security responsibility narrows to four things, and every one of them is a common cause of real breaches.

- **Identity.** Who has an account, who kept an account after they resigned, and whether multi-factor authentication is switched on.
- **Access configuration.** Which role can see which patient's data, and whether the default sharing settings are appropriate.
- **The data itself.** What you choose to upload, and whether that data should have been there at all.
- **Integrations.** Which third-party applications you connected, and what permissions you granted them, often through a consent screen somebody clicked without reading.

The famous SaaS breaches are almost never a compromise of the vendor's code. They are a document library shared with "anyone with the link", a departed employee whose account was never disabled, or an integration granted full mailbox access in 2023 and forgotten.

## The Responsibility Line, Layer by Layer

The following table is worth committing to memory. It is the single most useful object in this unit, and a version of it appears in the security documentation of every major provider.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Layer</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">On-premises</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">IaaS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">PaaS</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">SaaS</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data and its classification</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Identity and access management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Application code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Runtime and middleware</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Operating system and patching</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Virtualisation and hypervisor</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Physical servers, storage, network</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Data centre and physical access</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">You</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider</td>
    </tr>
  </tbody>
</table>

Two rows never move, in any model, with any provider, under any contract. Data and identity are always yours. You can outsource the machines. You cannot outsource the question of who is allowed to see the patient's report.

This is why the industry summarises the model as "the provider is responsible for the security **of** the cloud, and the customer is responsible for security **in** the cloud". The provider guarantees that its data centre is guarded, its hypervisor isolates tenants, and its managed database engine is patched. Nothing in that guarantee stops you from making the database public.

![Meera maps customer and provider responsibilities across IaaS, PaaS, and SaaS](images/02_concept_shared_responsibility.png)

## Where the Line Actually Gets Crossed

Provider-side failures do occur, and when one does it is major news precisely because it is rare. Customer-side failures happen constantly, and the pattern is monotonous enough to be worth naming.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Model</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Typical customer-side failure</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The mistaken assumption behind it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IaaS</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unpatched instance, or a management port left open to the whole internet</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"It is in the cloud, so the provider maintains it"</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">PaaS</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Managed database exposed publicly, or a vulnerable dependency in the deployed code</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"Managed means secured"</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">SaaS</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Over-shared documents, dormant accounts, over-privileged integrations</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"There is nothing for us to secure here"</td>
    </tr>
  </tbody>
</table>

Storage deserves its own mention because it is the most reported cloud failure of the last decade. Object storage services are private by default at every major provider today, and buckets still end up public, because somebody debugging an access problem at eleven at night widened a permission to make the error go away and never narrowed it again. The service was not insecure. The change was.

## What Meera Should Choose

For a three-person diagnostics startup handling health data, the honest recommendation is PaaS for the portal, with a managed database, and SaaS for everything that is not the company's actual product, such as email and document storage.

The reasoning is not that PaaS is more secure than IaaS in the abstract. It is that security responsibility you cannot discharge is worse than security responsibility you never took on. Meera cannot patch operating systems reliably at two in the morning while also being the entire engineering team, so choosing IaaS would mean accepting a duty she is guaranteed to fail. Choosing PaaS moves that duty to an organisation with a team dedicated to it and leaves Meera with the narrower set of responsibilities she can actually meet: her code, her dependencies, her access settings, and her data.

That reasoning is the transferable lesson. Do not ask which model is most secure. Ask which responsibilities your organisation can genuinely fulfil, every week, forever, and pick the model that leaves you holding only those.

## Your Turn

Take one application you know well: your college's exam portal, a food delivery app, or an internal tool from an internship.

Draw the eight-layer table from this lesson as a column, and fill in who would be responsible for each layer under each of the three service models. Then choose the model you think the application actually uses, and write one sentence of evidence for your choice from the outside behaviour of the product.

Finally, the question that matters. Assume the application suffers a breach in which one user can read another user's records. For each of the three service models, say whether that breach would be the provider's fault or the customer's fault. If your answer is "the customer's fault" in all three cases, you have understood the lesson, and you should be able to explain why the answer does not change even when the provider wrote every line of the application code.
