# Unit 4.1: Data Security in Cloud

**Module 4: Data Security and Compliance**

Goal: work out what data you actually hold, decide how much protection each kind deserves, stop it leaving by accident, and be able to get it back when something destroys it.

Modules 2 and 3 protected the routes to the data: identity, encryption, and the network. This unit is about the data itself, and it begins where every honest data security programme begins, which is with the discovery that nobody in the organisation can list what is stored, where, or why. Every control here depends on that inventory, which is why classification comes first, and why backup, the control that saves you once all the others have failed, appears in the middle rather than as an afterthought at the end.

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
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="01%20-%20Data%20Classification%20and%20Labeling.md">Data Classification and Labeling</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How to decide what deserves protection, and why over-classifying destroys the scheme</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">02</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="02%20-%20Data%20Loss%20Prevention%20(DLP).md">Data Loss Prevention (DLP)</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Finding sensitive data, watching the exits, and living with false positives</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">03</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="03%20-%20Data%20Backup%20and%20Recovery.md">Data Backup and Recovery</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">RPO and RTO, immutability against ransomware, and why an untested backup is a rumour</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">04</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="04%20-%20Database%20Security.md">Database Security</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Managed database exposure, injection, least privilege in SQL, and non-production copies</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">05</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><a href="05%20-%20Secure%20Data%20Storage%20and%20Archiving.md">Secure Data Storage and Archiving</a></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Object storage exposure, lifecycle tiers, retention locks, and deleting data on purpose</td>
    </tr>
  </tbody>
</table>

**Style:** professional, beginner-friendly, no emojis, no em dashes; standardized Introduction heading, narrative flow, each lesson ends with a paper exercise.
