## Introduction

A subscription platform issues two refunds for one cancellation, and the incident review finds no bug in the cancellation code.

Two requests arrived in the same second, both read a subscription with status `active`, both concluded a refund was due, and both wrote. The application rule said a subscription may be cancelled once. The schema said nothing at all, so the database was happy to accept both.

This is the lost update from the first lesson of this course, arriving in the place where it is cheapest to prevent and most often left unprevented.

**Definition:** `Schema design` defines the tables, keys, constraints, data types, and relationships that enforce the intended data model, converting rules that were previously agreements into rules the database refuses to break.

![A domain model translated into tables, keys, and constraints that hold under load](images/04_intro_duplicate_refund.png)

## A Constraint Is a Rule That Cannot Be Bypassed

The framing worth carrying through this lesson: a constraint is the only kind of rule that survives a new service, a migration script, a support engineer with a database console, a second copy of the application deployed by mistake, and two requests arriving simultaneously.

Everything else is a convention, and conventions hold until somebody is in a hurry.

Reading the code below: the interesting line is the **partial unique index**, which permits many cancelled subscriptions per customer and at most one active. Two inserts are deliberately rejected, and the output shows both refusals.

```sql
CREATE TABLE subscription (
  id          INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL,
  plan        TEXT    NOT NULL,
  status      TEXT    NOT NULL CHECK (status IN ('active','cancelled')),
  started     TEXT    NOT NULL
);

-- "A customer may hold at most one active subscription", as a rule the database enforces
CREATE UNIQUE INDEX one_active_per_customer
  ON subscription (customer_id) WHERE status = 'active';

INSERT INTO subscription (customer_id, plan, status, started)
VALUES (1, 'monthly', 'active', '2026-01-05');

-- A second active subscription for the same customer: refused
INSERT INTO subscription (customer_id, plan, status, started)
VALUES (1, 'annual', 'active', '2026-03-11');

-- Cancel the first, then the annual plan is allowed
UPDATE subscription SET status = 'cancelled' WHERE customer_id = 1;
INSERT INTO subscription (customer_id, plan, status, started)
VALUES (1, 'annual', 'active', '2026-03-11');

SELECT plan, status, started FROM subscription ORDER BY id;

-- A status the CHECK constraint does not permit
INSERT INTO subscription (customer_id, plan, status, started)
VALUES (2, 'monthly', 'paused', '2026-04-01');
```

```
Runtime error near line 17: UNIQUE constraint failed: subscription.customer_id (19)
plan     status     started   
-------  ---------  ----------
monthly  cancelled  2026-01-05
annual   active     2026-03-11
Runtime error near line 28: CHECK constraint failed: status IN ('active','cancelled') (19)
```

Two rules, two refusals, no application code. The partial index is the one worth remembering, because "at most one *active* X per Y" is an extremely common business rule and a plain unique constraint cannot express it.

## Five Decisions Every Table Makes

![Identity, reference, uniqueness, history, and deletion as five schema decisions](images/04_concept_schema_decisions.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Decision</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The question to ask</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Mechanism</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Cost of getting it wrong</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Identity</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What uniquely identifies a record?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Surrogate primary key</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A business value changes and breaks six tables</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Reference</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can the related record be missing?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Foreign key plus nullability</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Orphan rows nobody can interpret</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Uniqueness</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which duplicates are invalid, and when?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Unique or partial unique index</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Duplicate refunds, duplicate registrations</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>History</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Must prior values be preserved?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">History table, event log, or snapshot column</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Reports silently change when data is edited</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Deletion</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What happens to dependents?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Restrict, cascade, or soft delete</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Deleted data reappearing, or vanishing children</td>
    </tr>
  </tbody>
</table>

The deletion row deserves a warning. Soft deletion, adding an `is_deleted` flag, is chosen casually and has a permanent consequence: every query in the system must now remember to filter it, and the one that forgets exposes deleted data. If you adopt it, put the filter in a view or a repository method so that forgetting is not possible, rather than relying on discipline.

## Types Are Constraints Too

Choosing narrow types is the cheapest correctness work available, and it is routinely skipped because `TEXT` always works.

A status column constrained to a known set documents itself and rejects the sixth typo. Money stored as an integer number of paise avoids the floating-point rounding that produces invoices off by one paisa. A timestamp stored with an explicit time zone avoids the whole class of bug where two systems disagree about what "9 a.m." meant.

Decide nullability deliberately for every column. A nullable column is a claim that the value is genuinely optional, and most columns that end up nullable are not optional at all; they are columns somebody could not populate during a migration.

## Migrations Are Part of the Design

A schema change on a table with a hundred million rows is a different operation from the same change on a thousand, and the difference is not covered by testing on a development database.

Four questions belong in every migration review. **How long does it lock?** Some changes rewrite the whole table and block writes for the duration. **How does existing data get backfilled**, and does the backfill itself lock? **Can the previous application version still run against the new schema**, since both will be live during a rolling deployment? And **how does it roll back**, given that dropping a column you have already stopped writing is not reversible.

The pattern that satisfies all four is to expand, migrate, then contract: add the new column as nullable, write to both old and new, backfill in batches, switch reads over, and only then remove the old column in a later release. It is three deployments instead of one, and it is the difference between a routine change and an outage.

## Foreign Keys Are Worth the Argument

Some teams disable foreign key constraints, usually for performance or because they slow down bulk imports and test fixtures. It is worth understanding what is being traded.

A foreign key guarantees that a reference resolves. Without it, an application bug, a partially applied migration, or a manual fix can leave a row pointing at an identifier that no longer exists. Those orphans are invisible in normal operation and surface in a report, a reconciliation, or an incident, usually long after the cause has been forgotten.

The performance argument is real but small in most systems, since the check is an indexed lookup. Where it genuinely matters, the usual answer is to disable constraints for a bulk load and re-enable them afterwards, which validates the data on the way back in, rather than to run permanently without them.

The stronger version of this position generalises across the lesson: **a database with no constraints is a shared mutable data structure with no invariants**, and every application connecting to it must independently maintain rules it cannot enforce.

## The Schema Is Documentation

A schema is read far more often than it is written, frequently by people with no access to the code that maintains it.

Three habits make it self-explanatory at no cost. **Name constraints deliberately**, because an error saying `one_active_per_customer` tells a developer the rule, while a generated name tells them nothing. **Use `CHECK` constraints for enumerations** rather than a comment listing valid values, since the comment drifts and the constraint cannot. And **comment the columns whose meaning is not obvious from the name**, particularly snapshot columns, because the next developer will otherwise replace a deliberate snapshot with a join.

Most databases support comments on tables and columns, and these survive where a wiki page does not.

## Design for the Query You Cannot Predict

A schema serves two audiences: the application, whose queries you know, and everyone who will ask questions of the data later, whose queries you do not.

The second group is the reason to prefer explicit structure over convenience. A status stored as a constrained column can be grouped and counted; the same status buried inside a JSON blob usually cannot be indexed as cheaply and is harder to aggregate. A timestamp stored as a proper type supports date arithmetic; the same value as text supports string comparison and surprises.

This is the strongest argument for typed columns and declared constraints beyond correctness. They make the data legible to tools, reports, and people who arrive later without the application code, which over a system's life is most of the value the data has.

The corollary is to reserve flexible storage for genuinely variable attributes, as in the first lesson's product example, rather than using it as a default because the shape is not settled yet.

## Where Schema Design Meets the Rest of the Course

Schema design is where several earlier ideas stop being advice and become enforceable, which is worth noting explicitly.

The lost update from Module 1 is prevented by a unique constraint, not by careful application code. Least privilege from the security lessons is expressed as which roles may write which tables. The invariants from the data modelling lesson become `CHECK` and `NOT NULL`. The snapshot-versus-cache distinction from the next lesson becomes a column that is deliberately not a foreign key.

That concentration is why schema decisions repay attention out of proportion to the effort. A constraint written once holds against every application, every script, every console session, and every future service, without anyone remembering it exists.

It is also why schema changes deserve the review discipline that risky code gets. A migration is a change to the rules every part of the system operates under, applied to data that already exists, and it is among the least reversible actions available in a running system.

## Your Turn

Take a table in a system you know and audit it against the five decisions, writing one line for each.

Then find a rule the business believes is true that the schema does not enforce, which every system has. Write the constraint that would enforce it, and then run it against the existing data as a `SELECT` before adding it. Frequently it will not pass, and **the rows that violate it are the most interesting thing you will find all week**, because each one is a bug that already happened quietly.

Now handle the harder case. Find a rule of the form "at most one active X per Y" and write the partial unique index for it. This single pattern prevents the duplicate-refund incident above and a large family of similar ones.

Finally, write the migration that would add your constraint, including what happens to the violating rows, how long it locks, and how the previous application version behaves while it is deploying. If you cannot answer the last two, the migration is not ready, whatever the constraint says.
