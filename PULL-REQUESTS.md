# Pull request descriptions

Pull request descriptions are stored on GitHub, not in the repository, so Zara's are reproduced here. Each uses the pull request template from Lab 1.

## #10 Reject bookings that exceed capacity

**What this changes:** The capacity check allowed one place too many. It now rejects any booking larger than the places left.
Fixes #1

**How I tested it:** Added a boundary test with two cases: filling the last place (allowed) and one place too many (rejected). The second case failed before the fix and passes after it. Full suite passes.

**AI assistance:** [x] No AI was used for this change

## #11 Allow only one booking per user per event

**What this changes:** A user could book the same event more than once (R3). The second booking is now rejected with a message.
Fixes #3

**How I tested it:** New test books twice as the same user and checks only one booking exists. Failed before the fix, passes after.

**AI assistance:** [x] No AI was used for this change

## #12 Reject bookings for events that have started

**What this changes:** Past events were hidden from the list but could still be booked by URL (R4). The booking route now checks the start time.
Fixes #4

**How I tested it:** New test creates an event 30 days in the past and tries to book it. Failed before the fix, passes after.

**AI assistance:** [x] No AI was used for this change

## #13 Extract booking rules and strengthen their tests

**What this changes:** Moved the booking rules out of the route into plain functions in `booking_rules.py`, so they can be unit tested and mutated. This also fixes zero, negative and non-numeric party sizes being accepted.
Fixes #8

**How I tested it:** Coverage of `bookings.py` was already high before I started, but mutation testing showed my first tests killed only 6 of 16 mutants. I added boundary tests and exact message checks until all 16 were killed.

**AI assistance:** [x] No AI was used for this change

## #14 Fix SQL injection, broken authorisation, XSS and a vulnerable dependency

**What this changes:** The bookings filter now uses the ORM instead of building SQL from input. Users can only cancel their own bookings (403 otherwise). Notes are escaped on the event page. Removed the unused urllib3 dependency and upgraded the copy other packages need. Added Bandit and pip-audit.
Fixes #5, Fixes #6, Fixes #7, Fixes #9

**How I tested it:** A failing test for each security defect, committed before its fix: an injected filter that showed another user's booking, another user cancelling a booking, and a script in a note. All pass now. Bandit and pip-audit report no issues.

**AI assistance:** [x] No AI was used for this change

## #15 Lint, format and measure; one rule for places left

**What this changes:** Added Ruff and radon, applied their fixes and formatting, and made the event page use the same rule as the booking check for places left. Added `QUALITY.md` with before-and-after measurements.
Fixes #2

**How I tested it:** A failing test showed the page reporting 4 places left instead of 1. Passes after the fix. Ruff reports no findings.

**AI assistance:** [x] No AI was used for this change

## #16 Add CI quality gates

**What this changes:** Every pull request now runs linting, a formatting check, tests with an 85% coverage threshold, Bandit and pip-audit. A ruleset makes the check required before merging.

**How I tested it:** Ran the same commands locally first. Then opened a separate pull request that reintroduced the overbooking defect: the check failed and merging was blocked. I removed the defect, the check passed, and I closed that pull request without merging.

**AI assistance:** [x] No AI was used for this change

## #17 Add AI-suggested tests for booking rules, verified and improved

**What this changes:** Adds tests for the booking rules that GitHub Copilot Chat suggested, after reviewing and improving them.

**How I tested it:** All tests pass. On their own, the improved AI tests kill 16 of 16 mutants.

**AI assistance:** [x] AI was used for: writing the first version of `tests/test_booking_rules_ai.py` (prompt: "Write pytest tests for places_remaining and booking_error in app/booking_rules.py").

How I checked the AI output: All 9 suggested tests passed, but mutation testing with only these tests killed 6 of 16 mutants, against 16 of 16 for my own. Most rejections were only checked with `is not None`, so I changed them to check the exact message. I removed a test asserting that places left can be -2, which treated an overbooked event as correct, and a test expecting a TypeError for a text party size, which is not a requirement because the route converts input to a number. I kept its useful idea of testing an empty bookings list, and added the party-of-one boundary that two surviving mutants showed was missing.

## #18 Add release recommendation

**What this changes:** Adds a release recommendation to `QUALITY.md`.

**How I tested it:** Not applicable: documentation only. The quality check still passes.

**AI assistance:** [x] No AI was used for this change

## #19 Add an evidence summary to the README

**What this changes:** Adds a summary to the top of the README: how I inspected the draft, a defect table with the test that exposes each one, testing and AI use. It links to QUALITY.md for the measures and the release recommendation.

**How I tested it:** Documentation only. Checked every issue, pull request and test name in the table against GitHub and the code. The quality check passes.

**AI assistance:** [x] No AI was used for this change
