## The brief from the hostel IT desk

The hostel's room-booking web app has no record of who did what. When a student complains that their room change request vanished, nobody can tell whether it was cancelled, by whom, or when. The IT desk wants a simple activity log: every action a user takes is appended to a text file with a timestamp, and staff can later read the log back and see everything one user did.

![Actions are appended to a log file which is later read and filtered by user](images/u03-07-log-lab-flow.png)

> Actions are appended to a log file which is later read and filtered by user

You will build this as a small module, `activity_log.py`, with functions that write and read the log, plus a script, `main.py`, that uses the module to record a fixed set of actions and answer the IT desk's questions. Plan for about two hours.

## What you need before starting

| Requirement | How to check |
|---|---|
| Python 3.10 or later | `python --version` |
| A project folder with an activated virtual environment | `python -c "import sys; print(sys.prefix)"` ends in `.venv` |

Everything uses the standard library (`datetime`, `pathlib`). Create a `requirements.txt` with `pip freeze > requirements.txt` anyway; with no third-party packages it will be empty, and that is correct.

## The log format

Each action is one line in the file `activity.log`, with three fields separated by `" | "` (space, vertical bar, space):

```text
2026-11-20 09:15:02 | meera_k | login
2026-11-20 09:16:40 | meera_k | requested room change B-214 -> C-108
```

- The timestamp is in the format `%Y-%m-%d %H:%M:%S`.
- The username is stored in lower case with surrounding spaces removed.
- The action is free text, stored with surrounding spaces removed. It must not contain a newline or the `|` character.

## Part 1: Writing to the log

In `activity_log.py`, write:

| Function | Behaviour |
|---|---|
| `log_action(path, user, action, when=None)` | Appends one line in the format above to the file at `path`, creating the file if needed. `when` is a `datetime`; if it is `None`, use `datetime.now()`. Raises `ValueError` if the cleaned user or action is empty, or if the action contains `\|` or a newline. Returns the line it wrote, without the trailing newline. |

Rules: open the file in append mode inside a `with` statement, with `encoding="utf-8"`. Never open it in `"w"` mode; the log must only ever grow.

Checkpoint: in a scratch file, `log_action("test.log", "  Meera_K ", " login ", datetime(2026, 11, 20, 9, 15, 2))` returns `'2026-11-20 09:15:02 | meera_k | login'`, and calling it a second time leaves two identical lines in `test.log`. Delete `test.log` afterwards.

## Part 2: Reading the log back

Add:

| Function | Behaviour |
|---|---|
| `read_log(path)` | Returns a tuple `(entries, bad_lines)`. `entries` is a list of dictionaries with keys `"when"` (a `datetime`), `"user"` and `"action"`, in file order. `bad_lines` is a list of the line numbers (starting at 1) of lines that could not be parsed. Blank lines are skipped without being counted as bad. A missing file returns `([], [])`. |
| `filter_by_user(entries, user)` | Returns the entries for that user, matching case-insensitively and ignoring surrounding spaces in the argument. |
| `actions_per_user(entries)` | Returns a dictionary mapping each user to the number of entries they have. |

A line is bad if it does not split into exactly three fields on `" | "`, or if its timestamp does not parse with `strptime`.

## Part 3: The script

In `main.py`, import the functions from your module (`from activity_log import ...`) and put all the script code under `if __name__ == "__main__":`. Delete `activity.log` if it exists from earlier tests, then:

1. Before logging anything, write these three lines to `activity.log` exactly as shown, in append mode. They simulate older entries, including two that were corrupted by a crash:

```text
2026-11-19 22:10:00 | sana.f | logout
2026-11-19 22:1 | dev_p | login
garbled line without separators
```

2. Record these actions by calling `log_action` with the timestamps given (use `datetime(...)` objects, not `now()`):

| Timestamp | User | Action |
|---|---|---|
| 2026-11-20 09:15:02 | `Meera_K` | `login` |
| 2026-11-20 09:16:40 | `meera_k` | `requested room change B-214 -> C-108` |
| 2026-11-20 09:20:11 | `ARJUN.N` | `login` |
| 2026-11-20 09:31:57 | `arjun.n` | `booked laundry slot 18:00` |
| 2026-11-20 10:02:09 | ` meera_k ` | `cancelled room change B-214 -> C-108` |
| 2026-11-20 10:02:30 | `meera_k` | `logout` |
| 2026-11-20 11:45:00 | `sana.f` | `login` |
| 2026-11-20 11:47:12 | `sana.f` | `raised complaint: no hot water, block C` |

3. Try to log one more action for user `dev_p` with the action text `"login | admin"`. Catch the `ValueError`, print `Rejected: <message>` and carry on.

4. Read the log back and print:
   - the number of entries and the bad line numbers;
   - every entry for `Meera_K` (note the capital letters), each as `HH:MM:SS  action`;
   - the actions-per-user dictionary;
   - how long `meera_k` was logged in on 20 November, from her `login` to her `logout`, printed as a `timedelta`.

Checkpoints: `activity.log` has 11 lines after the script runs; `read_log` returns 9 entries and reports exactly 2 bad lines; `dev_p` does not appear in the actions-per-user dictionary.

## What to submit

- `activity_log.py` and `main.py`.
- `activity.log` as produced by one clean run of `main.py`.
- `output.txt`, the output of `python main.py > output.txt`.
- `requirements.txt`.
