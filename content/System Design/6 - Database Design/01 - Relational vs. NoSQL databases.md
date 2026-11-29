## Introduction

Anita's team is building a marketplace, and three of its datasets have almost nothing in common.

Orders need transactions and will be audited, because money moves and an accountant will eventually ask questions. Product attributes differ per category, so a laptop has a screen size and a shirt has a collar type, and no fixed set of columns fits both. The activity feed is written constantly, read by recency, and never updated.

The team's instinct is to pick one database for the whole product. Whichever they pick, two of the three datasets will be badly served, and the argument in the room is about which database is better rather than about which dataset is being discussed.

**Definition:** `Relational` and `NoSQL` databases are families of data systems optimised for different data models, consistency guarantees, and access patterns. NoSQL is not a newer replacement for relational; it is a label covering several unrelated families that differ from each other more than they differ from SQL databases.

![One product with three different data shapes and three different access patterns](images/01_intro_anita_three_datasets.png)

## What Each Family Is Actually Good At

Relational systems store data as tables with declared columns, enforce constraints, join across tables, and offer transactions spanning many rows. Their defining strength is that correctness rules live **in the database**, so every application that connects is held to them, including the one somebody writes next year without reading your documentation.

NoSQL covers four largely unrelated families. **Document** stores hold nested records addressed by key, suiting data whose shape varies. **Key-value** stores do one thing extremely fast. **Wide-column** stores suit enormous write volumes with known access patterns. **Graph** databases make relationship traversal cheap, which relational joins make expensive at depth.

Grouping those four under one term is the source of most confused comparisons. "Should we use NoSQL?" has no answer, because the four families solve different problems.

## The Choice Is Per Dataset, Not Per Product

The resolution to Anita's argument is that all three datasets can be served well, and two of them by the same database.

Reading the code below: a single relational table holds the typed columns that need constraints and arithmetic, plus a JSON column for the attributes that differ per category. The second query shows that the flexible part remains queryable, so flexibility did not require a second database.

```sql
CREATE TABLE product (
  id        INTEGER PRIMARY KEY,
  name      TEXT    NOT NULL,
  price     REAL    NOT NULL,
  attributes TEXT                      -- JSON: differs per category
);

INSERT INTO product VALUES
 (1, 'ThinkPad X1',  128000.0, '{"screen_in": 14, "ram_gb": 32}'),
 (2, 'Cotton Shirt',    1299.0, '{"collar": "spread", "size": "M"}'),
 (3, 'Desk Lamp',        899.0, '{"bulb": "LED"}');

-- Typed columns get constraints, indexes, and arithmetic
SELECT name, price FROM product WHERE price > 1000 ORDER BY price DESC;

-- The flexible part is queryable too, without a column per category
SELECT name, json_extract(attributes, '$.ram_gb') AS ram_gb
FROM product
WHERE json_extract(attributes, '$.ram_gb') IS NOT NULL;
```

```
name          price   
------------  --------
ThinkPad X1   128000.0
Cotton Shirt  1299.0  
name         ram_gb
-----------  ------
ThinkPad X1  32    
```

This hybrid is the answer most teams should reach for first, and it is routinely skipped because the debate is framed as relational *versus* document. Every major relational database now has a JSON column type with indexing support, which means "our data has a variable shape" stopped being an argument for a second database some years ago.

The activity feed is the genuine exception. Append-heavy, read by recency, never updated, and growing without bound is a workload a relational database can serve but is not shaped for, and it is the one dataset here that might justify a different store.

![Matching relationships, transactions, query shape, and scale to a data store](images/01_concept_store_selection.png)

## The Comparison That Matters

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Dimension</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Relational</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">NoSQL families</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What decides it</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Model</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Tables and declared relations</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Document, key-value, column, graph</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">The shape of the data and how it is read</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Schema</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Explicit, enforced by the database</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Often flexible, enforced by the application</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether more than one writer exists</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Transactions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Strong, across many rows</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Varies sharply by product</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether operations must be all-or-nothing</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Joins</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">First class</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Limited or absent; denormalise instead</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">How connected the data is</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Scaling</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Vertical, plus replicas and shards</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Frequently horizontal-first</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Write volume and data size</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Best fit</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Integrity and rich, unpredictable queries</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One known access pattern at very high scale</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Whether your queries are known in advance</td>
    </tr>
  </tbody>
</table>

The last row deserves emphasis because it is the most predictive. Relational databases are good at questions you had not thought of when you designed the schema. Most NoSQL stores are good at one access pattern decided in advance and poor at everything else, which is an excellent trade when you know the pattern and a serious problem when the business asks a new question.

## Flexible Schema Does Not Mean No Schema

The most expensive misunderstanding in this area deserves stating directly.

A document store does not remove the schema. It moves it into the application code, where it is enforced by whichever version of whichever service happened to write the record. After two years you have documents written by six versions, some with a `phone` field, some with `phone_number`, some with a nested `contact` object, and every reader must handle all of them forever.

A declared schema is a constraint accepted once, in exchange for the guarantee that every record satisfies it. An undeclared schema is a constraint you pay for on every read, indefinitely, and the payment is conditional logic that grows.

This is why "we chose a document store so we could move fast" often means "we deferred the schema decision", and deferred decisions in data are among the least reversible in this course.

## A Way to Decide

1. Write down the three or four queries the system will run most often, naming the fields they filter and sort by. Access patterns decide more than data shape.
2. Identify which operations must be atomic together. Anything touching money, stock, or ownership usually belongs where transactions are strong.
3. Estimate size and growth per dataset separately. A table growing by a million rows a day is a different problem from one holding ten thousand.
4. Ask who operates it at 3 a.m. A theoretically better store nobody can restore from backup is the worse choice, which is the operability point from Module 4.
5. Default to relational unless a specific requirement defeats it, then add a second store for that requirement alone.

Step five is not conservatism. It reflects that a single well-indexed relational database serves far more load than most teams assume, and that every additional store adds a backup strategy, a failure mode, and the problem of keeping two systems consistent with no transaction spanning them.

## Every Additional Store Has a Standing Cost

The decision to add a second database is usually argued on the merits of the second database and rarely on the cost of having two, which is where the real expense sits.

Each additional store brings its own backup and restore procedure, which must be tested rather than assumed. Its own failure modes and its own operational knowledge, held by whoever set it up. Its own access control and audit trail. Its own capacity planning. And its own place in the incident runbook, since a responder at 3 a.m. must know which store holds what.

Then there is the problem no single store has: **keeping two systems consistent with no transaction spanning them.** If an order is written to the relational database and an event to the feed store, and the second write fails, you have a partial success with no automatic remedy. That is the saga problem from the microservices lesson arriving inside a single application.

None of this argues for never adding a store. It argues for the sequence being: prove the single store cannot serve the workload, with measurements, then add the second one for that workload alone, and write down how the two are reconciled when a write fails halfway.

## Choosing Is Reversible in Theory Only

One last consideration that raises the stakes on this decision relative to most others in this course.

Swapping a web framework is weeks. Swapping a database, once it holds real data, is a migration project: a dual-write period, a backfill of everything already stored, a reconciliation to prove the two agree, a cutover, and a rollback plan for the cutover. Teams routinely underestimate this by a factor of several, because the effort is dominated by data volume and by the long tail of queries nobody knew existed.

That is why this belongs in the small set of decisions worth genuine analysis, using the reversibility rule from the first lesson of the course. Spend a day on it now rather than a quarter on it later, and prefer the option that keeps more doors open when the evidence is genuinely balanced.

## Your Turn

Take Anita's three datasets and work through the five steps for each, writing the answers down rather than holding them in your head.

You will probably put orders in a relational database and the feed somewhere built for appends. The interesting one is product attributes, where a JSON column in the relational database is usually better than a second database, because it buys the flexibility without buying an operational burden.

Then write the sentence that justifies each choice, in the form "this dataset goes here because of X". A choice you cannot justify in one sentence is a preference.

Finally, write down what would have to become true for each choice to be wrong, expressed as a number: a row count, a write rate, a query that becomes important. Those are your trigger conditions, and having them written is what stops a store choice being defended years after it stopped fitting.
