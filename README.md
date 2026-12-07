# FFXIV Housing Fund

A small, local-first Python CLI that helps FFXIV players track gil savings
toward buying a house plot. Set a savings goal, record your weekly savings,
track plot prices, and see at a glance whether you can afford the plot you
want — all stored in a local JSON file, with nothing sent anywhere.

Built by Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical tools. This is a fan project. It contains no game assets and is not
affiliated with or endorsed by Square Enix.

## Usage

Install from this folder:

```bash
pip install -e .
```

Or run directly without installing:

```bash
python -m ffxiv_housing_fund --help
```

Create a fund:

```bash
python -m ffxiv_housing_fund init my_fund.json
```

Set your savings goal (whole gil):

```bash
python -m ffxiv_housing_fund goal my_fund.json 20000000
```

Set how much you save per week:

```bash
python -m ffxiv_housing_fund weekly my_fund.json 1000000
```

Add gil as you save it:

```bash
python -m ffxiv_housing_fund add my_fund.json 12500000
```

Record a plot price:

```bash
python -m ffxiv_housing_fund price my_fund.json "Goblet Medium" 20000000
```

Check your progress:

```bash
python -m ffxiv_housing_fund check my_fund.json
```

All amounts are whole gil. The fund lives in `my_fund.json` next to where you
run the command; omit the filename to use `housing_fund.json` in the current
directory.

## Commands

| Command | What it does |
|---------|--------------|
| `init [file]` | Create a new fund file |
| `goal <file> <gil>` | Set the savings goal |
| `weekly <file> <gil>` | Set weekly savings |
| `add <file> <gil>` | Add gil to current savings |
| `price <file> <name> <gil>` | Record a plot price |
| `check [file]` | Show progress and affordability |

## Tests

```bash
pytest
```

Tests cover money math (weeks to goal, affordability, shortfall, progress),
local JSON storage validation, and full CLI flows run as a subprocess.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC
