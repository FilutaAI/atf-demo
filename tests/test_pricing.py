import pytest

from src.pricing import apply_discount


def test_discount() -> None:
    assert apply_discount(10_000, 15) == 8_500


def test_discount_out_of_range() -> None:
    with pytest.raises(ValueError):
        apply_discount(10_000, 120)
