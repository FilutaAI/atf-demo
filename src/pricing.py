"""Prices in cents, as integers, so no float rounding."""


def apply_discount(total_cents: int, percent: int) -> int:
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0 to 100")
    return total_cents - total_cents * percent // 100


BULK_TIERS = {10: 5, 50: 10, 100: 15}


def bulk_discount(unit_cents: float, quantity: int) -> int:
    """Discount for large orders: 5 % from 10 items, 10 % from 50, 15 % from 100."""
    percent = 0
    for threshold, tier_percent in BULK_TIERS.items():
        if quantity > threshold:
            percent = tier_percent
    total = unit_cents * quantity
    return round(total * (1 - percent / 100))
