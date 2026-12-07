"""Command-line interface for the FFXIV housing fund tracker.

Run with:  python -m ffxiv_housing_fund <command> [options]
"""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .money import can_afford, progress_percent, shortfall, weeks_to_goal
from .storage import DEFAULT_FILENAME, StorageError, load, save


def _gil(value: str) -> int:
    """Parse a gil amount, rejecting negatives and non-integers."""
    try:
        amount = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"gil amount must be a whole number, got {value!r}") from exc
    if amount < 0:
        raise argparse.ArgumentTypeError("gil amount cannot be negative")
    return amount


def _fmt_gil(amount: int) -> str:
    """Format a gil amount with thousand separators."""
    return f"{amount:,}"


def cmd_init(args: argparse.Namespace) -> int:
    fund = load(args.file)
    save(args.file, fund)
    print(f"Housing fund ready at {args.file}")
    print("Use `goal`, `weekly`, `add`, `price`, and `check` to manage it.")
    return 0


def cmd_goal(args: argparse.Namespace) -> int:
    fund = load(args.file)
    fund["goal_gil"] = args.gil
    save(args.file, fund)
    print(f"Savings goal set to {_fmt_gil(args.gil)} gil.")
    return 0


def cmd_weekly(args: argparse.Namespace) -> int:
    fund = load(args.file)
    fund["weekly_savings"] = args.gil
    save(args.file, fund)
    print(f"Weekly savings set to {_fmt_gil(args.gil)} gil per week.")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    fund = load(args.file)
    fund["current_gil"] += args.gil
    save(args.file, fund)
    print(f"Added {_fmt_gil(args.gil)} gil. Total saved: {_fmt_gil(fund['current_gil'])} gil.")
    return 0


def cmd_price(args: argparse.Namespace) -> int:
    fund = load(args.file)
    fund["plot_prices"][args.name] = args.gil
    save(args.file, fund)
    print(f"Recorded {args.name} at {_fmt_gil(args.gil)} gil.")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    fund = load(args.file)
    goal = fund["goal_gil"]
    current = fund["current_gil"]
    weekly = fund["weekly_savings"]
    prices = fund["plot_prices"]

    print("FFXIV Housing Fund")
    print("==================")
    print(f"File:        {args.file}")
    print(f"Goal:        {_fmt_gil(goal)} gil")
    print(f"Saved:       {_fmt_gil(current)} gil ({progress_percent(current, goal)}%)")
    print(f"Weekly:      {_fmt_gil(weekly)} gil/week")

    weeks = weeks_to_goal(current, goal, weekly)
    if weeks is None:
        print("Weeks to goal: never (set a weekly savings amount first)")
    elif weeks == 0:
        print("Weeks to goal: goal reached!")
    else:
        print(f"Weeks to goal: {weeks}")

    print()
    if prices:
        print("Plot prices you are tracking:")
        for name in sorted(prices):
            price = prices[name]
            affordable = can_afford(current, price)
            missing = shortfall(current, price)
            flag = "AFFORDABLE" if affordable else f"need {_fmt_gil(missing)} more"
            print(f"  - {name}: {_fmt_gil(price)} gil -> {flag}")
    else:
        print("No plot prices tracked yet. Add one with `price <name> <gil>`.")

    if goal and current >= goal:
        print()
        print("You have reached your savings goal!")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="housing-fund",
        description="Track FFXIV gil savings for a house plot, stored locally in JSON.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_file_option(p: argparse.ArgumentParser) -> None:
        p.add_argument(
            "file",
            nargs="?",
            default=DEFAULT_FILENAME,
            help=f"fund JSON file (default: {DEFAULT_FILENAME})",
        )

    p_init = sub.add_parser("init", help="create a new fund file")
    add_file_option(p_init)
    p_init.set_defaults(func=cmd_init)

    p_goal = sub.add_parser("goal", help="set the savings goal in gil")
    add_file_option(p_goal)
    p_goal.add_argument("gil", type=_gil, help="goal amount in gil")
    p_goal.set_defaults(func=cmd_goal)

    p_weekly = sub.add_parser("weekly", help="set weekly savings in gil")
    add_file_option(p_weekly)
    p_weekly.add_argument("gil", type=_gil, help="gil saved per week")
    p_weekly.set_defaults(func=cmd_weekly)

    p_add = sub.add_parser("add", help="add gil to current savings")
    add_file_option(p_add)
    p_add.add_argument("gil", type=_gil, help="gil to add")
    p_add.set_defaults(func=cmd_add)

    p_price = sub.add_parser("price", help="record a plot price")
    add_file_option(p_price)
    p_price.add_argument("name", help="plot name (e.g. 'Goblet Medium')")
    p_price.add_argument("gil", type=_gil, help="price in gil")
    p_price.set_defaults(func=cmd_price)

    p_check = sub.add_parser("check", help="show savings progress and affordability")
    add_file_option(p_check)
    p_check.set_defaults(func=cmd_check)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except StorageError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
