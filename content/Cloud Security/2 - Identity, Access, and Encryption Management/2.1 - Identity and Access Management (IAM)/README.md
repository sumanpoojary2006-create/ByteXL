# Unit 2.1: Identity and Access Management (IAM)

**Module 2: Identity, Access, and Encryption Management**

Goal: understand how a cloud decides who is asking and what they are permitted to do, and why identity has replaced the network perimeter as the primary security control.

Module 1 established that the cloud control plane sits on the public internet and that stolen credentials are the leading cause of real breaches. This unit is the direct response to both facts. Every lesson here answers one half of the same question: proving who you are, and bounding what that proof entitles you to.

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
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="01%20-%20IAM%20Principles%20and%20Architecture.md">IAM Principles and Architecture</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Principals, policies, roles, and how an access request is actually evaluated</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">02</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="02%20-%20Authentication%20Mechanisms.md">Authentication Mechanisms</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Passwords, keys, certificates, tokens, and why workloads must not use any of them long-term</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">03</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="03%20-%20Multi-Factor%20Authentication%20(MFA).md">Multi-Factor Authentication (MFA)</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The three factor categories, which second factors resist phishing, and which do not</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">04</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="04%20-%20Identity%20Federation%20and%20Directory%20Services.md">Identity Federation and Directory Services</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One directory, many systems: SAML, OIDC, and why joiners and leavers decide security</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">05</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="05%20-%20Privileged%20Access%20Management.md">Privileged Access Management</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Standing administrator access, why it is the real problem, and how to remove it</td>
    </tr>
  </tbody>
</table>

**Style:** professional, beginner-friendly, no emojis, no em dashes; standardized Introduction heading, narrative flow, each lesson ends with a paper exercise.
