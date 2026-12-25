## Introduction

Farhan is six months into building a telemedicine app for a chain of clinics, and the feature list is finished. Patients book a slot, upload reports, join a video consultation, receive a prescription, pay. Every item works. The clinic chain signs off on the demo.

The pilot runs in one clinic in Nagpur, and the app is quietly abandoned inside three weeks.

The reasons, gathered afterwards, are these. The video call drops on the 4G connections most patients actually use, because it was built and tested on office broadband. Prescriptions are stored in a way that a visiting auditor rules non-compliant, since Indian medical records carry retention and access rules Farhan had never read. Doctors will not use it during clinic hours because loading a patient's history takes nine seconds and they have seven minutes per patient. And a receptionist discovers she can open any patient's uploaded reports by editing the number in the address bar.

Every feature on the list worked. Not one item on the list said anything about how fast, how private, how legal, or how reliable any of it had to be. Farhan had written down what the system does, and stopped there, which is roughly half of the description a system needs before anyone can build it responsibly.

**Definition:** `Functional requirements` state what a system must do, the behaviour it exhibits for given inputs, while `non-functional requirements` state how well it must do it, the qualities such as performance, security, availability, and compliance that constrain every behaviour at once.

![Farhan's telemedicine app completes every feature but its clinic pilot fails on connectivity, speed, compliance, and privacy](images/02_intro_farhan_telemedicine_pilot.png)

## The First Cut: What It Does Versus How Well

A functional requirement is a behaviour. It has an actor, an action, and an outcome, and you can point at a moment where it either happened or did not.

- A patient can book an appointment for an available slot.
- A doctor can issue a digital prescription at the end of a consultation.
- The system sends a reminder to the patient two hours before the appointment.

A non-functional requirement is a property that holds across behaviours. It rarely has a single moment you can point at, which is exactly why it gets left out.

- The appointment page loads in under two seconds at p95 on a 4G connection.
- Prescription records are retained for three years and readable only by the issuing doctor, the patient, and an authorised auditor.
- The system is available 99.9 percent of the time between 8 a.m. and 10 p.m.

Notice the asymmetry that runs through this lesson. Each of Farhan's functional requirements affects one part of the code. Each of the non-functional ones affects the whole design: where data is stored, how sessions are authenticated, how many servers exist, which video protocol is chosen. **Functional requirements decide what you build. Non-functional requirements decide what you build it out of.** This is why non-functional requirements are often called the architectural drivers, and why discovering one late is so much more expensive than discovering a feature late.

Adding a "cancel appointment" button to a finished app is a day. Adding "must work on an intermittent 4G link" to a finished app can mean replacing the video layer, adding offline queueing, and rewriting every screen that assumed a live connection.

## The Three Levels Requirements Live At

The second useful cut is not what a requirement says, but who it belongs to. The same need appears at three levels of abstraction, and confusing them causes an argument that cannot be settled because the two sides are not talking about the same object.

**Business requirements** state why the organisation is spending money. "Reduce the number of patients who do not attend booked appointments by a quarter." They are owned by whoever holds the budget, they contain no technology, and they are the only place the project's success is truly defined.

**User requirements** state what a particular person needs to accomplish. "A patient who cannot attend can release their slot from their phone in under a minute." They are owned by the users, and they are the natural home of user stories and use cases.

**System requirements** state precisely what the software must do or exhibit. "On cancellation, the slot returns to the available pool within five seconds and the waitlisted patient is notified." They are owned by the engineering team and are what the code is tested against.

The value of holding these apart is that it lets you challenge work honestly. If a proposed system requirement cannot be traced up to a user requirement, and that to a business requirement, you are building something nobody asked for. And when a business requirement changes, tracing downward tells you exactly which system requirements are now suspect.

![Farhan traces business needs through user needs to testable system requirements while comparing what a system does with how well it performs](images/02_concept_requirement_levels.png)

## The Categories of Non-Functional Requirement Worth Knowing

Non-functional requirements are conventionally grouped, and the grouping is a checklist that catches the ones Farhan missed. Walk it deliberately for every system you design.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Category</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The question it forces</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">A stated example</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Performance</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How long may a user wait?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Patient history loads in under 2 s at p95</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Scalability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What load must it absorb?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">600 concurrent consultations at 9 a.m. peak</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Availability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">When must it be reachable?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">99.9% during clinic hours, 99% overnight</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Security</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Who may see or do what?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A report is readable only by its owner and issuing doctor</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Usability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How quickly can someone succeed?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A first-time patient books a slot in under 3 minutes unaided</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Compliance</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What does the law require?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Prescriptions retained 3 years with an access audit log</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Maintainability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How fast can it be changed or fixed?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A production fix reaches users within 4 hours</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Portability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Where must it run?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Android 9 and above, 4G, screens from 5 inches</td>
    </tr>
  </tbody>
</table>

Two neighbours of this list deserve separate names. **Domain requirements** come from the field the system operates in rather than from any stakeholder's preference: a prescription must carry the doctor's registration number because medicine works that way, and no amount of negotiation changes it. **Constraints** are decisions already made that limit your freedom, such as an existing hospital information system you must integrate with, and they are the subject of the last lesson in this module.

## Making a Non-Functional Requirement Testable

The reason non-functional requirements get written badly is that the honest version is uncomfortable. "The system must be secure" commits nobody to anything and can never be shown to have failed, which is precisely its appeal in a meeting.

The fix is a small, disciplined shape borrowed from architecture practice. State the **source** of a stimulus, the **stimulus** itself, the **conditions** under which it arrives, the **response** required, and the **measure** that decides pass or fail.

Applied to Farhan's worst failure:

> **Source:** an authenticated receptionist. **Stimulus:** requests a report belonging to a patient not assigned to her clinic, by changing the identifier in the URL. **Conditions:** normal operation. **Response:** the request is refused and recorded. **Measure:** 100 percent of such attempts return a refusal and appear in the access audit log within 10 seconds.

That is now a sentence a test can be written against, a penetration tester can attack, and a compliance auditor can accept. Compare it with "the system must be secure" and you can see the entire discipline in one line. The same shape converts "should be fast" into a source, a load, a percentile, and a number.

A practical warning about numbers. Every non-functional requirement should carry one, but do not invent it alone. Ask the stakeholder what they would do if the number were worse, and keep worsening it until they object. The point at which the doctor says "at nine seconds I stop using it" is your real requirement, and it is far more defensible than a two-second target somebody picked because it sounded professional.

![Farhan turns a vague security requirement into a testable quality scenario with a source, stimulus, operating conditions, required response, and measurable result](images/02_concept_testable_quality_scenario.png)

## Why Non-Functional Requirements Get Discovered Last

It is worth understanding the mechanism, because the mechanism is what you have to fight.

Functional requirements are easy to elicit because they are what people describe when asked what they want. Non-functional ones are the assumed background of everyone's experience. Nobody says "I want the page to load quickly" for the same reason nobody says "I want the app to be in a language I can read". It is not a requirement in their minds, it is a precondition for the thing counting as software at all.

They are also invisible in a demo. Farhan's demo ran on one laptop, on office broadband, with two test patients and no auditor in the room. Every condition that later killed the product was absent from the conditions under which it was approved. A demo tests functional requirements almost exclusively, which is why sign-off on a demo is not sign-off on a system.

The countermeasure is to make the conditions explicit in the requirement itself, then to test under those conditions rather than under convenient ones. If the requirement says 4G, the pilot runs on 4G. If it says six hundred concurrent consultations, someone generates six hundred. A number in a document that nobody has ever measured is not a requirement, it is a hope with a decimal point.

## Your Turn

Take a system you know well, a college attendance portal, a food delivery app, a bus ticket booking site, and write ten requirements for one single feature of it. Say, "a student marks attendance" or "a user cancels an order".

Write five of them as functional requirements, each with an actor, an action, and an observable outcome. Then write five as non-functional requirements, taking one each from performance, security, availability, usability, and compliance, and give every one of the five a number and the condition under which the number must hold.

Now apply the test that matters. For each of your ten, ask what would have to change if the requirement were discovered six months after launch rather than today. You will find the functional five mostly cost a screen or an endpoint, while at least one of the non-functional five costs a change to how data is stored or how the system is deployed. That asymmetry is the whole reason this lesson exists, and the next one asks the natural follow-up question: when two stakeholders want incompatible things, whose number wins?
