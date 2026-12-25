## Introduction

Nithin's team is a week from launching file sharing, and the security review consists of one question: is it secure?

The answers are reassuring and beside the point. Passwords are hashed. Traffic is encrypted. The storage bucket is private. Every one of those is true, and none of them was chosen in response to anything an attacker would actually try against *this* feature.

The team has done security work. What it has not done is ask who would want to misuse file sharing and what they would attempt, which means the defences match the attacks somebody happened to think of rather than the attacks available.

**Definition:** `Threat modelling` is a structured process for identifying assets, trust boundaries, and the threats against them, before an incident, so that controls are chosen against an attacker's options rather than a developer's imagination.

![Assets, entry points, and trust boundaries mapped before a feature ships](images/01_intro_nithin_file_sharing.png)

## Map First, Then Ask What Goes Wrong

The step that makes this systematic rather than a brainstorm is drawing the system before discussing threats.

You need three things on the page. **Assets**, meaning what an attacker would want: the files themselves, the sharing links, the user identities, the audit log. **Entry points**, meaning every place input arrives: the upload endpoint, the share endpoint, the download link, the webhook from the virus scanner. And **trust boundaries**, meaning every line where data crosses from something you do not control into something you do, or from one privilege level to another.

The system context diagram from Module 2 is very nearly this artefact already. Every arrow crossing into your boundary is an entry point, and every external box is a party whose trustworthiness you are assuming.

Once drawn, the threats become findable rather than imaginable, because you are asking a specific question at a specific line rather than a general question about the whole system.

## STRIDE Turns Imagination Into a Checklist

Unaided brainstorming reliably misses whole categories, which is what prompt frameworks exist to fix. STRIDE gives six, and walking all six at each boundary is the discipline.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Threat</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property it violates</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">In Nithin's file sharing</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Spoofing</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authentication</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Guessing or replaying a share link to act as an authorised recipient</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Tampering</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Modifying a file after upload, or altering the sharing permissions</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Repudiation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Accountability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A user denies deleting a file, and no evidence exists either way</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Information disclosure</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidentiality</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Requesting a file identifier belonging to another account</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Denial of service</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Availability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Uploading enormous files until storage or quota is exhausted</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Elevation of privilege</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Authorisation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A normal user reaching an administrative endpoint or another tenant's data</td>
    </tr>
  </tbody>
</table>

Repudiation is the one teams skip, and it is worth forcing. If a user later denies performing an action, what evidence do you have, and would it convince anyone outside the team? That question usually reveals that the audit log records what the application did rather than who asked it to.

## The Threat That Is Always There

For a feature like file sharing, one threat is present in almost every implementation and missed in most reviews: **requesting an object that belongs to someone else.**

Authentication is remembered because it is visible, and per-object authorisation is forgotten because the normal interface never generates such a request. Nobody clicking through the application ever asks for a file they do not own, so it never appears in testing.

This is Ritika's attendance app from Module 4 in different clothing, and it is the single most common serious vulnerability in web applications. The check that finds it takes ten minutes: sign in as one user, request another user's object by identifier, and see what comes back.

![STRIDE categories mapped onto entry points and privileged components](images/01_concept_stride_boundaries.png)

## Rank by Risk, and Accept Most of It

A threat model that produces forty findings and no priorities produces nothing. Rank by likelihood multiplied by impact, and be honest that most findings will not be worth fixing.

Three outcomes are legitimate for any threat. **Mitigate**, by adding a control. **Accept**, by deciding the risk is tolerable, which requires a named person and a written record. And **transfer**, through insurance or a contractual obligation on a provider.

The written record matters more than it appears. An accepted risk that was never written down is indistinguishable from an oversight after an incident, and the difference between "we considered this and accepted it" and "we never thought of it" is substantial, both for the team and for anyone assessing them afterwards.

Each threat you do mitigate needs an owner, a control, and a way to validate that the control works. A mitigation nobody tests is a belief, which is the operating-effectiveness point from the auditing world applied to design.

## When to Do It, and How Long It Takes

Threat modelling has a reputation for being heavyweight, which comes from organisations that produce forty-page documents nobody reads.

The lightweight version takes an hour, fits on a whiteboard, and answers four questions: what are we building, what can go wrong, what are we going to do about it, and did we do a good job. Run it when a feature is designed, and again when the architecture changes materially, because a model built for one design says nothing about a different one.

Two habits keep it useful. **Timebox it**, since a model that takes three weeks is done once and never repeated. And **model the design rather than the organisation chart**, because attackers do not respect team boundaries and the interesting weaknesses usually sit between two teams' components.

## Defence in Depth, and Assuming Breach

Two principles shape what you do with the threats once found, and both accept that individual controls fail.

**Defence in depth** means no single control is the whole defence. A share link that is unguessable is one layer; checking on every download that the requester is still authorised is another; logging and alerting on unusual download volume is a third. An attacker who defeats the first meets the second.

**Assume breach** goes further and asks what happens when a control has already failed. If an attacker obtains a valid session, what can they reach? If they obtain the application's database credentials, is the data encrypted with keys they also have? If they reach one tenant's data, does the same path reach every tenant's?

That second question is the one that separates a contained incident from a company-ending one, and it is answerable at design time by asking what each compromised component grants. It is also why least privilege appears in every security discussion: it bounds the damage of the failure you did not prevent.

## Security Is a Property of the Whole Path

A closing caution that generalises beyond this lesson.

Security cannot be added at the end because it is a property of every path through the system, and an attacker only needs the one you forgot. A feature with a well-secured web interface, an unauthenticated internal API used by the mobile app, and an admin tool with a shared password has the security of its weakest path, not the average of the three.

This is why the threat model works from data flows rather than from features. Features are what the product team enumerates; flows are what an attacker enumerates, and the two lists are not the same.

## Who Should Be in the Room

A threat model produced by one person reflects one person's imagination, which is the failure it exists to correct.

Three perspectives change the output materially. Someone who **knows the domain** identifies what is actually valuable and what an insider could do with it. Someone who **operates the system** knows the paths that exist in production but not in the design, such as the support tool with elevated access. And someone **adversarially minded**, who enjoys asking what happens if a field is sent twice, tends to find the cases nobody designed for.

The session works better with a drawn system in front of everyone, because arguing about a diagram is concrete and arguing about a system in the abstract is not.

## Your Turn

Take a feature you have built and draw its data flows, marking assets, entry points, and trust boundaries explicitly. Aim for one page.

Then walk STRIDE across the single most sensitive flow, writing at least one concrete threat per letter. Push yourself through repudiation, which is the one most people skip, and write down what evidence you would actually produce if a user denied an action.

Take your top three by likelihood times impact, and for each write the owner, the mitigation, and how you would validate it works.

Finally, test the authorisation one directly rather than reasoning about it. Sign in as one user and request an object belonging to another. Whatever comes back is the true state of your access control, and it takes ten minutes to find out, which is the whole argument for doing this before launch rather than after. The next lesson covers the family of flaws that finding belongs to.
