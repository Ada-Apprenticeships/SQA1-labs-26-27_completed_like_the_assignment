# Issues (as logged on GitHub)

---

## #1 Capacity check allows one extra place

**Summary:** `book()` checks `party_size > remaining + 1`, so a booking can take an event one place over capacity.
**Steps to reproduce:** 1. Log in as bob. 2. Open CI Pipelines Q&A (capacity 4) and book 4 places. 3. Log in as carol and book 1 place.
**Expected result:** Carol's booking is rejected: not enough places left.
**Actual result:** It is accepted, and the event has 5 places booked out of 4.
**Severity:** High. **ISO/IEC 25010:** Functional suitability (correctness). **Requirement:** R2.
**Evidence:** Screenshot of My bookings for both users.

## #2 Places left counts bookings, not places

**Steps to reproduce:** Book 2 places on an event with 5 places left.
**Expected result:** 3 places left. **Actual result:** 4 places left.
**Severity:** Medium. **ISO/IEC 25010:** Functional suitability (correctness). **Requirement:** R7.
**Evidence:** The template calculates `event.capacity - event.bookings|length`, which counts bookings; `book()` adds up party sizes. The same rule is worked out in two places and they disagree.

## #3 A user can book the same event more than once

**Steps to reproduce:** As bob, book 1 place at an event, then book it again.
**Expected result:** The second booking is rejected. **Actual result:** Both are accepted.
**Severity:** Medium. **ISO/IEC 25010:** Functional suitability (correctness). **Requirement:** R3.

## #4 Events that have started can still be booked

**Steps to reproduce:** Go to `/events/6` (Last Month's Retro, which is not listed on the home page) and book it.
**Expected result:** Booking rejected. **Actual result:** Booking accepted.
**Severity:** Medium. **ISO/IEC 25010:** Functional suitability (correctness). **Requirement:** R4.
**Evidence:** The home page hides past events, but `book()` never checks the start time.

## #5 SQL injection in the bookings filter

**Steps to reproduce:** 1. On My bookings, type `'` in the filter. 2. Type `' OR 1=1 --`.
**Expected result:** 1. No matches. 2. No matches.
**Actual result:** 1. 500 Internal Server Error. 2. Every user's bookings are listed, each with a Cancel button.
**Severity:** Critical. **ISO/IEC 25010:** Security (confidentiality, integrity). **Requirement:** R5.
**Evidence:** `mine()` builds SQL with an f-string. Screenshot of another user's bookings.

## #6 Booking notes are shown as HTML (XSS)

**Steps to reproduce:** As bob, book with the note `<b>hello</b>`. Log in as alice (the organiser) and open the event.
**Expected result:** The note shows as text. **Actual result:** It shows in bold; a script would run in the organiser's browser.
**Severity:** High. **ISO/IEC 25010:** Security (integrity). **Requirement:** R6.
**Evidence:** `{{ b.note|safe }}` in `event.html`.

## #7 Users can cancel other people's bookings

**Summary:** `cancel()` deletes any booking by id without checking who owns it.
**Steps to reproduce:** As carol, send a POST to `/bookings/<bob's booking id>/cancel`.
**Expected result:** 403 Forbidden. **Actual result:** Bob's booking is deleted.
**Severity:** High. **ISO/IEC 25010:** Security (authenticity, integrity). **Requirement:** R5.
**Evidence:** Found by reading the code; confirmed with a test, because the browser only shows your own Cancel buttons.

## #8 Zero, negative or non-numeric party sizes accepted

**Summary:** The form limits party size to 1 to 4, but the server only checks the maximum, and `int()` crashes on text.
**Steps to reproduce:** Send a booking with `party_size=0`, then with `party_size=abc` (using the browser's developer tools to change the form).
**Expected result:** Both rejected with a message. **Actual result:** 0 is accepted; `abc` gives a 500 error.
**Severity:** Medium. **ISO/IEC 25010:** Reliability; security (input validation). **Requirement:** R1.

## #9 Unused dependency with known vulnerabilities

**Summary:** pip-audit reports known vulnerabilities in `urllib3`, which is listed directly in `pyproject.toml` and `requirements.txt` but never imported.
**Severity:** Medium. **ISO/IEC 25010:** Security; maintainability.
**Evidence:** pip-audit output. Bandit did not report this, and inspection had missed it.
