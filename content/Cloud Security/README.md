# Cloud Security

6 modules, 11 units, 54 reading-material topics. Source of truth: `Cloud Security - Live ByteXL TOC.xlsx`, sheet `Reading Materials`.

Cloud security is the practice of protecting data, applications, identities, and infrastructure that live in someone else's data centre. This course begins with what the cloud actually is and who is responsible for what, then works outward through identity, encryption, networks, data, compliance, monitoring, incident response, and architecture. Rather than presenting a catalogue of AWS, Azure, and GCP services, the course teaches the reasoning a security engineer applies before choosing any service, so that the same judgement survives a change of provider.

## Modules and Units

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Module</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Unit</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Key question</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Topics</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1. Foundations of Cloud Computing and Security</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="1%20-%20Foundations%20of%20Cloud%20Computing%20and%20Security/1.1%20-%20Introduction%20to%20Cloud%20Computing/">1.1 Introduction to Cloud Computing</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What is the cloud, and who owns which part of it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">1. Foundations of Cloud Computing and Security</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="1%20-%20Foundations%20of%20Cloud%20Computing%20and%20Security/1.2%20-%20Security%20Fundamentals%20in%20Cloud/">1.2 Security Fundamentals in Cloud</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What are we protecting, from whom, and how much is it worth?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">2. Identity, Access, and Encryption Management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="2%20-%20Identity,%20Access,%20and%20Encryption%20Management/2.1%20-%20Identity%20and%20Access%20Management%20(IAM)/">2.1 Identity and Access Management</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who is asking, and what are they allowed to do?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">2. Identity, Access, and Encryption Management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="2%20-%20Identity,%20Access,%20and%20Encryption%20Management/2.2%20-%20Encryption%20and%20Cryptographic%20Key%20Management/">2.2 Encryption and Cryptographic Key Management</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How do we make stolen data useless?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">3. Network and Infrastructure Security</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="3%20-%20Network%20and%20Infrastructure%20Security/3.1%20-%20Cloud%20Network%20Security/">3.1 Cloud Network Security</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which packets are allowed to reach which machine?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">6</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4. Data Security and Compliance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="4%20-%20Data%20Security%20and%20Compliance/4.1%20-%20Data%20Security%20in%20Cloud/">4.1 Data Security in Cloud</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where does the data live, and can we get it back?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4. Data Security and Compliance</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="4%20-%20Data%20Security%20and%20Compliance/4.2%20-%20Compliance%20and%20Governance/">4.2 Compliance and Governance</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What does the law require, and can we prove we did it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">6</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5. Security Operations and Incident Management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="5%20-%20Security%20Operations%20and%20Incident%20Management/5.1%20-%20Security%20Monitoring%20and%20Logging/">5.1 Security Monitoring and Logging</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How would we ever know something went wrong?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5. Security Operations and Incident Management</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="5%20-%20Security%20Operations%20and%20Incident%20Management/5.2%20-%20Incident%20Response%20and%20Recovery/">5.2 Incident Response and Recovery</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What do we do in the first hour, and how do we come back?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">6. Cloud Security Best Practices and Advanced Topics</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="6%20-%20Cloud%20Security%20Best%20Practices%20and%20Advanced%20Topics/6.1%20-%20Security%20Architecture%20and%20Design/">6.1 Security Architecture and Design</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How do we build systems that are secure by construction?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">4</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">6. Cloud Security Best Practices and Advanced Topics</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="6%20-%20Cloud%20Security%20Best%20Practices%20and%20Advanced%20Topics/6.2%20-%20Operational%20Security%20Excellence/">6.2 Operational Security Excellence</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How do we keep it secure on the thousandth day?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">5</td>
    </tr>
  </tbody>
</table>

## The Mental Model Running Through the Course

Every cloud security decision answers one of five questions, and the whole course is those five questions asked in increasing detail.

**Who are you?** That is identity, and it is the first control plane because in a cloud there is no building to walk into and no cable to unplug. **What may you do?** That is authorisation, expressed as policy. **Can anyone read it if they steal it?** That is encryption and key management. **Can anything reach it?** That is network and infrastructure security. **Would we know, and could we prove it?** That is logging, monitoring, incident response, and compliance.

A useful habit forms once these five sit in order. Given any new cloud service, feature, or breach report, walk the five questions and the gap will usually announce itself. The classic public storage bucket breach is a "what may you do" failure. The stolen laptop with a hard-coded key is a "can anyone read it" failure. The intrusion discovered nine months later by a journalist is a "would we know" failure.

## The Shared Responsibility Line

The single idea that separates cloud security from traditional security is that the provider secures some layers and you secure the rest, and the boundary moves depending on which service model you buy. Almost every real cloud breach happens on the customer's side of that line, which is the opposite of what most newcomers assume. The course returns to this line in nearly every unit, because "is this mine or theirs?" is the question that decides who has to act.

## What This Course Does Not Cover

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Not covered</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Why</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Console click-throughs for a specific provider</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider user interfaces change every few months; the reasoning behind a setting does not. Concepts are taught with AWS, Azure, and GCP named as examples, not as a click sequence to memorise.</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Offensive security and exploit development</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attacks are studied as far as is needed to defend against them. Writing working exploits belongs to a dedicated penetration testing course.</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cryptographic mathematics</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The course teaches what each primitive guarantees and how to manage keys correctly. Proving why AES or RSA is hard to break belongs to a cryptography course.</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Certification exam drilling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The material covers most of what security certifications test, but it is organised for understanding rather than for question banks.</td>
    </tr>
  </tbody>
</table>

**Style:** professional and beginner-friendly. Each lesson opens with a concrete scenario, explains unfamiliar terms where they first appear, and uses topic-specific headings instead of a repeated outline. Tables and exercises appear where they genuinely help. Every visual follows the completed section it explains, contains useful instructional labels without a section title, and stays within the course's dark navy, cyan, and gold visual system.
