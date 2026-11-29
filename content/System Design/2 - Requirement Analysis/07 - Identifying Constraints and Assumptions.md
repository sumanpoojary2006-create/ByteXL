## Introduction

Ishan builds a stock management app for an agricultural cooperative that runs eleven godowns across rural Maharashtra. He does the requirements work properly. He interviews the godown keepers, writes user stories, draws a context diagram, and gets everything signed off.

The app is a live web application. Every scan of an incoming sack of grain goes straight to the server, so that the head office always sees current stock. It is a clean design, and the reasoning behind it is sound.

It is also unusable at four of the eleven godowns, because they are corrugated steel structures with mobile signal only near the doorway, and the godown keeper's job happens forty feet inside. He cannot stand at the door and count sacks at the same time. At two more godowns power cuts take the local router down for hours in the afternoon.

Ishan never wrote down "the godown has a working internet connection while stock is being counted". He never wrote it down because he never noticed himself believing it. It was not a decision he made and lost track of, it was the invisible floor he was standing on, and it was made of his own experience of buildings with reliable wifi. The rewrite is not a feature. It is a different architecture, offline-first with local storage and later synchronisation, and it touches every screen.

**Definition:** A `constraint` is a limitation imposed on the design from outside that you are not free to change, while an `assumption` is something you believe to be true and have not verified, on which your design nevertheless depends.

![Ishan's always-online stock app loses signal inside a grain godown before an offline-first design restores the workflow](images/07_intro_ishan_offline_assumption.png)

## Constraints Restrict You, Assumptions Endanger You

The two are frequently taught together and they behave completely differently, so the distinction is worth holding sharply.

A constraint is known. Somebody stated it: the software must run on the cooperative's existing Windows machines, the budget is four lakh rupees, the launch must precede the harvest season, the data must remain on servers inside India. Constraints reduce your options, which is uncomfortable but manageable, because you can see them. Design within a constraint is ordinary engineering.

An assumption is unknown, and worse, it is usually unknown to you specifically. It is the belief that fills a gap nobody thought to ask about. Assumptions do not reduce your options, they silently commit you to one. And they fail late, because an assumption that is wrong produces a system that works perfectly everywhere you test it and breaks where you never looked.

The asymmetry that follows is the practical lesson: **a constraint costs you at design time, an assumption costs you after launch.** Ishan's constraints, Windows machines and a fixed budget, shaped his work and caused no crisis. His single unexamined assumption cost him the architecture.

![Ishan classifies requirements, known constraints, and unverified assumptions and verifies assumptions before launch](images/07_concept_constraint_assumption_guide.png)

## The Kinds of Constraint Worth Hunting For

Constraints hide in categories, and walking the categories deliberately is how you find the ones nobody volunteered.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Kind</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where it comes from</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example in the cooperative</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Technical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Existing systems and platforms you must fit</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Must export to the accountant's Tally software</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Business</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Budget, staffing, commercial agreements</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Four lakh rupees total, one developer</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Regulatory</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Law, standards, audit obligations</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Stock registers retained seven years, tamper evident</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Organisational</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Skills, processes, politics</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nobody on staff can maintain a Linux server</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Temporal</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deadlines fixed by the outside world</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Live before the October harvest intake</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Environmental</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where and how the system is physically used</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Steel godowns, intermittent power, gloved hands</td>
    </tr>
  </tbody>
</table>

The last row is the one students never think of and the one that ended Ishan's first design. Environmental constraints, where the software is used, on what device, by whom, in what light, with what connectivity, with what interruptions, are systematically underweighted by developers, for the straightforward reason that we design in offices and users work everywhere else.

A note on how to treat a constraint once found. Constraints are not always as fixed as they are stated. "It must run on our existing Windows machines" might be genuinely immovable, or it might dissolve when someone learns the alternative costs three weeks less. The right move is to record the constraint, record who imposed it, and record what it would take to relax it. A constraint whose owner and price are known is negotiable; an anonymous one is permanent by default.

## Why Assumptions Are Invisible

Ishan is not careless, and it is worth understanding the mechanism that fooled him, because the same mechanism is waiting for you.

An assumption is invisible when it is a generalisation from your own life that has never been contradicted. Every building you have worked in had reliable connectivity, so "connectivity exists" is not, in your mind, a claim about the world; it is part of the definition of a workplace. The technical name for this in requirements work is the tacit knowledge problem, seen from the other side: earlier we worried about knowledge the stakeholder holds and cannot articulate, and here the problem is knowledge you hold and cannot see.

The assumptions that hurt most cluster in predictable places, and knowing the list is most of the defence:

- **Connectivity and power.** Always available? At what speed? While the work is happening or only afterwards?
- **Scale.** How many users, records, transactions per second, and what does the peak look like against the average? Assuming the peak is twice the average is a common and expensive error, since real peaks are often thirty times.
- **Data quality.** Are the identifiers unique? Are dates in one format? Does every farmer in the existing register actually have a distinct member number, or do four of them share one because of a data entry habit from 2014?
- **User behaviour.** Will the godown keeper carry a phone, keep it charged, and use it while lifting sacks?
- **Third parties.** Will the payment gateway respond within two seconds? Will it still exist in three years? Will its API stay stable?
- **The future.** Will the number of godowns stay at eleven? Systems are frequently designed for today's organisational chart and outlive it.

## Making an Assumption Visible Before It Bites

The countermeasure is embarrassingly simple and rarely done: **an assumption log**, kept alongside the requirements, with four columns.

The assumption, stated as a testable claim. Its owner, the named person who can confirm or deny it. Its validation date, or a mark saying it is still unverified. And the impact if it turns out false, expressed as what would have to change.

Ishan's fatal entry would have read: *"Godown keepers have usable mobile data inside the godown while counting stock. Owner: the godown supervisor. Status: unverified. Impact if false: the entire application must be offline-first with local storage and synchronisation, roughly three weeks of extra work."*

Written that way, the entry demands action all by itself. Nobody reads "three weeks of extra work if false, and nobody has checked" and leaves it unchecked. The whole discipline consists of writing the impact column honestly, because an assumption with a large impact and no validation is not an assumption at all, it is an unmanaged risk with a polite name.

That gives the prioritisation rule for validation effort. Rank assumptions by **impact if wrong multiplied by how unsure you are**, and go and physically verify the top two before you commit to an architecture. Verification is usually cheap and almost never done: one afternoon at one remote godown with a phone in hand would have saved Ishan's project. Interviews would not have, because if you ask "is there internet at the godown?" in a head office meeting, the honest answer from someone who visits twice a year is yes.

## Constraint, Assumption, or Requirement?

A quick test, since the three get muddled in documents and the muddle causes real arguments.

If it describes something the system must do or how well it must do it, and a stakeholder can change their mind about it, it is a **requirement**. If it describes a limitation you must design within, imposed by someone or something outside the project, it is a **constraint**. If it is a belief about the world that your design depends on and nobody has checked, it is an **assumption**.

"Stock updates must reach head office within five minutes" is a requirement, negotiable with the head office. "The system must run on Windows machines already in the godowns" is a constraint, imposed by the budget. "There is connectivity in the godown" is an assumption, and it is the one that decides whether the requirement is even achievable. Notice how the three interact: the assumption, once falsified, does not just add work, it makes a signed-off requirement impossible and forces a renegotiation. That is the ordinary sequence by which projects go wrong, and it is why this lesson closes the requirements module. Everything the next four modules teach you about architecture is a set of answers, and answers are only as good as the assumptions they were chosen under.

## Your Turn

Take any system you have built or seen built, a college project, an internship task, a club's website, and write its assumption log now, after the fact.

List at least eight assumptions the design depended on, using the six clusters above as prompts: connectivity and power, scale, data quality, user behaviour, third parties, and the future. Write each one as a claim that could be shown false, not as a vague comfort. "Users will have decent phones" is not testable. "Every user's device runs Android 10 or later and has at least 2 GB of free storage" is.

Then fill in the impact column for each, in the honest currency of what would have to change: a screen, a module, the data model, or the whole architecture. Sort your eight by that impact, and look at the top two. Ask yourself what it would have cost, in hours, to verify each of those two before building, and compare that with the cost of the change if it were wrong. The ratio is almost always absurd, a single afternoon against a month, and internalising that ratio is what turns this from a documentation exercise into a habit worth keeping for the rest of your career.
