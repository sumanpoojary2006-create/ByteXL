## Introduction

Meera is the lead engineer on a city bus tracking app for a municipal transport corporation, and after four weeks of meetings she has a requirements list with eighty-one items on it and a delivery window of five months.

The list is not merely long, it is contradictory. The transport commissioner wants a public dashboard showing every bus and its delay, because the corporation is under pressure over punctuality. The drivers' union has told her, politely and firmly, that a screen displaying each driver's lateness in real time will not be accepted. The accessibility officer needs audio announcements at stops. The IT department insists the app runs on the corporation's existing on-premises servers, which cannot handle live location updates from three thousand buses. A vendor who supplies the ticketing machines wants an integration that benefits the vendor and nobody else. Meanwhile the person whose experience the entire project exists to improve, a commuter standing at a stop in the rain wondering whether the bus has already gone, has not been in a single meeting.

Meera's problem is not that she lacks requirements. It is that she has eighty-one of them, from people with unequal knowledge, unequal authority, and directly opposed interests, and no principled way to decide which twenty she will actually build.

**Definition:** `Stakeholder analysis` is the systematic identification of everyone affected by a system and the assessment of their influence and interest, and `prioritization` is the disciplined ordering of requirements so that the most valuable and riskiest work is done first when time and money run out, which they always do.

![Meera faces eighty-one conflicting bus-tracking requirements while the commuter the project should serve waits outside the meeting](images/03_intro_meera_stakeholder_conflict.png)

## A Stakeholder Is Not Just a User

The first mistake is defining stakeholders as "the people who use the app". Meera's most dangerous stakeholders never open it.

A stakeholder is anyone who affects the system or is affected by it. The categories worth walking through deliberately, because each hides a different kind of requirement:

- **End users.** The commuter, the driver, the depot controller. They hold the usability and workflow requirements, and they are the group most often represented by proxy rather than in person, which is how systems end up being convenient for managers and hostile to the people doing the work.
- **Sponsors.** Whoever holds the budget, here the transport commissioner. They own the business requirements and the definition of success. Their needs are legitimate and are not the same as the users' needs.
- **Operators.** The people who run and support the system after launch: system administrators, the support desk, the depot staff who will charge the tracking devices every night. They hold the maintainability and observability requirements, and forgetting them produces systems that work beautifully for a month.
- **Regulators and compliance bodies.** The accessibility officer, a data protection authority, a transport ministry rule about how long location history may be retained. Their requirements are non-negotiable and are usually discovered late.
- **Adjacent system owners.** The ticketing vendor, the existing scheduling software's maintainers. They hold integration constraints that can decide your architecture outright.
- **Negative stakeholders.** People who would prefer the project to fail or to be limited, such as the drivers' union in its opposition to individual performance display. Naming them is not hostility, it is realism. An unnamed opponent becomes a blocked launch.

A practical technique for finding the ones you have missed: follow the data and follow the money. Every piece of data the system holds came from someone and goes to someone. Every rupee the project spends was approved by someone and saves or costs someone else. Trace those two flows and the missing stakeholder appears within an hour.

## Sorting Stakeholders by Power and Interest

Once you have twenty stakeholders, they cannot all receive equal attention, and the standard tool for allocating it is a two-by-two grid on **power**, meaning how much authority they hold over the project, and **interest**, meaning how much the outcome affects them.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Quadrant</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">How to engage</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">In Meera's project</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>High power, high interest</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Manage closely; they approve and can stop you</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transport commissioner, drivers' union</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>High power, low interest</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Keep satisfied; do not surprise them</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">IT department, finance</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Low power, high interest</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Keep informed; they hold the real detail</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Commuters, depot controllers, drivers</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Low power, low interest</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Monitor; do not spend meetings here</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The ticketing vendor's sales team</td>
    </tr>
  </tbody>
</table>

Read the bottom-left quadrant carefully, because it is where the grid is most often misused. Low power does not mean low importance. The commuter has no authority whatsoever and is the entire reason the project exists. The grid tells you how to *manage* each group, not how much their requirements are worth. A design that satisfies only the high-power quadrant is exactly how a city ends up with an award-winning dashboard nobody at a bus stop can use.

![Meera places stakeholders on a power-interest matrix that emphasizes low power does not mean low importance](images/03_concept_power_interest_matrix_v2.png)

## When Stakeholders Want Opposite Things

Meera's commissioner and her drivers' union want incompatible features, and no amount of further elicitation will make them agree. Three moves are available, in increasing order of skill.

The weakest move is **escalation**: take it to whoever outranks both and accept the ruling. It resolves the deadlock and it burns goodwill, so it is a last resort rather than a first one.

Better is **separating the need from the proposed solution**, which is the same move from the first lesson of this module. The commissioner's actual need is evidence that punctuality is improving. The union's actual need is that no individual driver is publicly singled out. Those two are not in conflict at all. A dashboard showing delay by route and by depot, aggregated across drivers, satisfies the first without violating the second. The conflict lived entirely in the proposed solution, and the majority of stakeholder conflicts do.

Best is **making the trade-off explicit and putting the decision where it belongs.** When a genuine conflict remains, do not resolve it quietly in code. Write both options down with their consequences, name the pillar each one sacrifices, and hand it to the sponsor as a decision with your recommendation attached. Engineers frequently absorb these decisions themselves out of a desire to be helpful, and it is a mistake: you take on a political risk you cannot carry, and the stakeholder who lost never agreed to the loss.

## Prioritization: MoSCoW and Its Honest Version

With eighty-one requirements and five months, prioritization is not optional, and the most widely used scheme is **MoSCoW**.

- **Must have.** The system is not usable or lawful without it. Live bus position, stop search, and the accessibility officer's audio announcements, since the last of those is a legal requirement rather than a preference.
- **Should have.** Important and painful to omit, but the system delivers value without it. Delay predictions, saved favourite routes.
- **Could have.** Desirable if time allows. Route maps in the depot's brand colours, a dark theme.
- **Won't have this time.** Explicitly out of scope for this release, and recorded rather than forgotten. The ticketing vendor's integration.

MoSCoW fails in one predictable way, and knowing the failure is what makes the tool useful. Left alone, every stakeholder marks their own items as Must, and you end up with seventy Musts and a list that has been relabelled rather than prioritised. Two disciplines prevent it. First, **cap the Musts by capacity**: agree in advance that Musts may consume no more than about sixty percent of the available time, which forces genuine choices and leaves room for the work nobody predicted. Second, **make each Must justify itself with a consequence**: the owner must state, in one sentence, what specifically happens on launch day if it is absent. "The launch is illegal" is a Must. "The commissioner will be disappointed" is a Should, and saying so out loud is most of the work.

## Two Sharper Tools Worth Knowing

MoSCoW sorts by necessity. Two other lenses sort by things necessity misses.

The **Kano model** observes that features affect satisfaction in different shapes. *Basic* features cause fury when absent and no delight when present: the bus positions being accurate. *Performance* features scale linearly: the more accurate the arrival estimate, the happier the commuter. *Delight* features are unexpected and disproportionately valued: telling a commuter which door of the bus is less crowded. The practical lesson is that spending on delight features while a basic one is unmet is always a losing trade, and that today's delight becomes tomorrow's basic, which is why products must keep moving.

**Value against risk** is the lens I would put above both, and it is the one this course keeps returning to. For each requirement, ask two questions: how much value does it deliver, and how much do we not yet know about it? Then build the high-value, high-uncertainty items *first*, not last. This feels wrong to most beginners, who prefer to start with what they understand. But an uncertain requirement is a requirement that might overturn your architecture, and you want that discovery in month one when it costs a redesign on paper, not in month four when it costs a rewrite. Meera's riskiest item is whether the corporation's on-premises servers can absorb three thousand buses reporting position every ten seconds. If the answer is no, everything else on the list is built on sand, so that question gets answered in week one with a load test, not in month four with an outage.

## Your Turn

Take a system your own college or workplace runs, an examination portal, a hostel mess management system, a library, and build a one-page stakeholder and priority map for it.

First, list at least eight stakeholders, and force yourself to include at least one operator who maintains it, one regulator or policy owner, and one negative stakeholder who would prefer it not to exist or to be limited. Place each on the power and interest grid, and write beside each the one requirement only that person could have told you.

Then list ten requirements and sort them into MoSCoW, obeying the two disciplines: no more than four Musts, and each Must accompanied by a one-sentence statement of what breaks on launch day without it. Finally, score each of the ten for uncertainty on a scale of one to three, and mark the one item that is both high value and highest uncertainty. That item is what you would build or prototype in week one. If your answer to that last question is a requirement you already understand completely, you have picked comfort over information, and the next three lessons give you the notations, use cases, user stories, and context diagrams, for pinning down the ones you do not yet understand.
