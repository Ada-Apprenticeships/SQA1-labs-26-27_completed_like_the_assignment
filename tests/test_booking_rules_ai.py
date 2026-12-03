"""Tests first suggested by an AI assistant, then reviewed and improved.

Kept: the empty bookings list idea, and the cases for zero, negative and too many places.
Strengthened: every rejection now checks the exact message, not just that there is one.
Added: a party of one is allowed, the boundary that two surviving mutants showed was untested.
Removed: a test that locked in a negative number of places (an overbooked event should never
exist, so the test documented a defect as if it were correct), and a test that a string party
size raises TypeError (the route converts input with type=int, so this is not a requirement).
"""

from app.booking_rules import MAX_PARTY, booking_error, places_remaining


def test_places_remaining_with_no_bookings():
    assert places_remaining(10, []) == 10


def test_places_remaining_with_bookings():
    assert places_remaining(10, [1, 2, 3]) == 4


def test_booking_error_valid():
    assert booking_error(10, [], 2) is None


def test_booking_error_zero():
    assert booking_error(10, [], 0) == "Please book at least one place."


def test_booking_error_negative():
    assert booking_error(10, [], -1) == "Please book at least one place."


def test_booking_error_too_many():
    assert booking_error(10, [], MAX_PARTY + 1) == f"You can book at most {MAX_PARTY} places."


def test_booking_error_not_enough_places():
    assert booking_error(5, [4], 2) == "Sorry, there are not enough places left."


def test_booking_into_an_empty_event_up_to_the_maximum():
    assert booking_error(MAX_PARTY, [], MAX_PARTY) is None


def test_booking_error_one_place_is_allowed():
    assert booking_error(10, [], 1) is None
