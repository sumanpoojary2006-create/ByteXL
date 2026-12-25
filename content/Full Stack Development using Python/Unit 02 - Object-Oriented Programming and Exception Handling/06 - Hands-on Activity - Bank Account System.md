## The brief from the campus bank branch

A bank branch on a college campus wants a small prototype of its savings-account logic before the IT team builds the real system. The prototype must model one account at a time, accept deposits and withdrawals, keep a record of every successful transaction, and refuse any withdrawal larger than the available balance with a clear, specific error rather than letting the balance go negative.

![The script calls the Account methods and catches the exception when a withdrawal fails](images/u02-06-bank-lab-flow.png)

> The script calls the Account methods and catches the exception when a withdrawal fails

You will write `bank_account.py`, containing an `Account` class, a custom `InsufficientBalanceError` exception, and a short script at the bottom that runs a fixed sequence of transactions and handles every error it meets. Plan for about two hours.

## What you need before starting

| Requirement | How to check |
|---|---|
| Python 3.10 or later | `python --version` |
| A code editor | You can create and save `bank_account.py` |

Only built-in Python is used. No imports are needed.

## Part 1: The exception class

Define `InsufficientBalanceError`, inheriting from `Exception`. It must:

- take two arguments when raised: `balance` (the balance at the time) and `requested` (the amount the customer tried to withdraw);
- store both as attributes with those names, plus a third attribute `shortfall` equal to `requested - balance`;
- pass this exact message to `Exception` through `super().__init__(...)`, with both amounts formatted to two decimal places:

```text
Insufficient balance: requested Rs 5000.00, available Rs 3200.00
```

Checkpoint: `e = InsufficientBalanceError(3200, 5000)` gives `str(e)` equal to the message above and `e.shortfall` equal to `1800`.

## Part 2: The Account class

Write `Account` with the following behaviour. The method names, attribute names and messages are fixed, because the branch's test script will call them.

| Member | Behaviour |
|---|---|
| `__init__(self, number, holder, opening_balance=0)` | Stores `number`, `holder` and `balance`. Creates an empty list `transactions`. Raises `ValueError("Opening balance cannot be negative")` if `opening_balance` is below zero. If `opening_balance` is above zero, records it as the first transaction. |
| `deposit(self, amount)` | Raises `ValueError("Deposit amount must be positive")` if `amount` is not greater than zero. Otherwise adds it to the balance, records the transaction and returns the new balance. |
| `withdraw(self, amount)` | Raises `ValueError("Withdrawal amount must be positive")` if `amount` is not greater than zero. Raises `InsufficientBalanceError(self.balance, amount)` if `amount` is greater than the balance. Otherwise subtracts it, records the transaction and returns the new balance. |
| `statement(self)` | Returns a multi-line string: a header line, then one line per transaction, then a closing balance line (layout below). It must not print. |
| `__str__(self)` | Returns `Account <number> (<holder>): Rs <balance>` with the balance to two decimal places. |

Each entry in `transactions` is a tuple `(kind, amount, balance_after)`, where `kind` is `"OPEN"`, `"DEP"` or `"WDR"`. Only successful operations are recorded; a refused deposit or withdrawal leaves both the balance and the transaction list unchanged.

A withdrawal of exactly the full balance is allowed and leaves the balance at zero.

The statement layout, with placeholder values:

```text
Statement for <holder> (<number>)
OPEN       N.NN       N.NN
DEP        N.NN       N.NN
WDR        N.NN       N.NN
Closing balance: Rs N.NN
```

The kind is left-aligned in 5 characters, and each amount and running balance is right-aligned in 11 characters with two decimal places.

Checkpoints:

| Code | Expected |
|---|---|
| `a = Account("SB1001", "Meera Rao", 500)` then `str(a)` | `'Account SB1001 (Meera Rao): Rs 500.00'` |
| `a.deposit(250)` | `750` |
| `a.transactions` | `[('OPEN', 500, 500), ('DEP', 250, 750)]` |
| `Account("SB1002", "Kiran", -10)` | Raises `ValueError` |

## Part 3: The transaction script

Below the class, write a script that creates one account and runs this exact sequence of operations, in this order:

| Step | Operation |
|---|---|
| 1 | Open account `SB2045` for `Arjun Nair` with an opening balance of 2000 |
| 2 | Deposit 1500 |
| 3 | Withdraw 800 |
| 4 | Withdraw 5000 |
| 5 | Deposit -300 |
| 6 | Deposit 450 |
| 7 | Withdraw 0 |
| 8 | Withdraw the entire current balance |
| 9 | Withdraw 1 |

Rules for the script:

- Each step is wrapped in its own `try`. Steps that fail must not stop the script; the next step still runs.
- `InsufficientBalanceError` is handled in its own `except` clause, which prints `Step N refused: <message> (short by Rs X.XX)` using the exception's `shortfall` attribute.
- `ValueError` is handled in a separate clause, which prints `Step N invalid: <message>`.
- A successful step prints `Step N ok: balance Rs X.XX`.
- Step 8 must read the current balance from the account object rather than using a number you worked out by hand.
- After step 9, print the account (using `__str__`) and then its statement.

Checkpoints for the script: steps 1, 2, 3, 6 and 8 succeed, steps 5 and 7 are reported as invalid, and steps 4 and 9 are reported as refused. The statement has exactly 5 transaction lines.

## What to submit

- `bank_account.py`, which runs with `python bank_account.py` and prints the step results, the account line and the statement.
- `output.txt`, the program's output, saved with `python bank_account.py > output.txt`.
