import pytest

from rules import can_create, order_status, person_share


@pytest.mark.parametrize("people,total_sar,expected", [
    (6, 100, True),    # Upper participant boundary and minimum total.
    (7, 100, False),   # Above the maximum participant count.
    (0, 150, False),   # No participants.
    (-1, 150, False),  # Negative participant count.
    (2, 99, False),    # Below the minimum order amount.
    (2, 100, True),    # Exactly the minimum order amount.
    (2, 0, False),     # Zero order amount.
    (2, -1, False),    # Negative order amount.
])
def test_additional_order_limits(people, total_sar, expected):
    assert can_create(people, total_sar) is expected


@pytest.mark.parametrize("total_sar,expected", [
    (0, "on_hold"),
    (101, "ready"),
])
def test_additional_order_status(total_sar, expected):
    assert order_status(total_sar) == expected


@pytest.mark.parametrize("items_sar,delivery_sar,people,expected", [
    (30, 20, 2, 40.0),
    (30, 20, 4, 35.0),
    (30, 25, 6, 30 + 25 / 6),
    (30, 0, 2, 30.0),
])
def test_person_share(items_sar, delivery_sar, people, expected):
    assert person_share(items_sar, delivery_sar, people) == pytest.approx(expected)
