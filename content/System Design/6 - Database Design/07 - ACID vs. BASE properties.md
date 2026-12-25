## Introduction

Rhea's company runs two features that could not be more different in what they need from a database.

A wallet transfer moves money between two accounts, and it must be impossible for the money to leave one account without arriving in the other. A social feed shows recent activity, and if it is a second or two behind, nobody notices and nothing is lost.

The mistake that causes real incidents is applying one answer to both. Teams that treat everything like a wallet transfer build systems that stop serving whenever a region is unreachable. Teams that treat everything like a feed eventually apply the same reasoning to money.

**Definition:** `ACID` describes a set of transaction guarantees a database offers, chiefly atomicity, consistency, isolation, and durability. `BASE` describes an availability-oriented approach that accepts eventual consistency in exchange for continuing to serve during failures and partitions.

![A transfer demanding immediate correctness beside a feed tolerating brief staleness](images/07_intro_rhea_transfer_and_feed.png)

## Atomicity, Demonstrated

Atomicity is the guarantee that a group of writes either all happen or none do. It is easy to state and easy to assume you have when you do not.

Reading the code below: `transfer` wraps two updates in a transaction. The account table carries a `CHECK` constraint forbidding a negative balance, and the second transfer deliberately violates it. Watch the balances after the failure.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE account (
  id      INTEGER PRIMARY KEY,
  owner   TEXT    NOT NULL,
  balance INTEGER NOT NULL CHECK (balance >= 0)
);
INSERT INTO account VALUES (1, 'Asha', 5000), (2, 'Bilal', 300);
""")


def show(label):
    rows = db.execute("SELECT owner, balance FROM account ORDER BY id").fetchall()
    print(label, dict(rows))


def transfer(src, dst, amount):
    try:
        db.execute("BEGIN")
        db.execute("UPDATE account SET balance = balance - ? WHERE id = ?", (amount, src))
        db.execute("UPDATE account SET balance = balance + ? WHERE id = ?", (amount, dst))
        db.commit()
        return "committed"
    except sqlite3.IntegrityError as exc:
        db.rollback()                       # both writes are undone, not just the failing one
        return f"rolled back: {exc}"


show("start:         ")
print("transfer 1200:", transfer(1, 2, 1200))
show("after:         ")
print("transfer 9999:", transfer(2, 1, 9999))
show("after failure: ")
```

```
start:          {'Asha': 5000, 'Bilal': 300}
transfer 1200: committed
after:          {'Asha': 3800, 'Bilal': 1500}
transfer 9999: rolled back: CHECK constraint failed: balance >= 0
after failure:  {'Asha': 3800, 'Bilal': 1500}
```

After the failed transfer the balances are unchanged. Bilal was not debited, and Asha was not credited, even though the second update would have succeeded on its own.

The line doing the work is `db.rollback()`. Without it, the first update would have stood while the second failed, leaving money that had left one account and arrived nowhere. **Wrapping statements in a transaction is not sufficient; the failure path must actually roll back**, and application code that catches an exception and carries on is the usual way atomicity is lost in practice.

## The Four Letters, and Which One Surprises People

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Property</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">What it guarantees</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">The design question it forces</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Atomicity</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">All of a group of writes, or none</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Can partial work escape if this fails halfway?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Consistency</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Declared rules remain true after every transaction</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which invariants are declared to the database rather than assumed?</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Isolation</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Concurrent transactions do not corrupt each other</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Which anomalies does my isolation level actually permit?</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;"><strong>Durability</strong></td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A committed transaction survives a crash</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Committed to memory, to disk, or to another machine?</td>
    </tr>
  </tbody>
</table>

Isolation is the one that surprises people, and it deserves a warning.

Most databases do **not** default to full serialisability, because it is expensive. They default to a weaker level that permits specific anomalies: a value that changes between two reads inside one transaction, or a set of rows that grows when the same query runs twice. These are documented, permitted behaviours rather than bugs.

A great many "impossible" concurrency bugs are an isolation level nobody chose deliberately. Find out what your database's default is, and raise it for the transactions where the anomalies would matter.

## BASE Is a Different Bet, Not a Weaker One

BASE stands for basically available, soft state, eventual consistency, and it is best understood as a deliberate trade rather than a compromise.

Eventual consistency is a real guarantee: replicas converge, given no new writes. What it does not promise is *when*, and a system that cannot state its convergence time in seconds has not specified its behaviour.

The trade is worth making where the alternative is refusing to serve. A feed that shows data two seconds old during a network partition is more useful than one that returns an error, and a view counter that is briefly wrong costs nothing.

![Per-workflow choice between strong guarantees and eventual convergence](images/07_concept_guarantee_per_workflow.png)

The framing that matters: these are lenses applied **per operation**, not labels applied per database. Many modern databases offer both depending on configuration and on the operation. The meaningful question is never which database you use, it is which guarantee a given operation is running under.

## Deciding Per Workflow

1. List each workflow separately. The unit of this decision is an operation, never a whole system.
2. For each, write the invariant that must never be violated, in a sentence a non-engineer would accept.
3. Ask what a user experiences if that invariant is briefly false. "Their feed is a second behind" and "their money is in neither account" are different answers with different verdicts.
4. For anything failing step three, keep the operation inside one transactional boundary, which in practice usually means one database.
5. For the rest, state the acceptable staleness as a number of seconds, and make the interface tell the truth about it rather than pretending the value is current.

Rhea's wallet transfer fails step three, so it stays in one transaction in one database. Her feed passes it, so it can be served from a replica with a stated staleness. Two features, two answers, one system.

## Where Teams Get This Wrong

The most damaging error is assuming that using a database which supports transactions means your operations are transactional. Two separate calls, each committing on its own, provide no atomicity across the pair. This is precisely how a payment is captured while the order it belongs to is never created, and it is invisible until the day something fails between the two.

The second is choosing an isolation level by default rather than by decision, then being surprised by anomalies that level explicitly permits.

The third is treating eventual consistency as a synonym for unreliable, and therefore refusing it everywhere, which produces a system that is unavailable far more often than it needs to be.

## When the Transaction Cannot Span the Work

Everything above assumes the operations can sit inside one transaction, which requires them to be in one database. Once work crosses a boundary, to another service or another store, that assumption fails and no distributed transaction mechanism is likely to be available.

The pattern that replaces it is the **saga**, introduced in the microservices lesson: a sequence of local transactions, each with a compensating action that undoes it if a later step fails. Capture the payment, then reserve stock; if the reservation fails, issue a refund.

Three properties of sagas are worth carrying, because they are what make them harder than transactions.

**Compensation is not rollback.** A refund is a new fact, visible in the ledger, not an erasure. The customer may see a charge and a refund rather than nothing.

**Intermediate states are visible.** Between the payment and the reservation, the system is in a state that a transaction would never expose, and the interface must tell the truth about it rather than pretending the order is complete.

**Compensating actions can themselves fail**, which is why they need retries, idempotency, and eventually a human queue for the cases that exhaust them.

The practical conclusion reinforces the lesson's main argument: identify the small number of operations that genuinely require atomicity and keep those inside one database, precisely so that you do not have to write a saga for them.

![Rhea follows a saga from payment capture to stock reservation and uses a refund, safe retries, and human review when compensation is required](images/07_concept_saga_compensation.png)

## Durability Is a Spectrum

The final letter is treated as binary and is not, which matters whenever the guarantee is being relied on.

A commit may mean the write reached the operating system's buffer, or the disk, or the disk with a flush forced, or a replica in another machine, or a replica in another region. Each is a different promise about which failure it survives, and each costs more latency than the last.

The defaults differ by database and are sometimes weaker than people expect, particularly where a system has been configured for throughput. A commit acknowledged before the data reaches durable storage is faster and can be lost in a power failure, which is an acceptable trade for a metrics table and not for a payment.

The question to ask of any system handling something important: what exactly is guaranteed when a commit returns, and which failure does that survive? Most teams have never checked, and it is a five-minute question with a configuration answer.

## Your Turn

Take three workflows from a system you know: one involving money or ownership, one involving a count or a feed, and one you are genuinely unsure about.

For each, write the invariant, the user-visible consequence of it being briefly false, and the acceptable staleness in seconds. The third workflow is the valuable one, because it forces you to decide something you had left implicit.

Then examine the money one for the trap above. Is the whole operation inside a single transaction, or is it several calls that each commit separately? If it is several, write down what state the system is left in when the second call fails, and who notices.

Finally, find out what isolation level your database uses by default and which anomalies it permits. Most developers have never looked, and the answer explains a category of intermittent bug that is otherwise attributed to bad luck.
