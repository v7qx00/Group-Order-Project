"""Rules for a group order from an online store."""

MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_ORDER_SAR = 100


def can_create(people: int, total_sar: int) -> bool:
    """Return True if a new group order is allowed.

    An order has 2 to 6 people and a total of at least 100 riyals.
    """
    if people < MIN_PEOPLE or people > MAX_PEOPLE:
        return False
    return total_sar >= MIN_ORDER_SAR


def person_share(items_sar: int, delivery_sar: int, people: int) -> float:
    """Return one person's item cost plus an equal share of delivery."""
    return items_sar + delivery_sar / people


def order_status(total_sar: int) -> str:
    """Return 'on_hold' below 100 SAR; otherwise return 'ready'."""
    # BUG: compares the SAR amount to the minimum number of people (2).
    if total_sar < MIN_ORDER_SAR:
        return "on_hold"
    return "ready"
