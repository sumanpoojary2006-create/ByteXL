## Introduction

Vikram's team of five is building a resale marketplace for used textbooks, and their planning board has forty-two cards on it. He reads three of them aloud in the Monday meeting.

"Build the search API." "Database schema for listings." "Frontend for filters."

Three cards, and between them they describe about a week of work that a student would experience as one thing: typing a book name and seeing what is available near her campus. But the board cannot express that. It is organised by the parts of the codebase, so it can tell you that the API is done and the frontend is not, which means the honest status of the feature is that a student can do nothing at all. The team has been busy for four days and has shipped zero value, and nobody in the room can say that out loud because no card corresponds to a thing a person can do.

Then someone asks who wanted the filters, and what for. Nobody knows. It was on the list. The card records what to build, and has lost every trace of why, which means when the deadline squeezes and something has to be cut, there is no basis on which to cut it.

**Definition:** A `user story` is a short description of a feature told from the perspective of the person who wants it, in the form "As a `<role>`, I want `<capability>`, so that `<benefit>`", written not as a specification but as a promise to have a conversation about the detail before building.

![Vikram's team completes API, schema, and interface tasks while the student still receives no usable search value](images/05_intro_vikram_zero_user_value.png)

## The Shape, and Why Each Part Earns Its Place

The template looks trivial and each of its three clauses is doing specific work.

> **As a** student selling last semester's textbooks, **I want** to list a book by scanning its barcode, **so that** I can put it up for sale in under a minute instead of typing the details.

The **role** clause forces you to name a specific person. It is the guard against building for an imagined average user. Note that "As a user" is almost always a sign the story has not been thought about, since practically every system has at least three distinct roles with conflicting needs, and a story addressed to all of them is addressed to none.

The **capability** clause states what the person can do afterwards, in their language rather than yours. Not "implement barcode scanning module" but "list a book by scanning its barcode". The difference is that the second one can be demonstrated to the person who asked.

The **benefit** clause is the one teams drop first and should protect hardest. It carries the *why*, and the why is what lets you make good decisions later. When the barcode library turns out to cost three days, the benefit clause tells you the real goal was listing speed, and a form that autofills from an ISBN typed by hand might buy most of the value for a fraction of the effort. A story without a benefit clause cannot be negotiated, only built or dropped.

## A Card Is a Placeholder, Not a Specification

The most misunderstood thing about user stories is that they are deliberately incomplete. This is not sloppiness, it is the design.

Ron Jeffries described a story as three parts, and the framing has survived because it is exactly right:

- **Card.** The short written sentence. Short on purpose, because it must fit on a card, and because anything longer invites the illusion that the writing has replaced the talking.
- **Conversation.** The discussion between the developer, the person who wanted it, and the tester, held close to the time of building, in which the detail is worked out. This is where the requirement actually lives.
- **Confirmation.** The acceptance criteria agreed in that conversation, written down, which decide whether the story is done.

Compare that with the fourteen-page document from the use case lesson. That document attempted to transmit understanding in writing, once, months in advance, and failed because writing is a lossy channel and requirements decay. A story accepts the lossiness and schedules the conversation instead. Teams new to stories usually make the same error in the same direction: they write longer and longer cards, trying to make the card complete, and end up with a worse specification document that also lacks the structure of a real one.

## Acceptance Criteria Do the Precision Work

If the card is deliberately vague, precision has to live somewhere, and it lives in acceptance criteria. The most useful form is Given-When-Then, which names the starting state, the action, and the observable outcome.

For Vikram's barcode story:

- **Given** a seller is signed in and viewing the new listing screen, **when** she scans a barcode that matches a book in the catalogue, **then** the title, author, and edition are filled in automatically and only condition and price remain empty.
- **Given** a scanned barcode matches no catalogue entry, **when** the scan completes, **then** she is offered the manual entry form with the ISBN already filled.
- **Given** the device camera permission has been denied, **when** she opens the listing screen, **then** the manual form is shown with an explanation, and the app does not prompt repeatedly.

The second and third criteria are the ones that matter. Anyone can specify the success path. The unmatched barcode and the denied camera permission are where real users live, and writing them before building is what stops them being discovered by a frustrated seller.

Acceptance criteria also give you the only honest definition of "done". A story is done when every criterion passes, which is a fact rather than an opinion, and it ends the conversation where a developer says something is done and a tester says it is not.

## INVEST: The Test of a Good Story

Bill Wake's INVEST acronym is the standard checklist, and it is worth knowing because each letter catches a different real failure.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Letter</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it demands</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The failure it catches</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Independent</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can be built in any order</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Chains where nothing ships until all five are done</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Negotiable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The how is open until the conversation</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Cards that dictate implementation and forbid a cheaper answer</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Valuable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Someone outside the team is better off</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"Build the search API", which helps no user by itself</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Estimable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The team can size it</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hidden unknowns that need a spike first</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Small</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Fits comfortably in one iteration</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Epics disguised as stories, carried over for weeks</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Testable</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Has criteria that pass or fail</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">"Make the app feel modern"</td>
    </tr>
  </tbody>
</table>

Vikram's three cards fail Valuable immediately, and that single letter explains his whole Monday. His board was sliced **horizontally**, by technical layer, so every card delivered a layer and no card delivered an outcome.

## Slicing Vertically Is the Whole Skill

The one habit that separates teams who benefit from stories and teams who merely reformat their task list is **vertical slicing**: every story cuts through all the layers, delivering a thin but complete path from screen to database.

Vikram's week, resliced:

- As a buyer, I want to search listings by book title, so that I can find the book I need. (One search box, exact title match, one result list. Touches the frontend, the API, and the database, and a real person can use it.)
- As a buyer, I want to restrict results to my campus, so that I can collect the book by hand.
- As a buyer, I want to sort results by price, so that I can find the cheapest copy.

Three stories, each shippable on its own, each usable if the other two are abandoned. If the deadline arrives after story one, students can search, which is worth something. If the deadline arrives in the middle of the old horizontal plan, students have nothing.

When a story is too large, the useful splitting axes are workflow steps, business rules, data variations, effort of interface, and deferring the hard cases. "Search listings" splits into exact title match, then fuzzy match, then filters. It should not split into "the database part" and "the API part", which is the instinct almost every new team has to unlearn.

![Vikram compares incomplete horizontal technical layers with vertical slices that deliver usable textbook-search value](images/05_concept_vertical_story_slices.png)

## Stories and Use Cases Are Not Rivals

Students often ask which of the two, the use case diagram from the previous lesson or the user story, is correct. Both, for different jobs.

A use case diagram answers the scope question: here is everything the system offers and everyone who can reach it, on one page, for an approver. A user story answers the delivery question: here is the next small valuable increment, for a team about to build. Use cases are broad and stable, stories are narrow and disposable. A single use case such as "book a service appointment" typically becomes six or eight stories over three months, and the diagram stays true while the stories are written, built, and thrown away. Mature teams draw the map once and then work in stories, which is why you rarely see a use case diagram on a modern board and frequently see one on the wall behind it.

## Your Turn

Take Vikram's three cards, "build the search API", "database schema for listings", "frontend for filters", and reslice that week vertically.

Write four user stories in the full three-clause form, each of which a real student could use on its own if the other three were cancelled. Then run every one of the four through INVEST, letter by letter, and be honest: at least one of your four will fail Small or Independent on the first attempt, and fixing it is the exercise.

Then take just one story and write three acceptance criteria in Given-When-Then form, with a rule: only one of them may describe the success path. Spend your effort on the other two. Ask what happens when the search finds nothing, when the network drops halfway, when the seller has listed the same book twice, when the input is a single letter. Those criteria are where a story stops being a slogan and starts being a requirement, and the next lesson zooms all the way out to draw the one diagram that shows what sits outside your system entirely.
