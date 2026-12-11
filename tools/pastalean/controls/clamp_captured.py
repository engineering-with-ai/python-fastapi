"""Broken clamp ending in `return value`: PastaLean proves it (issue #46), so `poe verify`'s binder guard must reject it."""

from src.contracts import Ensures, Requires, Result


def clamp(value: int, low: int, high: int) -> int:
    """Clamps value into [low, high], wrongly."""
    Requires(low <= high)
    Ensures(Result() == low or value >= low)
    Ensures(Result() == high or value <= high)
    Ensures(Result() == value or value < low or value > high)
    if value < low:
        return high  # broken on purpose: must be low
    if value > high:
        return high
    return value
