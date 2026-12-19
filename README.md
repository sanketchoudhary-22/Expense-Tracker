# Expense Tracker

A menu-driven expense tracker that saves every expense to a CSV file, shows totals by category and by month, and imports a messy file while reporting every row it skips and why.

**Built for:** Workora Python Development, Task 2 (Expense Tracker with CSV Files)

![The tool running in a terminal](screenshot.png)

## What it does

- Adds an expense (date, category, amount, note) and saves it to expenses.csv with the csv module
- Loads the file at start-up, so earlier expenses are kept
- Shows totals by category and by month, with each one's share
- Reads amounts such as Rs 1,580 and dates in three formats
- Fixes misspelt categories such as Fod and Travl
- Imports a messy file, skips bad rows and copies, and reports how many were skipped and why

## Run it

1. Install Python 3.10 or newer.
2. Import the practice file: `python tracker.py --import data/python_expenses_messy_v1.csv`.
3. See the totals: `python tracker.py --totals`.
4. Use the menu to add your own expenses: `python tracker.py`.
5. Run the checks: `python check.py`.

## How I checked it

-I ran python check.py and all 15 checks passed.
-I also tested adding expenses, viewing expenses and calculating totals.
## Screenshots

## Screenshots

### Expense Tracker Menu
![Expense Tracker Menu](Screenshot-menu.png)

### Expense Totals
![Expense Totals](Screenshot.png)

## Sample data

The sample CSV file contained 237 rows.
217 rows were successfully imported.
20 rows were skipped because of invalid amounts,
blank amounts and duplicate expenses.

## What this project taught me

I learned how to work with CSV files in Python.
I practised using dictionaries, lists and functions
to calculate expense totals. I also learned how to
validate data and handle incorrect CSV entries.