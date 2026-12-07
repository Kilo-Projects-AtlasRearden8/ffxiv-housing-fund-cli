"""Local JSON storage for a housing fund.

A fund file looks like:

    {
        "goal_gil": 20000000,
        "current_gil": 12500000,
        "weekly_savings": 1000000,
        "plot_prices": {
            "Goblet Medium": 20000000,
            "Mist Small": 8000000
        }
    }

All amounts are whole gil integers. The file lives wherever the user puts it
(default: housing_fund.json in the current directory) and is never uploaded
anywhere.
"""

from __future__ import annotations

import json
import os
from typing import Any

DEFAULT_FILENAME = "housing_fund.json"


class StorageError(Exception):
    """Raised when a fund file cannot be read or is invalid."""


def default_fund() -> dict[str, Any]:
    """Return a brand-new empty fund."""
    return {
        "goal_gil": 0,
        "current_gil": 0,
        "weekly_savings": 0,
        "plot_prices": {},
    }


def load(path: str) -> dict[str, Any]:
    """Load and validate a fund file.

    A missing file starts from an empty fund. Any other problem raises
    StorageError.
    """
    if not os.path.exists(path):
        return default_fund()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise StorageError(f"cannot read fund file {path!r}: {exc}") from exc
    if not isinstance(data, dict):
        raise StorageError(f"fund file {path!r} must contain a JSON object")
    fund = default_fund()
    for key in ("goal_gil", "current_gil", "weekly_savings"):
        value = data.get(key, fund[key])
        if not isinstance(value, int) or isinstance(value, bool):
            raise StorageError(f"fund file {path!r}: {key} must be a whole number")
        if value < 0:
            raise StorageError(f"fund file {path!r}: {key} cannot be negative")
        fund[key] = value
    prices = data.get("plot_prices", {})
    if not isinstance(prices, dict):
        raise StorageError(f"fund file {path!r}: plot_prices must be an object")
    clean_prices: dict[str, int] = {}
    for name, price in prices.items():
        if not isinstance(name, str) or not name.strip():
            raise StorageError(f"fund file {path!r}: plot price names must be non-empty text")
        if not isinstance(price, int) or isinstance(price, bool):
            raise StorageError(f"fund file {path!r}: price for {name!r} must be a whole number")
        if price < 0:
            raise StorageError(f"fund file {path!r}: price for {name!r} cannot be negative")
        clean_prices[name.strip()] = price
    fund["plot_prices"] = clean_prices
    return fund


def save(path: str, fund: dict[str, Any]) -> None:
    """Atomically write a fund to disk as pretty JSON."""
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        json.dump(fund, handle, indent=2, sort_keys=True)
        handle.write("\n")
    os.replace(tmp, path)
