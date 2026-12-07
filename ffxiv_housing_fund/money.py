"""Money math for the FFXIV housing fund.

Gil amounts are whole integers (FFXIV gil has no subunits). All helpers are
pure functions so they are easy to test offline.
"""

from __future__ import annotations


def weeks_to_goal(current_gil: int, goal_gil: int, weekly_savings: int) -> int | None:
    """Return the number of weeks until the goal is reached.

    Returns None when weekly savings is zero or negative (the goal can never
    be reached by saving alone). Returns 0 when the goal is already met.
    """
    remaining = goal_gil - current_gil
    if remaining <= 0:
        return 0
    if weekly_savings <= 0:
        return None
    # Ceiling division: partial weeks still count as a full week of saving.
    return -(-remaining // weekly_savings)


def can_afford(current_gil: int, price: int) -> bool:
    """Return True if current gil covers the plot price."""
    return current_gil >= price


def shortfall(current_gil: int, price: int) -> int:
    """Return how many gil are missing to afford the price (0 if affordable)."""
    missing = price - current_gil
    return missing if missing > 0 else 0


def progress_percent(current_gil: int, goal_gil: int) -> int:
    """Return progress toward the goal as a whole percentage, capped at 100."""
    if goal_gil <= 0:
        return 100
    return min(100, current_gil * 100 // goal_gil)
