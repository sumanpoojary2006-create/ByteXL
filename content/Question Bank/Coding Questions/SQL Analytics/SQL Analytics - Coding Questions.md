# SQL Analytics - Coding Questions

Four SQL problems for SRMU_Test 12: Analytical SQL & Database Internals.
Subject `tactical`, PostgreSQL, 5 marks each, no tags, no explanation.

## 1. SQL - Depot Fuel Running Spend and Day Rank (hard / window-functions / running-totals-moving-averages-window-frames)

A logistics operator records what each depot spends on fuel every day. The finance team wants one sheet per depot that shows, for every day, how much was spent, how much has been spent at that depot from the first tracked day up to and including that day, and where that day ranks among the depot's own days by amount spent, with the heaviest spending day ranked 1. Every day at a depot gets its own rank: when two days cost exactly the same, the earlier date takes the better rank.

### Input Format
One table, `depot_fuel_spend`, already created and populated:

| Column | Type | Description |
|---|---|---|
| `spend_id` | INTEGER | Unique row identifier (PK) |
| `depot` | VARCHAR(30) | Depot name |
| `spend_date` | DATE | Date of the spend |
| `amount` | NUMERIC(10,2) | Amount spent that day |

### Output Format
- Five columns, in this order: `depot`, `spend_date`, `amount`, `running_total`, `day_rank`.
- Order the rows by `depot`, then by `spend_date`, both ascending.

### Constraints
- Every depot has at least two days of spend.
- `running_total` accumulates in date order within a depot and restarts at every depot.
- Ranks within a depot run 1, 2, 3 with no ties and no gaps; two days costing the same are separated by their dates.

### Setup (init.sql)

```sql
CREATE TABLE depot_fuel_spend (
    spend_id INTEGER PRIMARY KEY,
    depot VARCHAR(30) NOT NULL,
    spend_date DATE NOT NULL,
    amount NUMERIC(10,2) NOT NULL
);

INSERT INTO depot_fuel_spend (spend_id, depot, spend_date, amount) VALUES
(1, 'Chennai', '2026-03-01', 4200.00),
(2, 'Chennai', '2026-03-02', 5100.50),
(3, 'Chennai', '2026-03-03', 4200.00),
(4, 'Chennai', '2026-03-04', 6300.75),
(5, 'Kochi',   '2026-03-01', 2800.00),
(6, 'Kochi',   '2026-03-02', 3100.25),
(7, 'Kochi',   '2026-03-03', 3100.25),
(8, 'Pune',    '2026-03-01', 7500.00),
(9, 'Pune',    '2026-03-02', 6100.00);
```

### Reference solution

```sql
SELECT
    depot,
    spend_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY depot ORDER BY spend_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total,
    ROW_NUMBER() OVER (
        PARTITION BY depot ORDER BY amount DESC, spend_date
    ) AS day_rank
FROM depot_fuel_spend
ORDER BY depot, spend_date;
```

### Expected output

```
  depot  | spend_date | amount  | running_total | day_rank 
---------+------------+---------+---------------+----------
 Chennai | 2026-03-01 | 4200.00 |       4200.00 |        3
 Chennai | 2026-03-02 | 5100.50 |       9300.50 |        2
 Chennai | 2026-03-03 | 4200.00 |      13500.50 |        4
 Chennai | 2026-03-04 | 6300.75 |      19801.25 |        1
 Kochi   | 2026-03-01 | 2800.00 |       2800.00 |        3
 Kochi   | 2026-03-02 | 3100.25 |       5900.25 |        1
 Kochi   | 2026-03-03 | 3100.25 |       9000.50 |        2
 Pune    | 2026-03-01 | 7500.00 |       7500.00 |        1
 Pune    | 2026-03-02 | 6100.00 |      13600.00 |        2
(9 rows)
```

## 2. SQL - Subscription Plans in Monthly Decline (hard / window-functions / offset-functions-lag-and-lead)

A subscription business books one revenue figure per plan per month. The growth team only wants to see the months where a plan went backwards: the month's revenue was lower than the same plan's revenue in the month immediately before it. For each such month they want the revenue, the previous month's revenue for that plan, and the drop expressed as a percentage of the previous month, rounded to one decimal place and reported as a negative number. A plan's first month has nothing to compare against and is never reported.

### Input Format
One table, `plan_revenue`, already created and populated:

| Column | Type | Description |
|---|---|---|
| `record_id` | INTEGER | Unique row identifier (PK) |
| `plan_name` | VARCHAR(30) | Subscription plan |
| `revenue_month` | DATE | First day of the month |
| `revenue` | NUMERIC(12,2) | Revenue booked that month |

### Output Format
- Five columns, in this order: `plan_name`, `revenue_month`, `revenue`, `prev_revenue`, `change_pct`.
- Order the rows by `plan_name`, then by `revenue_month`, both ascending.

### Constraints
- Each plan has one row per month with no month missing.
- Report a month only when its revenue is strictly lower than the previous month's.
- `change_pct` is (revenue - prev_revenue) / prev_revenue * 100, rounded to one decimal place, so it is always negative here.

### Setup (init.sql)

```sql
CREATE TABLE plan_revenue (
    record_id INTEGER PRIMARY KEY,
    plan_name VARCHAR(30) NOT NULL,
    revenue_month DATE NOT NULL,
    revenue NUMERIC(12,2) NOT NULL
);

INSERT INTO plan_revenue (record_id, plan_name, revenue_month, revenue) VALUES
(1,  'Basic',    '2026-01-01', 120000.00),
(2,  'Basic',    '2026-02-01', 132000.00),
(3,  'Basic',    '2026-03-01', 122760.00),
(4,  'Basic',    '2026-04-01', 128000.00),
(5,  'Pro',      '2026-01-01', 250000.00),
(6,  'Pro',      '2026-02-01', 225000.00),
(7,  'Pro',      '2026-03-01', 240000.00),
(8,  'Pro',      '2026-04-01', 204000.00),
(9,  'Ultimate', '2026-01-01', 90000.00),
(10, 'Ultimate', '2026-02-01', 94500.00),
(11, 'Ultimate', '2026-03-01', 99000.00),
(12, 'Ultimate', '2026-04-01', 99000.00);
```

### Reference solution

```sql
WITH with_previous AS (
    SELECT
        plan_name,
        revenue_month,
        revenue,
        LAG(revenue) OVER (
            PARTITION BY plan_name ORDER BY revenue_month
        ) AS prev_revenue
    FROM plan_revenue
)
SELECT
    plan_name,
    revenue_month,
    revenue,
    prev_revenue,
    ROUND((revenue - prev_revenue) / prev_revenue * 100, 1) AS change_pct
FROM with_previous
WHERE prev_revenue IS NOT NULL
  AND revenue < prev_revenue
ORDER BY plan_name, revenue_month;
```

### Expected output

```
 plan_name | revenue_month |  revenue  | prev_revenue | change_pct 
-----------+---------------+-----------+--------------+------------
 Basic     | 2026-03-01    | 122760.00 |    132000.00 |       -7.0
 Pro       | 2026-02-01    | 225000.00 |    250000.00 |      -10.0
 Pro       | 2026-04-01    | 204000.00 |    240000.00 |      -15.0
(3 rows)
```

## 3. SQL - Longest Streak of Consecutive Gym Visits (hard / subqueries-and-ctes / common-table-expressions)

A gym logs one row every time a member checks in. Management wants each member's best attendance run: the largest number of consecutive calendar days on which that member checked in at least once. A member who attends on the 1st, 2nd and 3rd has a run of three; missing a single day ends the run. A member may check in more than once on the same day, which still counts as one day.

### Input Format
One table, `gym_checkins`, already created and populated:

| Column | Type | Description |
|---|---|---|
| `checkin_id` | INTEGER | Unique row identifier (PK) |
| `member_name` | VARCHAR(40) | Member name |
| `visit_date` | DATE | Date of the check-in |

### Output Format
- Two columns, in this order: `member_name`, `longest_streak`.
- Order the rows by `longest_streak` descending, then by `member_name` ascending.

### Constraints
- Every member in the table has at least one check-in.
- Repeated check-ins on the same day count once.
- A streak is broken by any missing calendar day.

### Setup (init.sql)

```sql
CREATE TABLE gym_checkins (
    checkin_id INTEGER PRIMARY KEY,
    member_name VARCHAR(40) NOT NULL,
    visit_date DATE NOT NULL
);

INSERT INTO gym_checkins (checkin_id, member_name, visit_date) VALUES
(1,  'Aarav',  '2026-05-01'),
(2,  'Aarav',  '2026-05-02'),
(3,  'Aarav',  '2026-05-03'),
(4,  'Aarav',  '2026-05-06'),
(5,  'Aarav',  '2026-05-07'),
(6,  'Bhavna', '2026-05-01'),
(7,  'Bhavna', '2026-05-01'),
(8,  'Bhavna', '2026-05-02'),
(9,  'Bhavna', '2026-05-04'),
(10, 'Bhavna', '2026-05-05'),
(11, 'Bhavna', '2026-05-06'),
(12, 'Bhavna', '2026-05-07'),
(13, 'Chetan', '2026-05-03'),
(14, 'Chetan', '2026-05-05'),
(15, 'Chetan', '2026-05-07'),
(16, 'Divya',  '2026-05-02'),
(17, 'Divya',  '2026-05-03');
```

### Reference solution

```sql
WITH distinct_days AS (
    SELECT DISTINCT member_name, visit_date
    FROM gym_checkins
),
grouped AS (
    SELECT
        member_name,
        visit_date,
        visit_date - (ROW_NUMBER() OVER (
            PARTITION BY member_name ORDER BY visit_date
        ))::INTEGER AS streak_key
    FROM distinct_days
),
streaks AS (
    SELECT member_name, streak_key, COUNT(*) AS streak_length
    FROM grouped
    GROUP BY member_name, streak_key
)
SELECT member_name, MAX(streak_length) AS longest_streak
FROM streaks
GROUP BY member_name
ORDER BY longest_streak DESC, member_name;
```

### Expected output

```
 member_name | longest_streak 
-------------+----------------
 Bhavna      |              4
 Aarav       |              3
 Divya       |              2
 Chetan      |              1
(4 rows)
```

## 4. SQL - Partial Composite Index for Open Orders (hard / indexes / hash-composite-partial-expression-indexes)

An order table holds several years of history, but one screen dominates the load: it looks up a single customer's orders that are still open, over a date range, and open orders are a small fraction of the table. The team wants one index that serves that screen and stays as small as possible, so it must cover only the open rows, lead on the column tested for equality, and carry the column used for the range second.

Write the statement that creates an index named `idx_orders_open_customer_placed` on the `orders` table meeting that description. A fixed verification query below your solution reports the index's columns in order and whether it is partial; leave it untouched.

### Input Format
One table, `orders`, already created and populated:

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | Unique order identifier (PK) |
| `customer_id` | INTEGER | Customer who placed the order |
| `placed_at` | TIMESTAMP | When the order was placed |
| `status` | VARCHAR(20) | `open`, `shipped` or `cancelled` |
| `amount` | NUMERIC(10,2) | Order value |

### Output Format
- The verification query prints three columns: `index_name`, `indexed_columns` and `is_partial`.
- Your statement must make it report the two columns in the right order with `is_partial` true.

### Constraints
- The index name must be exactly `idx_orders_open_customer_placed`.
- Write only the CREATE INDEX statement between the solution markers; do not modify the verification query.
- The index must cover only rows whose status is `open`.

### Setup (init.sql)

```sql
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    placed_at TIMESTAMP NOT NULL,
    status VARCHAR(20) NOT NULL,
    amount NUMERIC(10,2) NOT NULL
);

INSERT INTO orders (order_id, customer_id, placed_at, status, amount) VALUES
(1, 101, '2026-06-01 10:00:00', 'open',      2400.00),
(2, 101, '2026-06-04 15:30:00', 'shipped',   1800.50),
(3, 102, '2026-06-02 09:20:00', 'open',       990.00),
(4, 102, '2026-06-09 18:45:00', 'cancelled',  450.00),
(5, 103, '2026-06-11 12:05:00', 'open',      3120.75),
(6, 103, '2026-06-12 08:10:00', 'shipped',   2750.00);
```

### Reference solution

```sql
CREATE INDEX idx_orders_open_customer_placed
ON orders (customer_id, placed_at)
WHERE status = 'open';
```

### Expected output

```
CREATE INDEX
           index_name            |    indexed_columns     | is_partial 
---------------------------------+------------------------+------------
 idx_orders_open_customer_placed | customer_id, placed_at | t
(1 row)
```
