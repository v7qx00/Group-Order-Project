import pytest

from rules import can_create, order_status

# Scenario B: Group Order
# TC1-TC2 test the minimum participant boundary.
# TC3-TC4 test the special rule's 100 SAR boundary.

LIMIT_CASES = [
    (2, 150, True),   # TC1: exactly 2 people is allowed
    (1, 150, False),  # TC2: fewer than 2 people is not allowed
]

SPECIAL_CASES = [
    (99, "on_hold"),  # TC3: below 100 SAR, the order must be on hold
    (100, "ready"),   # TC4: exactly 100 SAR, the order is ready
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    assert can_create(people, total_sar) is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    assert order_status(total_sar) == expected
