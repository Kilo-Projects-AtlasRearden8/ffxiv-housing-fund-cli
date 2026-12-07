# FFXIV Housing Fund

A small, local-first Python CLI that helps FFXIV players track gil savings
toward buying a house plot. Set a savings goal, record how much you save each
week, track the plot prices you have your eye on, and see at a glance whether
you can afford the plot you want — all stored in a local JSON file on your own
computer, with nothing sent anywhere.

This is a fan project by Asdale Dynamics, LLC — beginner-friendly AI education,
books, and practical tools. It contains no game assets and is not affiliated
with or endorsed by Square Enix.

## Who this is for

You play FFXIV and you are saving gil to buy a house plot. Maybe you are aiming
for a cozy Small plot in the Goblet, or a Medium plot for your free company.
Right now you probably keep a rough running total in your head, a notepad, or a
spreadsheet, and you guess whether you will have enough gil before a plot goes
up for sale. It is easy to miscount, forget a week of savings, or miss a price
change — and show up short.

This tool takes the guesswork out of it. You tell it your goal, your weekly
savings, and the plot prices you are tracking, and it tells you how many weeks
you have left and which plots you can afford today. Everything stays on your
machine. No account, no login, no network.

## Usage

Install from this folder (you only need to do this once):

```bash
pip install -e .
```

Or run it directly without installing:

```bash
python -m ffxiv_housing_fund --help
```

Here is a full example. Imagine you want a Medium plot in the Goblet that
costs 20,000,000 gil. You have 12,500,000 gil saved and you save about
1,000,000 gil per week.

**Step 1 — Create your fund file:**

```bash
python -m ffxiv_housing_fund init my_fund.json
```

**Step 2 — Set your savings goal:**

```bash
python -m ffxiv_housing_fund goal my_fund.json 20000000
```

**Step 3 — Set your weekly savings:**

```bash
python -m ffxiv_housing_fund weekly my_fund.json 1000000
```

**Step 4 — Add the gil you have already saved:**

```bash
python -m ffxiv_housing_fund add my_fund.json 12500000
```

**Step 5 — Record the plot price you are tracking:**

```bash
python -m ffxiv_housing_fund price my_fund.json "Goblet Medium" 20000000
```

**Step 6 — Check your progress:**

```bash
python -m ffxiv_housing_fund check my_fund.json
```

You will see something like this:

```
FFXIV Housing Fund
==================
File:        my_fund.json
Goal:        20,000,000 gil
Saved:       12,500,000 gil (62%)
Weekly:      1,000,000 gil/week
Weeks to goal: 8

Plot prices you are tracking:
  - Goblet Medium: 20,000,000 gil -> need 7,500,000 more
```

That tells you: you have 62% of your goal, you will reach it in about 8
weeks at your current pace, and the Goblet Medium plot is not quite affordable
yet — you need another 7,500,000 gil.

As you save more gil, just run `add` again and `check` to see your updated
progress:

```bash
python -m ffxiv_housing_fund add my_fund.json 1000000
python -m ffxiv_housing_fund check my_fund.json
```

All amounts are whole gil (FFXIV gil has no cents). Your fund lives in
`my_fund.json` next to where you run the command. If you leave out the
filename, it uses `housing_fund.json` in the current directory.

## Commands

| Command | What it does |
|---------|--------------|
| `init [file]` | Create a new fund file |
| `goal <file> <gil>` | Set the savings goal in gil |
| `weekly <file> <gil>` | Set how much you save per week |
| `add <file> <gil>` | Add gil to your current savings |
| `price <file> <name> <gil>` | Record a plot price you are tracking |
| `check [file]` | Show progress, weeks to goal, and affordability |

## Tests

Run the test suite from this folder:

```bash
pytest
```

Tests cover the money math (weeks to goal, affordability, shortfall, progress
percentage), local JSON storage validation, and full CLI flows run as a
subprocess. All tests run offline with no network access.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC
