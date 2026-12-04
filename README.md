# Evidence summary: Ada Events bookings (Zara)

This README summarises my quality assurance work on the AI-drafted bookings feature. The full
measurements and my release recommendation are in [QUALITY.md](QUALITY.md). The original README for
the labs follows below.

## How I inspected the draft

I read `app/bookings.py` and the two templates against requirements R1 to R7, then worked through an
inspection checklist (requirements, boundaries, input, authorisation, injection, consistency, errors,
maintainability). I confirmed each suspicion in the running app before logging it. I then ran
Bandit and pip-audit, which found the vulnerable dependency (#9) that inspection had missed.

## Defects

| Issue | Defect | Severity | ISO/IEC 25010 | Status | Test that exposes it |
|---|---|---|---|---|---|
| #5 | SQL injection in the bookings filter | Critical | Security | Fixed (PR #14) | `test_bookings_filter_is_not_vulnerable_to_sql_injection` |
| #7 | Users can cancel other people's bookings (R5) | High | Security | Fixed (PR #14) | `test_user_cannot_cancel_someone_elses_booking` |
| #6 | Booking notes shown as HTML: XSS (R6) | High | Security | Fixed (PR #14) | `test_booking_note_is_escaped_for_organiser` |
| #1 | Capacity check allows one extra place (R2) | High | Functional correctness | Fixed (PR #10) | `test_bookings_cannot_exceed_capacity` |
| #3 | More than one booking per user per event (R3) | Medium | Functional correctness | Fixed (PR #11) | `test_user_cannot_book_same_event_twice` |
| #4 | Events that have started can be booked (R4) | Medium | Functional correctness | Fixed (PR #12) | `test_cannot_book_event_that_has_started` |
| #8 | Zero, negative or non-numeric party sizes accepted (R1) | Medium | Reliability | Fixed (PR #13) | `test_zero_places_is_rejected_with_message` |
| #2 | Places left counts bookings, not places (R7) | Medium | Functional correctness | Fixed (PR #15) | `test_places_left_counts_places_not_bookings` |
| #9 | Unused urllib3 with known vulnerabilities | Medium | Security | Fixed (PR #14) | pip-audit in CI |

I fixed the overbooking defect first because it was the worked example and it set up the
test-first pattern, then the security defects, which carry the most risk, then the rest.

## Testing

Every code fix above was preceded by a test that failed, except #8, which was fixed by the
refactoring in Lab 3 and then covered by the new unit tests. #9 is checked by pip-audit in CI. All 38 tests pass, with 90% coverage of `app`. The
booking rules are extracted into plain functions so they can be mutation tested: my tests kill all
16 mutants.

## AI use

I used Copilot Chat to suggest tests for the booking rules (PR #17). They all passed but killed only
6 of 16 mutants: most checked `is not None` instead of the message, one locked in an overbooked event
as correct, and one tested something that is not a requirement. I removed two, strengthened the rest
and added the missing boundary; the reviewed file kills 16 of 16 on its own.

---

## Ada Events: SQA1 practice repository

This repository is for the **Software Quality Assurance labs**. It is a small Flask site where people can browse upcoming events.

A colleague has just added a first draft of a new **bookings** feature, written quickly with an AI coding assistant. Over the labs you will take that feature from draft to production quality, practising the same steps you will use in Assignment 1.

The lab instructions are in the [`labs`](labs/README.md) folder. Start with Lab 0.

## Quick start (GitHub Codespaces)

1. Choose **Code → Codespaces → Create codespace on main**.
2. Wait for setup to finish.
3. Run `uv run flask --app run run --debug` The app opens in a new browser tab (port 5000). If it does not, open the **Ports** tab and click the globe icon next to port 5000.

Seeded users: `alice` (organiser of every event), `bob` and `carol`. All passwords are `password123`.

## Own machine

```bash
uv sync
uv run flask --app run init-db
uv run flask --app run seed
uv run flask --app run run --debug
uv run pytest
```

If you cannot install uv: `python -m venv .venv`, activate it, `pip install -r requirements.txt`, then run the same commands without `uv run`.
