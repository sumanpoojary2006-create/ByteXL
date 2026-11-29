## Introduction

A proposal reaches Bhavna's team: cache the product catalogue aggressively and cut page latency from four hundred milliseconds to forty.

It is presented as an improvement, and on the numbers given it is one. It is only when somebody asks what happens during a flash sale that the other half appears. A cached stock level of "3 remaining" served for thirty seconds after the last unit sold means the company accepts orders it cannot fulfil, and the recovery from that is refunds, apologies, and a support queue.

Neither position is wrong. The proposal is a purchase, and nobody has said what it costs.

This is the last lesson of the course because it is the skill the other fifty-two are in service of. Every module has been a catalogue of options with prices attached, and the engineering is in reading the price.

**Definition:** `Trade-off analysis` is the disciplined comparison of options against prioritised quality attributes, constraints, and risks, so that a decision records what was given up as well as what was gained.

![Latency bought with caching, paid for in staleness and recovery complexity](images/06_intro_caching_tradeoff.png)

## Nothing Maximises Everything

The seven pillars from Module 1 conflict in specific, predictable ways, and this course has been demonstrating them one at a time.

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Trade</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Where it appeared</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What the purchase costs</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Availability against consistency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Replication, caching, eventual consistency</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Serve immediately, or serve the latest, but under partition not both</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Performance against cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Caching, replicas, multi-region</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Almost any latency problem is solvable with money</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scalability against maintainability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Microservices, sharding</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Elasticity bought with debugging across boundaries</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Security against usability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">MFA, re-authentication, least privilege</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Milliseconds and user patience</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Flexibility against simplicity</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Design patterns, extension points</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Indirection paid by every future reader</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reliability against speed of delivery</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Testing, staged rollout, review</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Confidence bought with lead time</td>
    </tr>
  </tbody>
</table>

The recurring failure in design discussions is that only the left-hand gain gets stated. A proposal naming its benefit and not its cost is not yet a proposal, and the most useful thing a reviewer can do is ask for the missing half.

## Make the Scenario Measurable First

Most trade-off arguments are unresolvable because the requirement is stated as an adjective.

"The site should be fast" cannot be traded against anything. "During a sale, the product page responds in under 200 milliseconds at p95, with stock accurate to within five seconds" can, because both halves are numbers and either can be relaxed deliberately.

This is the testable-requirement discipline from Module 2, and it is what converts an argument about preferences into a decision about numbers. Once the scenario is measurable, the caching proposal resolves itself: cache the product description for an hour because it is stable, and read stock live during sales because five seconds of staleness costs a fulfilment failure.

Notice what happened there. **The trade-off was never one decision about caching; it was two decisions about two fields.** Most apparently irreconcilable trade-offs dissolve when the scope is made specific enough, and the ones that survive that test are the genuinely hard ones worth spending time on.

![Options scored against prioritised quality attributes with evidence for each](images/06_concept_option_scoring.png)

## The Method

1. **Write the scenario in measurable terms**, with numbers on both the thing you want and the thing you are willing to give up.
2. **Rank the quality attributes for this decision** and force a top three. A list where everything matters decides nothing, and the ranking is where most of the disagreement surfaces productively.
3. **Name at least two options**, including the boring one. A decision with a single option is not a decision, and the boring option wins more often than it is argued for.
4. **State each option's gain and cost in the same sentence**, in the units of your ranked attributes.
5. **Identify the assumption each option depends on**, and test the riskiest one before committing.
6. **Record it**, using the decision record format from Module 4, including the trigger that would cause a revisit.

Step five is the one that separates analysis from advocacy. Every option rests on a belief, and a day of measurement usually costs less than a week of meetings about which belief is correct.

## Evidence Beats Argument, and Is Usually Cheaper

For most trade-offs in this course, evidence is available within a day.

A load test settles whether the database can take the traffic. A restore drill settles whether the recovery time objective is real. A deliberate dependency failure settles whether the timeout and fallback work. Running one query with `EXPLAIN` settles whether the joins or a missing index are responsible. Checking one endpoint with another user's identifier settles whether access control holds.

Each of those has appeared as a Your Turn exercise, and each replaces an opinion with a fact for a few hours of effort. The habit worth carrying out of this course is reaching for the cheap experiment before the long discussion, because the discussion cannot converge on a question only measurement can answer.

## Record the Decision, Including Its Expiry

A decision without its context is folklore within a year, and folklore cannot be revisited because nobody remembers what it was for.

The record needs four things: the **context** in numbers, the **decision**, the **consequences** including what you gave up, and the **trigger** that would make you reconsider. That last line is what stops an architecture chosen for six engineers being defended at sixty, and it converts a permanent-feeling decision into one with a condition attached.

The habit also changes how disagreements end. A colleague who lost the argument can accept a decision whose trigger they can watch for, which is very different from accepting that they were wrong.

## What Does Not Change

A closing thought, since the specifics in this course will date.

The technologies will be replaced. The frameworks, the cloud services, the databases, and several of the architectural fashions will look different in five years, and some of the numbers here will be wrong by then.

What does not date is the reasoning. Requirements are discovered rather than given. Coupling is placed rather than removed. Defaults decide outcomes at scale. Idempotency is what makes an unreliable network survivable. Reversibility should govern how much analysis a decision deserves. Evidence beats argument, and it is usually cheap. And every choice is a purchase whose price should be written down where the next person can read it.

An engineer holding those can evaluate a technology that does not yet exist. One who memorised this year's architecture diagrams cannot, and the difference between the two is what this course has been for.

## Common Ways the Analysis Goes Wrong

Four failures account for most bad architectural decisions, and each is recognisable while it is happening.

**Comparing on one dimension.** Latency improves, so the proposal wins, and the staleness cost is discovered by a customer. The defence is the ranked attribute list, because a candidate that damages your top-ranked attribute is finished regardless of what it improves.

**Deciding without evidence where evidence is cheap.** A load test takes a day and settles arguments that otherwise consume weeks.

**Treating a decision as permanent.** Conditions change, and a decision without a revisit trigger gets defended long after the facts that justified it have gone.

**Optimising for the wrong actor.** A design that is elegant for its authors and unoperable by the team who will carry the pager has optimised for the wrong six months. The Module 4 question, what can this team actually run at 3 a.m., belongs in every one of these analyses.

## Deciding Under Genuine Uncertainty

Sometimes the evidence is not available in a day, and the decision cannot wait. Three moves help.

**Prefer the reversible option.** When two candidates are close and one is far cheaper to undo, that difference outweighs a modest advantage on the merits, which is the reversibility principle from the first lesson of the course.

**Decide the smallest thing that unblocks progress.** Frequently a whole architecture does not need choosing; one interface does, and the rest can wait until the domain is better understood.

**Set an explicit review date.** A decision recorded as provisional, with a date to revisit and the information you expect to have by then, is honest and is far better than either stalling or pretending to certainty.

The worst outcome is not a wrong decision. It is an undocumented one, because a wrong decision with its reasoning recorded can be corrected by whoever notices the trigger, and an undocumented one becomes a constraint nobody remembers choosing.

## Your Turn

Take a real proposal you have heard recently, or Bhavna's caching one, and write it out as a purchase: what it buys in numbers, and what it spends in numbers.

Rank the quality attributes for that decision and force a top three. If you cannot rank them, that is the finding, and it means the requirements work from Module 2 is unfinished rather than that the trade-off is hard.

Then find the assumption the proposal rests on that nobody has verified, and design the smallest experiment that would confirm or refute it. Give it a time budget of one day. Almost every trade-off in this course has such an experiment available, and finding it is the skill worth practising.

Finally, write the decision record, including the trigger that would cause a revisit, and show it to someone who disagreed with you. If they can accept the decision because they can watch for the trigger, you have done this well. That single artefact, a decision with its context, its cost, and its expiry condition, is the most portable thing you can take from this course into whatever you build next.
