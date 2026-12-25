## Introduction

Vikas is asked to add a seller rating to the marketplace, and the change stalls in review over a question nobody expected: what is a seller?

The payments team says a seller is a bank account, a PAN number, and a settlement schedule. The catalogue team says a seller is a storefront name, a logo, and a rating. Both are describing something real, both use the same word, and the database has one `seller` table trying to satisfy both.

The result is a table where half the columns are null for half the rows, and where adding a rating column means adding a column that means nothing to payments.

**Definition:** `Data modelling` is the process of representing domain entities, attributes, relationships, constraints, and access patterns, at three levels of increasing commitment: conceptual, logical, and physical.

![Teams disagreeing about who owns an entity and what it means](images/02_intro_vikas_entity_dispute.png)

## One Word, Two Meanings, Many Nulls

Reading the code below: this is the shared table. The second query is the diagnostic, counting how many rows are missing each team's fields.

```sql
-- One table forced to serve two meanings of "seller"
CREATE TABLE seller_v1 (
  id           INTEGER PRIMARY KEY,
  display_name TEXT,
  logo_url     TEXT,      -- catalogue cares
  rating       REAL,      -- catalogue cares
  bank_account TEXT,      -- payments cares
  pan_number   TEXT       -- payments cares
);

INSERT INTO seller_v1 VALUES
 (1, 'Nagpur Books', 'logo1.png', 4.6, NULL, NULL),
 (2, NULL,            NULL,      NULL, 'HDFC0001234', 'ABCDE1234F');

SELECT id, display_name, bank_account FROM seller_v1;

SELECT
  SUM(CASE WHEN display_name IS NULL THEN 1 ELSE 0 END) AS null_display_name,
  SUM(CASE WHEN bank_account IS NULL THEN 1 ELSE 0 END) AS null_bank_account
FROM seller_v1;
```

```
id  display_name  bank_account
--  ------------  ------------
1   Nagpur Books              
2                 HDFC0001234 
null_display_name  null_bank_account
-----------------  -----------------
1                  1                
```

A table where a column is null for a large share of rows is telling you something structural. Either the column belongs to a different entity, or the table is holding two kinds of thing that happen to share an identifier.

**A high null rate in a column is the cheapest modelling diagnostic available**, and it is worth running across any table you inherit. The query above generalises: count nulls per column and look at anything above a third.

The resolution here is not a bigger table. It is that payments owns a **payee** and catalogue owns a **storefront**, each referencing a shared seller identity. Two tables, no nulls, and Vikas's rating column lands in exactly one of them.

## Three Levels, Three Audiences

Keeping the levels distinct matters because they change for different reasons and have different owners.

![Conceptual, logical, and physical models and what each one commits to](images/02_concept_model_levels.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Level</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Question it answers</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Output</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Changes when</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Conceptual</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">What exists in the domain?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Entities and relationships, in business language</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The business changes</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Logical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How is the information organised?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Attributes, keys, cardinality, constraints</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The rules change</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Physical</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How will this database store it?</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tables, types, indexes, partitions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The access pattern or the technology changes</td>
    </tr>
  </tbody>
</table>

A conceptual model should be readable by the payments lead and the catalogue lead without either needing to know SQL, which is precisely what would have surfaced the disagreement before it reached a schema.

## Build the Model in This Order

1. **List the nouns the business uses**, and define each in one sentence. Where two teams define a noun differently, you have found a boundary rather than a naming argument, which is the whole of Vikas's problem.
2. **State what makes one instance different from another.** That is the identity, and it decides the key.
3. **State each relationship's cardinality in both directions, with optionality.** "A shipment must belong to one order; an order may have many shipments" is a complete statement, and the word *may* is doing real work.
4. **Write the invariants**: facts that must never be false, such as a payment never exceeding its order total.
5. **Only now check against the queries.** If an important query needs six joins, note it, but do not reshape the model until the query is measured and proved slow.

Step five is deliberately last, and it is where teams most often start. Designing the model around today's screens produces a schema that fits version one of the interface and fights every version after it.

## Identity Deserves Its Own Decision

One modelling choice causes disproportionate pain when it is made casually.

A **natural key** is a business value used as the identifier: an email address, a PAN number, a registration code. A **surrogate key** is a value with no business meaning, generated by the system.

Natural keys are tempting because they already exist and feel meaningful. They fail because business values change. People change email addresses, companies re-register, a supposedly unique code turns out to be reused across states. When the key has spread into six tables as a foreign key, changing it is a migration.

The default should be a surrogate primary key, with the natural value stored as an attribute and given a unique constraint if it must be unique. That gives you both the stability and the rule, and it costs one column.

## Where Models Go Wrong

Four failures account for most of it, and each has a visible symptom.

**One word, two meanings**, which produces the null pattern above. **Modelling the screens**, which produces tables named after pages. **Deferring identity**, which produces natural keys spread across the schema. And **modelling only the happy path**, which produces a schema with no way to represent a cancelled order, a partial refund, or a record whose owner has left.

The last is the one that surfaces latest. Ask, for each entity, what its lifecycle is and which states it can be in, because a model that can only represent the successful case will be worked around with null columns and status strings that mean six things.

## Access Patterns Belong in the Model, at the Right Moment

A model built purely from the domain can be correct and still serve the application badly, so access patterns matter. The question is when to let them in.

Bring them in too early and you model the screens, producing tables named after pages that fight the second version of the interface. Bring them in too late and you discover, after the schema is live, that the most frequent query needs six joins.

The workable order is the one from the five steps above: model the domain first, then validate against the three or four highest-volume queries before committing. Validation means writing the query against the proposed model and checking it is expressible and reasonable, not optimising it. If a query cannot be expressed at all, the model is missing something. If it is expressible but ugly, note it and wait for measurement.

The distinction worth holding: **the domain decides what entities exist; access patterns decide what gets indexed and occasionally what gets denormalised.** They should not decide what an entity is.

## Naming Outlives the Schema

Table and column names leak further than almost anything else in a system. They appear in queries, reports, exports, API responses, dashboards, and in conversations with people who never see the code.

Three conventions save arguments later. Use **singular entity names**, so a `registration` table describes one registration and the join reads naturally. Use the **business's vocabulary rather than the developer's**, so a column is `pincode` if that is what the business says. And **avoid encoding the type or the table in the column name**, since `customer.customer_name_txt` says three times what `customer.name` says once.

The one place to be explicit is foreign keys, where `customer_id` is clearer than `customer` because the value is an identifier rather than a customer.

## Model the Lifecycle, Not Only the Happy Path

A model that can represent only successful outcomes will be worked around, and the workarounds are worse than the model would have been.

For each entity, ask what states it can occupy and what happens at the end of its life. An order can be draft, placed, cancelled, partially refunded, or returned. A registration can be active or withdrawn. A subscription can be trialling, active, past due, or cancelled.

If the model has no way to represent one of those, teams improvise: a status string that acquires new values nobody documented, a nullable column that means different things depending on another column, or a row deleted where a state change was needed, destroying history.

Writing the states down during modelling costs ten minutes and determines whether the schema can represent the business in three years, which is the real test of a data model.

## Your Turn

Take a domain you know and list its nouns, then ask two people who work in different parts of it to define the three most important ones in a sentence each.

Where the definitions differ, you have found Vikas's problem. Write both down and decide deliberately whether that is one entity with a shared identity or two entities that share a name. Resist the urge to merge; merging is what produced the null-filled table.

Then run the diagnostic on a real table you have access to: count nulls per column, and look at anything above a third. Each one is either an optional attribute, a different entity, or a state the model cannot represent properly.

Finally, write the invariants, and beside each note what currently enforces it: a database constraint, application code, or nothing. The ones enforced by nothing are your next schema change, and the next lesson gives you the notation to show all of this to someone who does not read SQL.
