# Unit 2.2: Encryption and Cryptographic Key Management

**Module 2: Identity, Access, and Encryption Management**

Goal: understand what encryption actually guarantees, where it applies in a cloud environment, and why the difficult part is never the algorithm but the key.

Unit 2.1 answered who is asking. This unit answers what an attacker gains if they get past that answer. Encryption is the control that makes stolen data useless, and it is also the control most often deployed as a checkbox, where the data is encrypted, the key sits beside it, and nothing has been achieved. The recurring question in every lesson here is not "is it encrypted" but "who holds the key, and who can ask it to decrypt".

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
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="01%20-%20Cryptography%20Fundamentals.md">Cryptography Fundamentals</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Symmetric, asymmetric, hashing, and signatures, and exactly what each one guarantees</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">02</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="02%20-%20Data%20Encryption%20in%20Transit.md">Data Encryption in Transit</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">TLS, certificates, internal traffic, and why the last hop is usually the unencrypted one</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">03</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="03%20-%20Data%20Encryption%20at%20Rest.md">Data Encryption at Rest</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which threats disk encryption stops, which it does not, and where application-level encryption belongs</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">04</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="04%20-%20Key%20Management%20Strategies.md">Key Management Strategies</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Key hierarchies, rotation, separation of duties, and planning for a key you must destroy</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">05</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="05%20-%20Cloud%20Key%20Management%20Services.md">Cloud Key Management Services</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Provider-managed, customer-managed, and customer-supplied keys, HSMs, and what each buys</td>
    </tr>
  </tbody>
</table>

**Style:** professional, beginner-friendly, no emojis, no em dashes; standardized Introduction heading, narrative flow, each lesson ends with a paper exercise.
