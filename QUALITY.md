# Quality measurements

Measured on the original AI-drafted bookings feature (Draft) and on the code after Labs 1 to 5 (Now).

| Measure | Draft | Now |
|---|---|---|
| Ruff lint findings | 1 | 0 |
| Files needing reformatting | 8 | 0 |
| Complexity of `book()` (radon cc) | 4 (A) | 7 (B) |
| Maintainability index of `bookings.py` (radon mi) | 68.00 | 64.23 |
| Test coverage of `app` | 87% | 90% |
| Mutation score of booking rules | 6 of 16 | 16 of 16 |
| Open defect issues | 8 | 0 |

## Interpretation

The clearest improvements are in the measures that track defects: all nine defect issues are closed,
each by a pull request with a regression test, and every mutant of the booking rules is now killed.
Coverage barely moved, from 87% to 90%, because the draft's tests already ran almost every line; they
just did not check the results, which the mutation score exposed and coverage could not. Complexity
and maintainability actually got slightly worse, because `book()` now does the checks the draft left
out (one booking per user, no past events, a non-numeric party size), so a "better" score on the draft
partly reflected missing requirements. The draft had a good complexity grade and high coverage yet
contained eight defects, including three security flaws, so these measures describe the shape of the
code, not whether it is correct: they are useful alongside requirements-based tests and review, never
instead of them.

## Release recommendation

**Can we release bookings on Monday? Yes, with one condition.**

**Evidence.** All nine defects found by inspection and scanning are fixed through pull requests,
each with a regression test that failed before the fix. That includes SQL injection, cancelling
other users' bookings, XSS in notes and a vulnerable dependency. Every mutant of the booking rules
is killed, Bandit and pip-audit are clean, and the CI gate blocks any change that breaks a test,
drops coverage below 85% or fails a scan, as I showed with a deliberately reintroduced defect.

**Condition.** `SECRET_KEY` must be set in production. The code falls back to a development value,
which would let anyone forge a session.

**Residual risks.** Capacity and one booking per user are checked in code, not enforced by the
database, so two simultaneous bookings could both pass and overbook an event. At our traffic this
is unlikely, so I accept it for now and recommend a database constraint next.

**Limits of the evidence.** My tests send one request at a time, so they say nothing about load or
simultaneous bookings. I have not tested accessibility, and mutation testing covered only the
booking rules.
