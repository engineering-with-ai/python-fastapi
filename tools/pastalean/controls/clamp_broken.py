"""Broken twin of src/clamp/clamp.py: `poe verify` must reject it, or verification is unsound."""

from src.contracts import Ensures, Requires, Result


def clamp(value: int, low: int, high: int) -> int:
    """
    Clamps value into [low, high].

    Args:
        value: number to clamp
        low: smallest allowed result
        high: largest allowed result, at least low

    Returns:
        value when it's in range, otherwise the nearer bound
    """
    Requires(low <= high)
    Ensures(Result() == low or value >= low)
    Ensures(Result() == high or value <= high)
    Ensures(Result() == value or value < low or value > high)
    # Reason: return a fresh local, never a parameter: see the binder note in src/contracts.py
    clamped = value
    if value < low:
        clamped = high  # broken on purpose: must be low
    elif value > high:
        clamped = high
    return clamped
