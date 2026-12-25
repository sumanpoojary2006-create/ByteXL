# Unit 4 - Data Persistence, Integrity, and Migrations - MCQ

**Course:** Backend Development with FastAPI
**Title pattern:** `FastAPI - MCQ - U.S.Q`
**Set 1 (questions 1 to 10) is the upload set.** It covers all 9 subtopics of chapter 4.1.
**Set 2 (questions 11 to 30) is the reserve bank.**

> **Scope note.** This set covers **chapter 4.1 only**. Chapters 4.2 (Relationships and Data Modeling), 4.3 (Transactions and Concurrency), 4.4 (Database Migrations with Alembic) and 4.5 (Building Backends with MongoDB) have no lessons authored yet, so their 29 subtopics are deliberately not examined here. Extend this file once those chapters exist.

## Subtopic coverage in the upload set

| Subtopic | Covered by |
| --- | --- |
| `postgresql-for-backend-applications` | 4.1.1 |
| `keys-and-constraints` | 4.1.2 |
| `orm-fundamentals` | 4.1.3 |
| `sqlalchemy-2x-models` | 4.1.4 |
| `engines-and-sessions` | 4.1.5 |
| `database-sessions-in-fastapi` | 4.1.6 |
| `database-crud-with-sqlalchemy` | 4.1.7, 4.1.10 |
| `sqlalchemy-queries` | 4.1.8, 4.1.10 |
| `sql-and-the-orm` | 4.1.9 |

## Question type mix

No question in this set asks "what will the code print". The types used are: enforcement-boundary reasoning, constraint-selection, schema-drift diagnosis, nullability inference, pool-exhaustion prediction, teardown-guarantee reasoning, primary-key-timing reasoning, generated-SQL comparison, injection fault attribution, and destructive-scope judgement.

**Every technical claim in this set was verified against PostgreSQL 16 and SQLAlchemy 2.0.**

---

# Set 1

## FastAPI - MCQ - 4.1.1

**description**
A canteen service declares `price_rupees INTEGER NOT NULL` on its `dishes` table. All inserts have so far gone through a FastAPI route whose Pydantic model also marks the price as required. A new nightly reconciliation script is added that connects to the database directly and inserts rows without going anywhere near the application or its models.

One night the script builds a row with no price and attempts to insert it. What happens?

- **option1** The row is inserted, because required fields are enforced by the Pydantic model
- **option2** PostgreSQL refuses the row, since the constraint belongs to the table
- **option3** The row is inserted with the price silently defaulted to zero by PostgreSQL
- **option4** The row is refused only because the script happens to use the same ORM as the app

**answer** 2
**difficulty** easy
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** postgresql-for-backend-applications

**explanation**
A `NOT NULL` constraint is part of the table's own definition, so PostgreSQL checks it for every insert regardless of which program, language, or library issued it. Pydantic validation only runs for requests that actually reach the FastAPI route, which is precisely why it cannot protect a table from a script, a migration, or a colleague at a `psql` prompt. This is the whole argument for putting a rule the data must always satisfy into the schema rather than trusting every future code path to remember it.

## FastAPI - MCQ - 4.1.2

**description**
A `students` table declares `roll_number TEXT UNIQUE`. During a bulk import, two separate student rows are created for students whose roll numbers have not been issued yet, so both rows carry `NULL` in that column.

What happens to the second of those two rows?

- **option1** It is accepted, but silently overwrites the first row that held NULL
- **option2** It is rejected, because a UNIQUE column may hold each value only once
- **option3** It is accepted, since NULL never compares equal to NULL
- **option4** It is rejected, because a UNIQUE column refuses NULL entirely

**answer** 3
**difficulty** hard
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** keys-and-constraints

**explanation**
Uniqueness is decided by comparison, and in SQL a comparison against NULL yields unknown rather than true, so the database cannot conclude that two NULLs are the same value and admits both. A `UNIQUE` constraint therefore does not mean "at most one row lacks this value," which is a common and expensive surprise on any column meant to be an identifier. When a column must be both unique and always present, `UNIQUE` has to be paired with `NOT NULL`, or made the primary key, which carries both guarantees by definition.

## FastAPI - MCQ - 4.1.3

**description**
A service maps rows to objects by hand: a `SELECT id, name, price_rupees FROM dishes` and a dataclass constructed from the returned tuple by position. A colleague adds an `is_vegetarian` column to the table with an `ALTER TABLE`, for a feature in a different part of the codebase.

What happens to the hand-written mapping function afterward?

- **option1** It begins raising an error on its next call, because the row is now wider
- **option2** It keeps running normally, returning objects that silently lack the new column
- **option3** It picks the new column up automatically, since the dataclass adapts to the row
- **option4** The `ALTER TABLE` itself is refused while code depending on the table is deployed

**answer** 2
**difficulty** medium
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** orm-fundamentals

**explanation**
The query names its three columns explicitly and the dataclass declares the same three fields, so neither notices that a fourth now exists; the function succeeds exactly as before and every object it returns is quietly missing data the table holds. Nothing fails loudly, which is what makes this drift expensive: it is discovered later, by whoever assumes the field is there. An ORM closes this specific gap by generating the query from the model, so the two cannot disagree without somebody editing the one place they are both declared.

## FastAPI - MCQ - 4.1.4

**description**
A SQLAlchemy 2.x model declares two string columns with no other arguments:

```python
class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]
    nickname: Mapped[str | None]
```

What nullability do `email` and `nickname` receive in the created table?

- **option1** Neither is fixed at creation, since nullability is decided per insert
- **option2** Both become nullable, unless `mapped_column(nullable=False)` is passed explicitly
- **option3** Both become NOT NULL, unless each is given a default value
- **option4** `email` becomes NOT NULL and `nickname` becomes nullable, from the annotations alone

**answer** 4
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-2x-models

**explanation**
SQLAlchemy 2.x reads the type annotation itself to decide nullability: a bare `Mapped[str]` produces a `NOT NULL` column, while `Mapped[str | None]` produces a nullable one, with no extra arguments required in either case. This is what makes a modern declarative model readable as a schema, since the Python type and the database constraint state the same thing once. Passing `nullable=` explicitly is still possible, but it is an override rather than the only way to express the difference.

## FastAPI - MCQ - 4.1.5

**description**
An engine is created with `pool_size=2`, `max_overflow=0` and `pool_timeout=1`. Two connections are opened and deliberately held open. A third piece of code then calls `engine.connect()`.

What happens to that third call?

- **option1** It returns `None`, which the caller is expected to check for
- **option2** It opens a third connection anyway, since `pool_size` is only advisory
- **option3** It blocks indefinitely until one of the first two is released
- **option4** It waits for the configured timeout and then raises, since the pool is full

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** data-persistence-integrity-and-migrations
**subTopics** engines-and-sessions

**explanation**
`pool_size=2` with `max_overflow=0` is a hard ceiling of two real connections, so a third request has nothing to hand out and waits for one to come back. `pool_timeout` bounds that wait, and when it expires SQLAlchemy raises rather than hanging forever, which is deliberate: a request stuck indefinitely on a connection that may never be released is harder to diagnose than one that fails with a clear error. This is the failure mode any leaked connection eventually produces, since a pool that is never replenished drains to exactly this state.

## FastAPI - MCQ - 4.1.6

**description**
A FastAPI application obtains its database session through a dependency written with `yield`, where the session is created before the `yield` and closed inside a `finally` block after it. A route depending on that session raises `HTTPException(404)` before touching the database at all.

What happens to the session?

- **option1** It is closed, because a `finally` block runs whether the route returned or raised
- **option2** It is left open, because raising prevents the code after `yield` from running
- **option3** It is closed only on the paths where the route returns a response normally
- **option4** It is closed twice, once for the exception and once for the response

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** database-sessions-in-fastapi

**explanation**
FastAPI runs the portion of a yield dependency after the `yield` once the request is finished, and a `finally` block runs regardless of whether the body above it completed or raised, so the session is returned either way. That guarantee is the entire reason for the `finally`: in a real service most requests that fail do so through ordinary refusals, a 404, a validation error, a business rule, and a teardown that only covered the success path would leak a connection on every one of them.

## FastAPI - MCQ - 4.1.7

**description**
A handler constructs a model instance and adds it to the session, then reads its primary key before committing:

```python
dish = Dish(name="Paneer Thali", price_rupees=120)
session.add(dish)
print(dish.id)
```

What does `dish.id` hold at that point?

- **option1** `1`, assigned by SQLAlchemy when the object was constructed
- **option2** `None`, because the database has not yet been asked to assign a key
- **option3** `0`, the default value for an unset integer column
- **option4** Nothing readable, since accessing it before commit raises

**answer** 2
**difficulty** medium
**bloomTaxonomy** apply
**topics** data-persistence-integrity-and-migrations
**subTopics** database-crud-with-sqlalchemy

**explanation**
A `SERIAL` or identity primary key is generated by PostgreSQL, not by Python, so nothing can know the value until the insert actually reaches the database; `session.add` only stages the object as pending. After `session.commit()` the same object's `id` is populated in place, which is why the attribute is worth reading after the commit rather than before. Reading it early does not raise; it simply returns `None`, which is exactly what makes the mistake easy to carry into a response by accident.

## FastAPI - MCQ - 4.1.8

**description**
Two queries are built against the same model, which declares four columns:

```python
whole = select(Dish).where(Dish.price_rupees < 130)
one   = select(Dish.name).where(Dish.price_rupees < 130)
```

How does the SQL sent to PostgreSQL differ between them?

- **option1** The first selects only the primary key; the second selects only `name`
- **option2** They are identical, since both queries filter the same table the same way
- **option3** The first selects all four columns; the second also does, then discards three
- **option4** The first selects all four declared columns; the second selects only `name`

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-queries

**explanation**
`select(Dish)` has to retrieve every column the model declares, because the result is meant to become a complete `Dish` object, while `select(Dish.name)` asks for exactly the one column named and PostgreSQL returns only that. The filtering is identical; what differs is how much data is read, transmitted and materialised. On a handful of rows the difference is invisible, which is why habitually reaching for the whole model is easy, and why printing a statement to see the SQL it actually produces is a cheap check before a query reaches a large table.

## FastAPI - MCQ - 4.1.9

**description**
A search feature builds its query by formatting the search term into the SQL string directly:

```python
sql = f"SELECT name FROM students WHERE name = '{search}'"
```

A user submits the search term `Ravi' OR '1'='1` into the box.

What does the query return, and why?

- **option1** No rows, since no student is actually named `Ravi' OR '1'='1`
- **option2** Every row, since the injected quote closes the literal and leaves an always-true test
- **option3** An error, since the unbalanced quotation marks make the statement invalid
- **option4** Only Ravi's row, since the leading part of the term still matches his name

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** sql-and-the-orm

**explanation**
The single quote inside the submitted value terminates the string literal the f-string was building, so what PostgreSQL receives is `WHERE name = 'Ravi' OR '1'='1'`, and the trailing comparison is true for every row, which disables the filter entirely. The value was never treated as data because it was pasted into the command before the database ever saw it. Passing the identical string as a bound parameter keeps it a value no matter what characters it contains, and correctly returns nothing, since no student bears that name.

## FastAPI - MCQ - 4.1.10

**description**
A cleanup script means to remove the single cancelled order from a table holding three rows, but the `where()` clause is left off during a rushed edit:

```python
session.execute(delete(Order))
rows = session.scalars(select(Order)).all()
```

The count is checked before any commit. What does `rows` contain, and what is still recoverable?

- **option1** All three rows, since a delete has no effect until it is committed
- **option2** Nothing, though a rollback before commit would restore all three rows
- **option3** Nothing, and the deletion is already permanent regardless of rollback
- **option4** Two rows, since a bare `delete()` removes only the first match

**answer** 2
**difficulty** hard
**bloomTaxonomy** evaluate
**topics** data-persistence-integrity-and-migrations
**subTopics** database-crud-with-sqlalchemy, sqlalchemy-queries

**explanation**
A `delete()` with no `where()` matches every row, and the statement takes effect inside the open transaction immediately, so a query issued from that same session already sees an empty table even though nothing has been committed. `session.rollback()` at that point discards the whole transaction and brings all three rows back, which is a genuine safety net but only while the mistake is caught before a commit. The real protection is writing the scope into the statement from the start, since a destructive command run outside a transaction has no equivalent undo.

---

# Set 2

## FastAPI - MCQ - 4.2.11

**description**
Two ways of passing a dish name into a query are compared:

```python
cur.execute("SELECT * FROM dishes WHERE name = %s", (name,))
cur.execute(f"SELECT * FROM dishes WHERE name = '{name}'")
```

What is the essential difference in what reaches PostgreSQL?

- **option1** The first escapes quotation marks in Python before sending one combined string
- **option2** The first is faster, but both send the same finished command to the server
- **option3** The first sends command and value separately; the second sends one string
- **option4** Both send the value separately, differing only in the placeholder syntax used

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** postgresql-for-backend-applications

**explanation**
A parameterised query travels as a statement plus a set of values that the driver and server keep distinct, so a value can never be read as part of the command's structure no matter what it contains. The f-string version has already merged the two into one string before the database is involved, at which point nothing downstream can tell which characters were meant as data. The distinction is structural rather than a matter of escaping carefully, which is why the parameterised form is the default worth using even for values that look harmless.

## FastAPI - MCQ - 4.2.12

**description**
An order model validates `quantity` with Pydantic's `Field(ge=1)`, and the `orders` table separately declares `CHECK (quantity > 0)`. A reviewer argues the database constraint is redundant and should be dropped.

Which response is best supported?

- **option1** Drop it, since a CHECK constraint cannot express a lower bound reliably
- **option2** Drop it, since Pydantic already rejects the same values before they are stored
- **option3** Keep it, since it is the only check that applies to writes not made through the route
- **option4** Keep it, since Pydantic constraints stop applying once a model is reused

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** data-persistence-integrity-and-migrations
**subTopics** keys-and-constraints

**explanation**
The two checks look redundant only if every write forever comes through that one route, which is not true of any application that also has migrations, admin scripts, background jobs or a second service. Pydantic runs close to the request and produces a clear, field-level error a client can act on; the constraint runs close to the data and is the guarantee that survives a bug or a code path nobody anticipated. They are complementary layers, and the fact that a CHECK expresses a lower bound perfectly well is not in dispute.

## FastAPI - MCQ - 4.2.13

**description**
An `orders` table declares `student_id INTEGER NOT NULL REFERENCES students(id)`. A request attempts to create an order whose `student_id` is `9999`, and no student with that id exists.

What does PostgreSQL do?

- **option1** Refuses the insert with a not-null violation, since 9999 resolves to nothing
- **option2** Accepts the insert and stores the order with a dangling reference to nothing
- **option3** Accepts the insert and creates a placeholder student row with id 9999
- **option4** Refuses the insert with a foreign key violation, since the referenced row is absent

**answer** 4
**difficulty** easy
**bloomTaxonomy** remember
**topics** data-persistence-integrity-and-migrations
**subTopics** keys-and-constraints

**explanation**
A foreign key is a promise that the value in this column corresponds to a real primary key in the referenced table, and the database enforces it on every insert and update, refusing anything that would leave a reference pointing at a row that does not exist. That is precisely the guarantee that prevents orphaned records from accumulating quietly. The value 9999 is present and non-null, so the failure is a foreign key violation rather than a not-null one, and nothing is created on the caller's behalf to make the reference valid.

## FastAPI - MCQ - 4.2.14

**description**
A team adopting an ORM lists the benefits: models declared once, queries generated from them, and rows mapped to objects without hand-written translation.

Which cost should they weigh alongside those benefits?

- **option1** A convenient-looking call can generate SQL that performs far worse than it reads
- **option2** An ORM cannot express filtering or ordering, so raw SQL is still needed for both
- **option3** An ORM prevents the use of database constraints, which must move into Python
- **option4** An ORM requires every table to be rewritten whenever a column is added

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** data-persistence-integrity-and-migrations
**subTopics** orm-fundamentals

**explanation**
The genuine trade-off an ORM introduces is distance: a short, readable expression can turn into a query that reads more data or issues more round trips than its appearance suggests, and the abstraction is exactly what makes that easy to miss. Filtering and ordering are well covered by the query builder, constraints continue to live in the schema where they belong, and adding a column is a model edit plus a migration rather than a rewrite. Only the first names a real cost worth managing.

## FastAPI - MCQ - 4.2.15

**description**
A developer defines three declarative models inheriting from a shared `Base`, then calls `Base.metadata.create_all(engine)` against an empty database.

What does that call actually do?

- **option1** Creates the tables and additionally inserts one placeholder row into each
- **option2** Verifies that tables already exist and raises if any of them are missing
- **option3** Loads existing tables from the database and generates model classes from them
- **option4** Issues the `CREATE TABLE` statements matching the models that inherit from `Base`

**answer** 4
**difficulty** easy
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-2x-models

**explanation**
Every model inheriting from a declarative base registers itself in that base's metadata, and `create_all` walks that collection and emits the matching `CREATE TABLE` statements, which is what replaces the hand-written DDL used before an ORM was introduced. It generates schema from models rather than the reverse, and it creates nothing beyond the tables themselves. In a real project this convenience is eventually superseded by migrations, which can evolve an existing schema rather than only create a fresh one.

## FastAPI - MCQ - 4.2.16

**description**
A model declares `is_vegetarian: Mapped[bool] = mapped_column(default=True)`. A row is inserted by constructing the model without mentioning that field at all, then committing.

What value does the stored row carry?

- **option1** `True`, applied by SQLAlchemy when the insert is issued
- **option2** `None`, since the field was never assigned before the commit
- **option3** `False`, the standard default for an unset boolean column
- **option4** Nothing, since omitting a field with a default refuses the insert

**answer** 1
**difficulty** easy
**bloomTaxonomy** apply
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-2x-models

**explanation**
A `default=` on `mapped_column` supplies the value at insert time for any row that does not set the attribute explicitly, so the committed row carries `True` and the in-memory object reflects it afterward. This is what makes a model a complete statement of a row's shape: the columns, their types, their nullability and the values that apply when a caller says nothing. Omitting a field that has a default is ordinary and expected rather than an error.

## FastAPI - MCQ - 4.2.17

**description**
A module calls `create_engine(...)` at import time. The database server happens to be completely unreachable at that moment, and no query is issued until much later.

What happens at the moment `create_engine` is called?

- **option1** It opens the full pool at once, so the pool is ready before any request arrives
- **option2** It raises immediately, because the engine verifies the server on construction
- **option3** Nothing connects, because an engine opens connections only when one is first needed
- **option4** It opens exactly one connection to confirm the credentials are usable

**answer** 3
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** engines-and-sessions

**explanation**
`create_engine` builds a configured factory and nothing more; the first real connection is opened when something actually asks for one, which is why an unreachable server produces no error at import time and a very clear one at the first query. This laziness is convenient for module-level engines and for tests, and it also explains why a misconfigured connection string can pass startup and fail only once traffic arrives, which is worth knowing when reading a stack trace that appears later than expected.

## FastAPI - MCQ - 4.2.18

**description**
An application creates one engine at startup. Each request creates its own `Session` bound to that engine, runs a query, and closes the session at the end of the request.

What is the relationship between those sessions and the engine's connections?

- **option1** Each session borrows a connection from the shared pool and returns it when it closes
- **option2** Each session opens its own new connection, bypassing the engine's pool entirely
- **option3** All sessions share one connection, which is why they must run strictly in turn
- **option4** Sessions and connections are the same object under two different names

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** engines-and-sessions

**explanation**
A session is a unit-of-work object that tracks which instances have been loaded or changed; it needs a connection only while it is actually talking to the database, and it takes one from the engine's pool for that purpose and gives it back when it ends. That separation is what lets many short-lived sessions run against a small, fixed set of real connections. It is also why a session that is never closed holds a pooled connection hostage, and why a pool sized below real concurrency shows up as waiting rather than as an obvious error.

## FastAPI - MCQ - 4.2.19

**description**
Two concurrent requests both depend on the same `get_db` yield dependency and both perform writes. A developer worries the two requests will interfere with each other through a shared session.

What is actually true?

- **option1** The second request waits until the first has finished with the shared session
- **option2** Both share one session, so their pending changes are committed together
- **option3** Both share one session, but SQLAlchemy isolates their changes automatically
- **option4** Each request resolves the dependency separately and receives its own session

**answer** 4
**difficulty** medium
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** database-sessions-in-fastapi

**explanation**
FastAPI resolves dependencies per request, so `get_db` runs once for each incoming request and each one gets a fresh session with its own identity map and its own pending changes, which is exactly the isolation the pattern is meant to provide. Sharing one session across concurrent requests would be a serious defect, letting one request commit another's half-finished work, which is the same class of cross-request state bug that makes a cached "current user" dangerous. The per-request scope is what prevents it.

## FastAPI - MCQ - 4.2.20

**description**
A session dependency is written with `return` rather than `yield`, so it creates a session, hands it to the route, and has no code that runs after the request finishes. Three ordinary requests all return `200`.

What has actually happened after those three requests?

- **option1** Three sessions were never closed, so three pooled connections remain checked out
- **option2** Nothing is wrong, since a session that is no longer referenced closes itself
- **option3** The three requests failed silently despite reporting a successful status code
- **option4** Only the third session leaked, since the earlier two were reclaimed in turn

**answer** 1
**difficulty** hard
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** database-sessions-in-fastapi

**explanation**
Using `return` gives FastAPI no teardown step to run, so nothing closes the session or returns its connection, and each successful request quietly removes one connection from a pool of fixed size. Every response was genuinely correct, which is what makes this so hard to catch: the symptom is not a failed request but a pool that drains until some later request cannot get a connection at all. Success and release are separate things, and only `yield` with a `finally` guarantees the second.

## FastAPI - MCQ - 4.2.21

**description**
Two ways of fetching a single order by its primary key are compared: `session.get(Order, 4471)` and a `select(Order).where(Order.id == 4471)` executed and reduced to one result.

Which statement about `session.get` is accurate?

- **option1** It looks the row up by identity and can return it without a query if already loaded
- **option2** It is a thin alias for the `select` form and always issues the identical query
- **option3** It raises when no row matches, where the `select` form returns `None`
- **option4** It works only on tables whose primary key column is literally named `id`

**answer** 1
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** database-crud-with-sqlalchemy

**explanation**
`session.get` is a lookup by primary key, and because the session already tracks the objects it has loaded, it can return an instance from that identity map without going back to the database at all. Both forms return `None` when nothing matches rather than raising, and neither cares what the primary key column is called, only that it is the primary key. The distinction is worth knowing when reading code that mixes the two, since the more specific call also states the intent more clearly.

## FastAPI - MCQ - 4.2.22

**description**
An order is loaded from the database, its `status` attribute is reassigned in Python, and `session.commit()` is called. No update statement appears anywhere in the code.

What causes the change to reach the database?

- **option1** Nothing does; an explicit `update()` statement is required for the change to persist
- **option2** The session tracks the loaded object and emits the update itself on commit
- **option3** The assignment writes through to the database immediately, before the commit
- **option4** The commit rewrites every row the session has loaded, changed or not

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** database-crud-with-sqlalchemy

**explanation**
An object loaded through a session stays tracked by it, so SQLAlchemy can compare its current attributes against what was originally loaded and generate an update for exactly the columns that changed when the transaction is committed. This is why updating usually looks like ordinary attribute assignment rather than a distinct statement. The assignment itself does not touch the database, and unchanged rows are left alone rather than rewritten wholesale.

## FastAPI - MCQ - 4.2.23

**description**
Inside one session, several rows are inserted and one existing row is updated. Before any commit, `session.rollback()` is called.

What is the state of the database afterward?

- **option1** Unchanged, but the session becomes unusable and a new one must be created
- **option2** The inserts are discarded but the update has already been written and remains
- **option3** All the changes remain, since a rollback only affects the in-memory objects
- **option4** Unchanged, since rolling back discards every pending change in the transaction

**answer** 4
**difficulty** medium
**bloomTaxonomy** apply
**topics** data-persistence-integrity-and-migrations
**subTopics** database-crud-with-sqlalchemy

**explanation**
Everything staged in a session belongs to one open transaction, so a rollback abandons the whole set together, inserts and updates alike, and the database is left exactly as it was before the work began. That all-or-nothing property is what makes a transaction the right unit for a multi-step operation, and it is why catching a mistake before a commit is genuinely recoverable. The session itself remains usable for further work after the rollback.

## FastAPI - MCQ - 4.2.24

**description**
A query matching no rows is executed twice, once reduced with `.first()` and once with `.all()`.

What does each call return?

- **option1** Both raise, since a query matching nothing has no result to reduce
- **option2** Both return `None`, since there is no matching row to build a result from
- **option3** `.first()` returns `None` and `.all()` returns an empty list
- **option4** `.first()` raises and `.all()` returns an empty list

**answer** 3
**difficulty** easy
**bloomTaxonomy** remember
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-queries

**explanation**
`.first()` asks for a single result and answers `None` when there is not one, while `.all()` asks for a collection and answers with an empty list, each returning the natural empty value for the shape it promises. Neither treats an empty match as exceptional, which is the behaviour a route wants: a lookup that finds nothing is an ordinary outcome to turn into a 404, not an error to catch. Knowing which empty value to expect is what keeps that check correct.

## FastAPI - MCQ - 4.2.25

**description**
A query is written with two conditions passed to a single call:

```python
select(Dish).where(Dish.is_vegetarian == True, Dish.price_rupees < 130)
```

How are those two conditions combined in the generated SQL?

- **option1** With `AND`, so a row must satisfy both conditions to be returned
- **option2** With `OR`, so a row satisfying either condition is returned
- **option3** Only the first is applied, since `where` accepts a single condition
- **option4** Only the last is applied, since each condition replaces the previous one

**answer** 1
**difficulty** easy
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-queries

**explanation**
Multiple conditions passed to `where`, or supplied through repeated `.where()` calls, are joined with `AND`, so the result is the rows satisfying all of them, which is the common case and therefore the sensible default. Expressing an `OR` requires saying so explicitly with `or_`, precisely so that the more permissive combination is never produced by accident. Neither condition is silently dropped or overwritten.

## FastAPI - MCQ - 4.2.26

**description**
Two ways of finding the single cheapest dish are compared. One is `select(Dish).order_by(Dish.price_rupees).limit(1)` reduced with `.first()`. The other fetches every dish and picks the minimum in Python.

Why is the first preferable as the table grows?

- **option1** The second cannot express a minimum, so it needs a separate aggregate query
- **option2** The second returns a different answer, since Python and SQL order values differently
- **option3** The database sorts and returns one row, rather than sending every row to be discarded
- **option4** The first avoids a transaction, while the second requires one to read consistently

**answer** 3
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** data-persistence-integrity-and-migrations
**subTopics** sqlalchemy-queries

**explanation**
Pushing the ordering and the limit into the query means PostgreSQL does the work and returns exactly one row, while the Python version transfers the whole table across the connection and materialises it only to throw nearly all of it away, a cost that grows with every row added. Both approaches produce the same answer, and Python is perfectly capable of finding a minimum; the difference is entirely in how much data has to move to get it.

## FastAPI - MCQ - 4.2.27

**description**
A reporting query is genuinely easier to express as raw SQL, and the developer wants to filter it by a value supplied in the request.

Which approach keeps the raw SQL safe?

- **option1** Avoid raw SQL entirely, since `text()` cannot accept parameters of any kind
- **option2** Use `text()` with an f-string, after checking the value for quotation marks
- **option3** Use `text()` with a named placeholder and pass the value in a parameter dictionary
- **option4** Use `text()` with an f-string, since values that reach a route are already validated

**answer** 3
**difficulty** medium
**bloomTaxonomy** apply
**topics** data-persistence-integrity-and-migrations
**subTopics** sql-and-the-orm

**explanation**
`text()` supports bound parameters through named placeholders filled from a dictionary, which keeps the value separate from the command exactly as the driver's own placeholders do, so raw SQL is entirely compatible with writing safe queries. The rule is not to avoid raw SQL, which is genuinely the better tool for some reporting and database-specific work, but never to build the statement by formatting input into it. Screening for quotation marks is a fragile substitute for a mechanism that removes the problem outright.

## FastAPI - MCQ - 4.2.28

**description**
A colleague asks why every `select().where(Model.field == user_input)` in the codebase is safe from injection even though nobody wrote an escaping step.

What is the accurate explanation?

- **option1** SQLAlchemy scans the value for dangerous characters and escapes them before sending
- **option2** The comparison builds an expression object, and the value travels as a bound parameter
- **option3** The ORM rejects any value containing a quotation mark before building the query
- **option4** Values are safe because Pydantic validated them before the query was constructed

**answer** 2
**difficulty** hard
**bloomTaxonomy** analyze
**topics** data-persistence-integrity-and-migrations
**subTopics** sql-and-the-orm

**explanation**
`Model.field == value` does not produce a string at all; it produces an expression that the compiler turns into a statement containing a placeholder, with the value handed to the driver separately, so there is no point at which the two could be confused. The protection is structural rather than a filtering step, which is why it holds for any value whatsoever, including one full of quotation marks. Pydantic validation is valuable but addresses a different question, whether the value is acceptable, not how it is transmitted.

## FastAPI - MCQ - 4.2.29

**description**
A team is deciding where the authoritative description of a table's columns should live now that they use an ORM: in the model class, in a separate hand-maintained document, or in both.

Which arrangement best avoids the drift that hand-written mapping produced?

- **option1** The model class alone, with queries and table creation generated from it
- **option2** Both, so that the document can be read without opening the source code
- **option3** The document alone, with the model kept deliberately minimal to reduce coupling
- **option4** Neither, since the running database is the only description that is ever current

**answer** 1
**difficulty** medium
**bloomTaxonomy** evaluate
**topics** data-persistence-integrity-and-migrations
**subTopics** orm-fundamentals

**explanation**
Drift happens whenever the same fact is written down in two places that nothing forces to agree, so keeping the model as the single declaration, and generating both the schema and the queries from it, removes the opportunity rather than relying on discipline. A parallel document is exactly the second copy that goes stale, however convenient it is to read. The live database is authoritative about what exists but says nothing about what the application expects, which is what the model is for.

## FastAPI - MCQ - 4.2.30

**description**
An insert is written to obtain the identifier PostgreSQL generated for the new row:

```sql
INSERT INTO dishes (name, price_rupees) VALUES (%s, %s) RETURNING id
```

What does the `RETURNING` clause accomplish here?

- **option1** It causes the insert to be committed immediately rather than staying pending
- **option2** It sends the generated id back with the insert, avoiding a second query to find it
- **option3** It returns the number of rows affected, which the caller reads as the new id
- **option4** It reserves an id in advance so the application can choose it before inserting

**answer** 2
**difficulty** medium
**bloomTaxonomy** understand
**topics** data-persistence-integrity-and-migrations
**subTopics** postgresql-for-backend-applications

**explanation**
A `SERIAL` key is assigned by the database during the insert, so without `RETURNING` the application would have to issue another query to discover it, with all the awkwardness that implies under concurrency. `RETURNING id` asks PostgreSQL to include the generated value in the same round trip, which is both simpler and correct. It has no bearing on when the transaction is committed, and it reports the actual value rather than a row count.
