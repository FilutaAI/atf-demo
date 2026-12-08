"""Prices in cents, as integers, so no float rounding."""


def apply_discount(total_cents: int, percent: int) -> int:
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0 to 100")
    return total_cents - total_cents * percent // 100
