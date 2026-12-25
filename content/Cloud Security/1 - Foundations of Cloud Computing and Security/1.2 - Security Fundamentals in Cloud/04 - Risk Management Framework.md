## Introduction

An external audit lands on Anand's desk with forty-seven findings. He is the sole security engineer at a company of ninety people that runs an online tutoring platform, and his budget for the year is fourteen lakh rupees and his own time.

He cannot fix forty-seven things. Any honest reading of the list says that fixing all of them would take eighteen months, and the auditors have graded eleven of them as high.

His first instinct is to start at the top of the list and work down. It is the wrong instinct, and the reason is visible in two of the findings sitting next to each other.

Finding 14 is that the internal wiki, which holds meeting notes and the office lunch rota, permits weak passwords. Graded high, because the password policy fails the auditor's checklist.

Finding 31 is that database backups have never been restored to verify they work. Graded medium, because a policy exists and is documented.

If Anand works down the list by grade, he will spend a week on the lunch rota and leave untested backups for the second quarter. The audit grade measures compliance with a standard. It does not measure what would actually hurt his company, and turning one into the other is the entire purpose of a **risk management framework**.

**Definition:** `Risk` is the combination of how likely a harmful event is and how much damage it would cause, evaluated for a specific organisation. A `risk management framework` is a repeatable process for identifying risks, measuring them, deciding how to treat each one, and reviewing the decision as the world changes.

![Anand ranks untested backups ahead of a highly graded lunch-rota finding by evaluating business risk](images/04_intro_anand_risk_priorities.png)

## Risk Has Four Ingredients, Not Two

The familiar shorthand is that risk equals likelihood multiplied by impact. It is a good starting point and it hides two ingredients that decide most arguments.

- **Asset.** The thing of value. Not the server, but what the server holds or does: student payment details, tutor identity documents, the class scheduling service.
- **Threat.** The actor or event that could harm it, drawn from the landscape lesson.
- **Vulnerability.** The weakness the threat would use.
- **Impact.** What it costs if it happens, in money, in regulatory penalty, in the ability to operate, and in trust.

Risk exists only when all four line up. A serious vulnerability in a component holding nothing of value carries little risk. A valuable asset with no plausible threat and no weakness carries little risk. This is why security work begins with an inventory of assets and not with a scanner, and it is why Anand's most useful half-day this month will be spent listing what his company actually holds, ranked by what its loss would cost.

Applied to the two findings, the arithmetic becomes obvious. The wiki's asset is the lunch rota, and the impact of its disclosure is close to zero. The backup's asset is every record the company owns, and the impact of discovering during a ransomware event that the backups were never valid is the end of the company. Finding 31 outranks finding 14 by a distance no audit grade expressed.

## Measuring Risk When You Cannot Measure Anything

There are two ways to put numbers on risk, and mature organisations use both for different purposes.

**Qualitative assessment** places each risk on a scale such as low, medium, high, and critical, for both likelihood and impact, and reads the result off a matrix. It is fast, it works when you have no historical data, and it is what most organisations actually do. Its weakness is that "high" means different things to different people, and two assessors can grade the same risk differently with equal sincerity. The fix is a written definition for each level, agreed in advance, such as "high impact means more than fifty lakh rupees, or a reportable data breach, or more than four hours of full outage".

**Quantitative assessment** puts money on it. The classic form uses three numbers.

- `Single loss expectancy` is the cost of the event happening once.
- `Annual rate of occurrence` is how many times a year it is expected.
- `Annualised loss expectancy` is the two multiplied together.

If a breach of the tutor identity documents would cost sixty lakh rupees in penalties, notification, and lost business, and Anand judges it likely once every ten years, the annualised expectation is six lakh rupees a year. A control costing two lakh a year that substantially reduces that likelihood is straightforwardly worth buying. A control costing nine lakh a year is not, and being able to say that in a meeting, with the arithmetic on the table, is what separates a security engineer from a person who asks for money.

The honest caveat: those numbers are estimates dressed as facts, and the rate of occurrence is often close to a guess. Their value is not precision. Their value is that they force the assumptions into the open where a colleague can disagree with a specific number rather than with a feeling.

## The Four Ways to Treat a Risk

Once a risk is understood, there are exactly four things an organisation can do about it, and one of them is routinely forgotten.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Treatment</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it means</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example at the tutoring platform</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Avoid</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stop doing the risky thing at all</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stop storing scanned identity documents once verification is complete</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mitigate</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reduce the likelihood or the impact with controls</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Encrypt the documents, restrict access, log every read</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transfer</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Move the financial consequence to someone else</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cyber insurance, or a payment provider that holds card data instead of you</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Accept</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Decide the cost of treatment exceeds the risk, and record the decision</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The weak password policy on the internal lunch rota wiki</td>
    </tr>
  </tbody>
</table>

Two of these rows are misunderstood so often that they are worth dwelling on.

**Avoidance is the most underrated treatment in security.** Anand's strongest move on the identity documents is not a better encryption scheme. It is deleting them once the tutor is verified, because data you do not hold cannot be breached, cannot be subpoenaed, cannot be mishandled by a departing employee, and does not appear in any future audit. Whenever a risk assessment produces an expensive mitigation, the question "could we simply not do this?" deserves one honest minute before the money is spent.

**Transfer moves money, never accountability.** Insurance pays for the incident. It does not restore the customers' trust and it does not satisfy a regulator, who will ask what controls you had, not what policy you bought. The most effective form of transfer is architectural rather than financial: routing card payments through a provider so the card numbers never touch your systems genuinely removes the asset, and with it the risk.

**Acceptance is a legitimate decision and it must be written down.** An accepted risk that lives only in someone's head is not accepted, it is ignored. A recorded acceptance names the risk, the reasoning, the person senior enough to own the consequence, and the date it will be reviewed. This is also what protects Anand personally: when the auditors return and ask about finding 14, the answer is a dated decision by a named executive, not a shrug.

## The Risk Register

The artefact that holds all of this is a `risk register`, and it is unglamorous and indispensable. Each row is one risk, and the columns answer the questions someone will ask six months from now.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Column</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example entry</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Risk description</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Backups have never been restore-tested, so recovery from ransomware may fail</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Asset and impact</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">All customer and scheduling data; total loss of operations</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Likelihood and impact rating</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Medium likelihood, critical impact</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Treatment and owner</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Mitigate: quarterly restore drill; owner is the head of engineering</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Residual rating and review date</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Low after first successful drill; review each quarter</td>
    </tr>
  </tbody>
</table>

The last row introduces a term that matters. `Residual risk` is what remains after the treatment is applied, and it is never zero. Controls reduce risk; they do not delete it. An organisation's `risk appetite` is the level of residual risk it has decided it is willing to live with, and it differs legitimately between a hospital and a photo-sharing app.

## The Framework as a Cycle

Formal frameworks such as the NIST Risk Management Framework and ISO 27005 differ in vocabulary and agree on the shape. Stripped to essentials, the cycle is:

1. **Categorise.** Identify the systems and the data, and classify how sensitive each is.
2. **Select controls.** Choose the controls appropriate to that classification, usually from a published catalogue rather than invented locally.
3. **Implement.** Put them in place, in the specific way your environment requires.
4. **Assess.** Verify that they work, by testing rather than by asking whether they were configured.
5. **Authorise.** A named, accountable person accepts the residual risk and permits operation.
6. **Monitor continuously.** Watch for drift, new threats, and changed systems, and feed what you find back into step one.

Step six is where cloud environments break the traditional model, and it is worth being direct about why. A framework designed for annual assessments assumes the system in December resembles the system assessed in January. In a cloud environment, resources are created and destroyed by automation, engineers deploy several times a day, and providers change service behaviour without asking. The assessment is stale within days.

The response is to make monitoring automatic rather than periodic. Policy expressed as code, evaluated continuously against the live environment, replaces a document describing what was true at the time of the audit. This is the idea behind cloud security posture management in Module 6, and it grows directly out of this weakness in the classical cycle.

![Anand explains the risk-management cycle and the avoid, mitigate, transfer, and accept treatments](images/04_concept_risk_cycle_treatments_wide.png)

## What Anand Should Actually Do

His forty-seven findings become tractable in three steps, and none of them requires new tooling.

He lists the company's assets and ranks them by what their loss would cost, which takes an afternoon. He maps each finding to the asset it endangers, which converts an auditor's checklist into his organisation's exposure. He then treats the findings in order of risk to those assets, choosing avoidance wherever the data need not exist at all, mitigation where it must, and explicit written acceptance for the remainder, each one signed by someone senior enough to own it.

The result will not match the auditor's ordering, and that is the correct outcome. He will be able to defend every deviation with a sentence about impact, which is exactly what the auditors, the board, and a regulator all want to hear. What none of them want to hear, and what an ordered checklist quietly produces, is that the lunch rota was hardened in January while the backups were first tested after the incident.

## Your Turn

Take an organisation you know from the inside: your college department, a club you help run, or an employer.

List its five most valuable information assets. Rank them by the honest question of what it would cost if each were destroyed, altered without anyone noticing, or published on the internet. Notice that the ranking usually differs depending on which of those three you ask about, which is the CIA triad reappearing inside risk assessment.

Now take the top asset and write a three-row risk register for it: one risk you would mitigate, one you would avoid by simply not holding the data, and one you would accept.

For the accepted risk, write the sentence you would put in the register, naming who accepts it and when it will be reviewed. Then read that sentence and ask whether you would be comfortable if it appeared, word for word, in a newspaper article about the incident it failed to prevent. If not, the risk is not actually acceptable, and you have just discovered the most useful test in this entire lesson.
