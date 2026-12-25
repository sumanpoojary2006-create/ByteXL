## Introduction

Lakshmi receives two complaints about the order database in the same week, and they pull in opposite directions.

The support lead says customer addresses are stored in several places and have drifted apart, so nobody can say which one is correct. The analytics lead says the monthly report is slow because it joins seven tables, and asks whether the data could be flattened.

Removing the repetition means more tables and more joins, which makes the report slower. Making the report faster means keeping copies, which is what caused the first complaint.

Neither complaint is wrong, and the resolution is not a compromise between them. It is noticing that one of the "duplicated" addresses is not duplication at all.

**Definition:** `Normalisation` structures data so that each fact is stored once, in the place determined by what it depends on. `Denormalisation` deliberately reintroduces redundancy to make a specific read cheaper.

![Repeated addresses on one side, a slow multi-join report on the other](images/05_intro_lakshmi_two_complaints.png)

## What the Normal Forms Actually Remove

The three forms most people need are easier to remember by what they eliminate than by their definitions.

**First normal form** removes repeating groups: no `phone1`, `phone2`, `phone3` columns, and no comma-separated list in a single field. Each fact gets its own row.

**Second normal form** removes partial dependency on part of a composite key. If a table is keyed on order and product, the product's name depends on the product alone, so it belongs in a product table.

**Third normal form** removes dependency on non-key attributes. If a table holds a pincode and a city, and the city is determined by the pincode rather than by the row's key, the city does not belong there.

Stated less formally and more usefully: **each fact should live in the place determined by what it actually depends on.** A customer's current address depends on the customer, so it belongs with the customer. Copying it into every order creates the possibility that the copies disagree, which is exactly the support lead's complaint.

There is one important exception, and it is the heart of this lesson.

## A Snapshot Is Not a Duplicate

The order's delivery address looks like a copy of the customer's address, and it is a different fact that happens to have the same value on the day the order is placed.

The customer's address answers "where does this person live now". The order's delivery address answers "where was this order actually sent". When the customer moves, the first must change and the second must not, because the second is a historical record.

Reading the code below: Asha places an order, moves, then places another. The final query shows both orders beside her current address.

```sql
CREATE TABLE customer (
  id      INTEGER PRIMARY KEY,
  name    TEXT NOT NULL,
  address TEXT NOT NULL            -- current address: one authoritative copy
);

CREATE TABLE "order" (
  id               INTEGER PRIMARY KEY,
  customer_id      INTEGER NOT NULL REFERENCES customer(id),
  placed           TEXT NOT NULL,
  delivery_address TEXT NOT NULL   -- snapshot: where THIS order actually went
);

INSERT INTO customer VALUES (1, 'Asha', '12 MG Road, Nagpur 440001');
INSERT INTO "order" VALUES (100, 1, '2026-02-14', '12 MG Road, Nagpur 440001');

-- Asha moves. The current address changes; the shipped order must not.
UPDATE customer SET address = '9 Residency Rd, Bengaluru 560025' WHERE id = 1;
INSERT INTO "order" VALUES (101, 1, '2026-08-03', '9 Residency Rd, Bengaluru 560025');

SELECT o.id AS order_id, o.placed, o.delivery_address AS shipped_to, c.address AS current_address
FROM "order" o JOIN customer c ON c.id = o.customer_id
ORDER BY o.id;
```

```
order_id  placed      shipped_to                        current_address                 
--------  ----------  --------------------------------  --------------------------------
100       2026-02-14  12 MG Road, Nagpur 440001         9 Residency Rd, Bengaluru 560025
101       2026-08-03  9 Residency Rd, Bengaluru 560025  9 Residency Rd, Bengaluru 560025
```

Order 100 still shows Nagpur. That is correct, and it is what a normalised design produces, not a violation of one.

Had the order referenced the customer's address by foreign key instead, moving house would silently rewrite the shipping record of every past order, which is the kind of error that surfaces in a dispute and cannot be reconstructed.

**A value that must not change when its source changes is a different fact, and storing it separately is correct normalisation.** Confusing the two is how invoices quietly rewrite history.

## Which Copies Are Legitimate

![Correctness by default, controlled redundancy where a read pattern justifies it](images/05_concept_snapshot_versus_cache.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Kind of copy</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Must it track its source?</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it needs</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Snapshot</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">No, never</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Delivery address on an order; price at time of sale</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Nothing; it is a fact in its own right</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Cache</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Customer name copied onto an order for display</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A named source of truth and a refresh rule</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Aggregate</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, eventually</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order count on a customer row</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A refresh mechanism and a drift repair</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Materialised view</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Yes, on a schedule</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Precomputed monthly report</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A stated staleness the business accepts</td>
    </tr>
  </tbody>
</table>

The first row needs no management at all, which is why identifying snapshots correctly removes work rather than adding it. The other three are genuine denormalisation and all carry the same obligation: name the source of truth, decide how stale the copy may be, and write down how drift gets repaired, because it will drift.

## Denormalise Only After Measuring

Lakshmi's second complaint deserves a specific discipline before any schema changes.

The instinct is to flatten the seven-table join. The correct first step is to read the execution plan, because in a large majority of cases the cost is a missing index rather than the joins themselves. Databases are extremely good at joining indexed columns, and "too many joins" is diagnosed far more often than it is true.

If measurement does confirm the joins, the options in increasing cost are: add a covering index so the join reads fewer pages; precompute the aggregate on a schedule into a reporting table; or replicate to a separate reporting store shaped for the query. Each accepts more staleness than the last.

The rule to carry: **normalise for correctness by default, and denormalise only for a measured access pattern, with the staleness written down and agreed.** Correctness is expensive to retrofit; a join is not.

## Counters Are Harder Than They Look

One denormalisation deserves a warning, because it is the most commonly attempted and the most commonly broken.

An order count stored on the customer row looks trivial. Two orders placed in the same instant both read the current count, both add one, and both write the same value, so one increment vanishes. This is the lost update from the very first lesson of this course, and it is why a denormalised counter must be updated as `SET count = count + 1` inside a transaction rather than read-modify-written in application code.

Even done correctly, the counter can drift after a partial failure, so it needs a periodic reconciliation that recomputes it from the source. A denormalised value with no repair procedure is a value that will eventually be wrong with no way to notice.

## How Far to Normalise

Third normal form is the practical destination for the large majority of transactional schemas, and higher forms exist mostly in textbooks and in specific situations.

The reason is diminishing returns. First, second, and third normal form each remove a class of anomaly that occurs routinely in ordinary business data. Beyond that, the forms address dependency structures that are rarer, and reaching them frequently splits tables in ways that make the model harder to read for a correctness benefit that never arrives.

So the useful rule is: **normalise to third normal form by default, then stop and look at the model.** If it reads naturally and each fact sits where it depends, you are done. Chasing a higher form because it exists is the database equivalent of applying a pattern without a force behind it.

The commoner error, by a wide margin, is stopping short rather than going too far. A table holding a customer's name, their address, their most recent order total, and the name of their sales representative is not in third normal form, and it is what most inherited schemas look like.

## Reporting Is a Different Workload

A large share of denormalisation pressure comes from reporting, and it is worth naming as a distinct problem rather than a schema failure.

Transactional and analytical workloads want opposite things. A transactional schema optimises for writing one order correctly and reading it back; an analytical one optimises for scanning millions of rows and aggregating. Normalisation serves the first and works against the second.

Trying to serve both from one schema produces a compromise that serves neither, and it is why the usual answer above a certain size is not to denormalise the transactional schema but to **copy the data into a store shaped for analysis**, on a schedule, with the staleness stated.

That keeps the operational schema correct and the reports fast, at the cost of a pipeline and a delay. For Lakshmi, a nightly copy that makes the monthly report instant is almost certainly a better trade than flattening tables that orders depend on.

## Your Turn

Find a table in a system you know that copies a value from another table, and classify it using the four rows above. The critical question is the second column: must this change when its source changes?

If the answer is no, you have a snapshot, and it needs no management at all. Say so in a comment on the column, because the next developer will otherwise "fix" it by replacing it with a join, and quietly rewrite history.

If the answer is yes, write down the source of truth, the refresh mechanism, the acceptable staleness in seconds, and the repair procedure for drift. If you cannot answer all four, the copy is currently unmanaged and is a bug waiting for a busy day.

Then take Lakshmi's slow report, or any slow query you have access to, and get its execution plan before designing any denormalisation. Doing that once will teach you more about your database than a week of reading normal forms, and the next lesson is entirely about reading and acting on what that plan tells you.
