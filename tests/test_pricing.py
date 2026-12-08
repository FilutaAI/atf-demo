import pytest

from src.pricing import apply_discount, bulk_discount


def test_discount() -> None:
    assert apply_discount(10_000, 15) == 8_500


def test_discount_out_of_range() -> None:
    with pytest.raises(ValueError):
        apply_discount(10_000, 120)


def test_bulk_discount() -> None:
    assert bulk_discount(100, 60) == 5_400
