## Introduction

Gaurav's multi-tenant event table has grown past a billion rows, and the recent-activity query that powers the main dashboard has slowed from instant to eleven seconds.

The query has not changed in two years. What changed is that it now examines several hundred million rows to return the fifty it displays. Nothing broke; a design that was never right simply stopped being fast enough to hide.

This is the ordinary shape of a database performance problem. It arrives gradually, the code is unchanged, and the fix is almost never rewriting the query into something cleverer.

**Definition:** `Indexes` accelerate selected lookups, `partitioning` divides a table into separately manageable segments, and `query optimisation` reduces the work required to return a correct result.

![A recent-activity query slowing down as an event table grows past a billion rows](images/06_intro_gaurav_slow_query.png)

## Read the Plan Before Changing Anything

Every database can explain how it intends to execute a query, and reading that plan is the single most valuable database skill available to an application developer.

Reading the code below: five thousand events are generated, then the same query is explained three times. The three plans are the whole lesson.

```sql
CREATE TABLE event (
  id        INTEGER PRIMARY KEY,
  tenant_id INTEGER NOT NULL,
  created   TEXT    NOT NULL,
  kind      TEXT    NOT NULL
);

INSERT INTO event (tenant_id, created, kind)
WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x+1 FROM n WHERE x < 5000)
SELECT (x % 50) + 1, date('2026-01-01', '+' || (x % 300) || ' days'), 'click' FROM n;

-- No index yet: the planner must examine every row
EXPLAIN QUERY PLAN
SELECT id FROM event WHERE tenant_id = 7 ORDER BY created DESC LIMIT 20;

CREATE INDEX event_tenant_created ON event (tenant_id, created);

-- With the composite index, the same query is a range scan and needs no sort
EXPLAIN QUERY PLAN
SELECT id FROM event WHERE tenant_id = 7 ORDER BY created DESC LIMIT 20;

-- Filtering on the SECOND column alone cannot use the index from the left
EXPLAIN QUERY PLAN
SELECT id FROM event WHERE created = '2026-03-01';
```

```
QUERY PLAN
|--SCAN event
`--USE TEMP B-TREE FOR ORDER BY
QUERY PLAN
`--SEARCH event USING COVERING INDEX event_tenant_created (tenant_id=?)
QUERY PLAN
`--SCAN event USING COVERING INDEX event_tenant_created
```

Three plans, three lessons.

The first says `SCAN event`, meaning every row is examined, plus `USE TEMP B-TREE FOR ORDER BY`, meaning the results are then sorted in a temporary structure. Both are what an eleven-second query looks like.

The second says `SEARCH ... USING COVERING INDEX`. `SEARCH` rather than `SCAN` means the database jumps to the relevant range instead of reading everything. The temporary sort has disappeared entirely, because the index already stores rows in `created` order within each tenant. **A well-chosen index eliminates the sort as well as the scan**, which is frequently the larger win and is invisible if you only think of indexes as lookup accelerators.

The third is the one worth memorising. Filtering on `created` alone still says `SCAN`, despite an index containing that column, because a composite index can only be used from the left.

![Gaurav compares a full scan and sort, a composite-index search, and a scan caused by filtering without the left prefix](images/06_concept_read_query_plan.png)

## The Left-Prefix Rule

A composite index on `(tenant_id, created)` is ordered by tenant first, then by time within each tenant. It works like a phone book sorted by surname then first name.

You can find everyone named Sharma. You can find Sharma, Asha. You cannot efficiently find everyone named Asha, because the first names are scattered throughout.

So that index serves a filter on `tenant_id`, and on `tenant_id` plus `created`, and it does not serve a filter on `created` alone. Getting the column order wrong is the most common reason an index that "should" have helped did not.

The ordering rule that follows: **put equality filters first, then the range or sort column.** A query filtering `tenant_id = 7` and ordering by `created` wants exactly `(tenant_id, created)`, and `(created, tenant_id)` would help far less.

## Selectivity Decides Whether an Index Helps

An index earns its keep when it eliminates most of the table. An index on a column with two possible values, such as an `is_active` flag where most rows are active, typically will not be used at all, because reading half the table through an index is slower than reading it directly.

The database makes this decision itself using statistics, which is why an index can exist and be ignored. If a plan shows a scan despite a relevant index, low selectivity is the usual explanation, and stale statistics are the second.

![Index selectivity, composite column order, partition pruning, and plan reading](images/06_concept_index_and_partition.png)

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Technique</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Helps with</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Trade-off</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">When it is the wrong tool</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">B-tree index</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Equality and range lookups, and sorting</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Slows every write; consumes storage</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Very low selectivity columns</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Composite index</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A multi-column access pattern</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order-sensitive; only usable from the left</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Queries filtering on the trailing column alone</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Covering index</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Answering entirely from the index</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Larger index; more write cost</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Wide result sets needing most columns</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Range partition</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Dropping and pruning by time</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hot partitions if traffic skews recent</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Queries that do not filter on the partition key</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Hash partition</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Even distribution across partitions</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Range queries must visit every partition</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Time-ordered access patterns</td>
    </tr>
  </tbody>
</table>

## Partitioning Manages Size, Not Query Quality

Partitioning splits one logical table into physical segments, usually by a time range for event data like Gaurav's.

Its genuine strengths are operational. Dropping last quarter's partition is close to instant, where deleting a quarter of rows can run for hours and leave the table bloated. Maintenance operates on one segment at a time. And a query that filters on the partition key can skip whole segments, which is called pruning.

What it does not do is repair a bad query. A query without a filter on the partition key reads every partition, so it is now a scan across many segments rather than one. **Partitioning is a data lifecycle tool that sometimes helps performance, not a performance tool.**

## A Working Method

1. Start from the query, not the table. Write down its predicates, its join columns, and its sort order.
2. Read the plan before changing anything, and record rows examined, rows returned, and elapsed time. A ratio in the millions to fifty is the diagnosis.
3. Add **one** index and measure again. Adding several at once means you cannot attribute the improvement and may keep two that do nothing.
4. Check the write cost, since every index is maintained on every insert, update, and delete. An eighth index on a write-heavy table is a tax on every write.
5. Audit for redundancy. An index on `(tenant_id)` is unnecessary when `(tenant_id, created)` exists, because the latter serves the former from the left.

Two traps are worth checking before adding anything, because both are free to fix. **Wrapping an indexed column in a function** in the predicate, such as `WHERE date(created) = '2026-03-01'`, usually prevents the index being used at all. And **testing on a small development dataset**, where every plan looks fine because scanning ten thousand rows is instant. Test with production-like size and distribution, since one tenant holding ninety percent of the rows behaves nothing like an even spread.

## Indexes Are Not Free, and the Cost Is Measurable

Every index accelerates some reads and slows every write to its table, because each insert, update, and delete must maintain it. On a write-heavy table this is the dominant consideration and it is routinely ignored, because the read improvement is visible and the write cost is spread thinly across every operation.

Three habits keep this in check.

**Measure before and after on writes, not only reads.** Adding an index and observing that the query improved is half the experiment.

**Audit for unused indexes periodically.** Most databases expose usage statistics showing which indexes have been read since the counters were reset. An index with zero reads over a month is pure cost, and large schemas typically carry several.

**Watch for redundant prefixes.** If `(tenant_id, created)` exists, a separate index on `(tenant_id)` adds write cost and buys nothing, because the composite serves that filter from the left.

A reasonable target for a transactional table is a small handful of indexes chosen from the actual query set, rather than one per column that appears in a `WHERE` clause anywhere in the application.

## Statistics, and Why the Plan Sometimes Changes on Its Own

One behaviour surprises people the first time they meet it: a query that was fast for months becomes slow without anyone changing the query, the indexes, or the data volume.

The usual cause is statistics. The planner chooses between strategies using estimates of how many rows a predicate will match, and those estimates come from sampled statistics that are refreshed periodically. If the data distribution shifts, one tenant growing to dominate the table, the old estimates point at a plan that no longer suits the data.

Two practical consequences. When a plan changes unexpectedly, check when statistics were last updated before assuming anything else. And after a bulk load or a large deletion, update statistics deliberately rather than waiting for the automatic refresh, because the window in between is exactly when plans go wrong.

This is also why a query tested against a small, evenly distributed development dataset can behave completely differently in production. The plan is chosen from the data, not from the SQL.

## Your Turn

Take the slowest query you have access to and get its execution plan. Write down three numbers: rows examined, rows returned, and elapsed time.

The ratio of the first to the second is your diagnosis. Near one means the query is efficient and the problem lies elsewhere. Thousands to one means an index is missing or unusable, and the plan will name the predicate doing the scanning.

Then check the two free fixes before adding anything: is an indexed column wrapped in a function, and does an existing composite index already cover this predicate from the left?

Finally, design the index deliberately using the ordering rule, equality columns first and the range or sort column last, and predict which of your other queries it will also serve. Then add it and measure again. Getting into the habit of predicting the plan before running it is what turns indexing from guesswork into engineering, and the next lesson turns to the guarantees that decide what the database is allowed to do while all this is happening.
