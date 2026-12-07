# STATUS

## What was built

A local-first Python CLI for FFXIV players saving gil toward a house plot,
built for Asdale Dynamics, LLC. The user sets a savings goal, records weekly
savings, adds gil as it is saved, tracks plot prices, and checks progress and
affordability — all stored in a local JSON file, nothing sent anywhere.

## Files

- `ffxiv_housing_fund/__init__.py` — package marker and version
- `ffxiv_housing_fund/__main__.py` — `python -m ffxiv_housing_fund` entry point
- `ffxiv_housing_fund/cli.py` — argparse CLI: init, goal, weekly, add, price, check
- `ffxiv_housing_fund/money.py` — pure money math (weeks to goal, affordability, shortfall, progress)
- `ffxiv_housing_fund/storage.py` — atomic JSON read/write with validation
- `tests/test_money.py` — money math tests
- `tests/test_storage.py` — storage validation and round-trip tests
- `tests/test_cli.py` — end-to-end CLI tests run as a subprocess
- `pyproject.toml` — project metadata, console script `housing-fund`, pytest config
- `README.md` — warm, beginner-friendly usage with copy-paste commands and a worked example; credits Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — quality-gate idea record, VERDICT: BUILD
- `STATUS.md` — this file

## How to run

```bash
# From the project folder
python -m ffxiv_housing_fund --help

# Create a fund
python -m ffxiv_housing_fund init my_fund.json

# Set a 20 million gil goal, 1 million gil per week
python -m ffxiv_housing_fund goal my_fund.json 20000000
python -m ffxiv_housing_fund weekly my_fund.json 1000000

# Add saved gil and record a plot price
python -m ffxiv_housing_fund add my_fund.json 12500000
python -m ffxiv_housing_fund price my_fund.json "Goblet Medium" 20000000

# Check progress and affordability
python -m ffxiv_housing_fund check my_fund.json

# Or install and use the `housing-fund` command
pip install -e .
housing-fund check my_fund.json
```

Omit the filename to use `housing_fund.json` in the current directory.

## Verification results

- `pytest`: 27 passed, 0 failed (money math, storage validation, end-to-end CLI flows)
- Manual CLI smoke test: init, goal, weekly, add, price, check all run correctly and produce the expected output
- Tested with Python 3.13.5, pytest 9.1.1
- README example output matches actual CLI output

## Known gaps

- No installed console script unless `pip install -e .` is run; `python -m ffxiv_housing_fund` works without installation.
- Plot prices are user-entered; no automatic price lookup from the Lodestone or in-game data (intentional: offline, no secrets, no network).
- Single fund file per run; no multi-character or multi-world profiles beyond separate JSON files.
- Fan project: no game assets, not affiliated with or endorsed by Square Enix.
