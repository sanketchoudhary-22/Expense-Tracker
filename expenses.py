"""expenses.py: reading, checking, saving and adding up expenses.

An expense is a dictionary with four keys, the same as the four columns of the CSV file:
    {'date': '2026-08-01', 'category': 'Bills', 'amount': 1580.0, 'note': 'Gas cylinder'}
Dates are kept as text in the form YYYY-MM-DD: it sorts in date order, and date[:7] is the month.

Done for you: the categories, the fixes for misspelt categories, check_row() and copy_key().
Yours: TODO 1 to TODO 6. Run "python check.py" after each one.
"""
from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path

FIELDS = ['date', 'category', 'amount', 'note']        # the columns of every expenses file, in this order

CATEGORIES = ['Bills', 'Entertainment', 'Food', 'Groceries', 'Health', 'Rent', 'Shopping', 'Travel']

# Spellings found in the messy practice file, and the category each one means. Keys are lowercase.
CATEGORY_FIXES = {
    'bill': 'Bills', 'utilities': 'Bills',
    'entertainmnt': 'Entertainment',
    'fod': 'Food',
    'grocery': 'Groceries', 'grocries': 'Groceries',
    'medical': 'Health',
    'shoping': 'Shopping',
    'transport': 'Travel', 'travl': 'Travel',
}

DATE_FORMATS = ['%Y-%m-%d', '%d/%m/%Y', '%d %b %Y']      # 2026-08-05, 05/08/2026 (day first), 5 Aug 2026


# ------------------------------------------------------------------------------ TODO 1: amounts
def parse_amount(text: str) -> float:
    if text is None or not str(text).strip():
        raise ValueError("amount is blank")

    cleaned = str(text).strip()
    cleaned = cleaned.replace(",", "")
    cleaned = cleaned.replace("Rs", "").replace("INR", "").strip()

    try:
        amount = float(cleaned)
    except ValueError:
        raise ValueError(f"amount {str(text).strip()!r} is not a number")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be more than 0")

    return amount
   


# ------------------------------------------------------------------------------ TODO 2: dates
def parse_date(text: str) -> str:
    if text is None:
        raise ValueError("date is not valid")

    value = str(text).strip()

    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"date {value!r} is not a date in a known format")
# ------------------------------------------------------------------------------ TODO 3: categories

def clean_category(text: str) -> str:
    if text is None or not str(text).strip():
        raise ValueError("category is blank")

    category = " ".join(str(text).strip().split()).lower()

    # Correct misspelled categories
    if category in CATEGORY_FIXES:
        category = CATEGORY_FIXES[category]

    # Match valid categories
    for valid in CATEGORIES:
        if category.lower() == valid.lower():
            return valid

    raise ValueError(
        f"category {str(text).strip()!r} is not one of the categories"
    )

def check_row(row: dict) -> dict:
    return {
        'date': parse_date(row.get('date')),
        'category': clean_category(row.get('category')),
        'amount': parse_amount(row.get('amount')),
        'note': (row.get('note') or '').strip()
    }

def copy_key(expense: dict) -> tuple:
    return (
        expense['date'],
        expense['category'],
        round(expense['amount'], 2),
        expense['note'].lower()
    )
# ------------------------------------------------------------------------------ TODO 4: the expenses file
def save_expense(path: Path, expense: dict):
    new_file = not path.exists() or path.stat().st_size == 0

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if new_file:
            writer.writeheader()

        row = expense.copy()
        row["amount"] = f"{float(row['amount']):.2f}"
        writer.writerow(row)


def load_expenses(path: Path) -> list[dict]:
    if not path.exists():
        return []

    expenses = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses
# ------------------------------------------------------------------------------ TODO 5: totals
def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    return dict(sorted(
        ((key, round(value, 2)) for key, value in totals.items()),
        key=lambda item: item[1],
        reverse=True
    ))


def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        month = expense["date"][:7]
        totals[month] = totals.get(month, 0) + expense["amount"]

    return {
        month: round(totals[month], 2)
        for month in sorted(totals)
    }


# ------------------------------------------------------------------------------ TODO 6: importing a messy file

def import_rows(path: Path, existing: list[dict]) -> tuple[list[dict], list[tuple[int, str]]]:
    new = []
    skipped = []

    existing_keys = {copy_key(e) for e in existing}
    seen_keys = set()

    with open(path, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)

        for row in reader:
            line_number = reader.line_num

            try:
                expense = check_row(row)
            except ValueError as error:
                skipped.append((line_number, str(error)))
                continue

            key = copy_key(expense)

            if key in existing_keys:
                skipped.append((line_number, 'already in the expenses file'))
                continue

            if key in seen_keys:
                skipped.append((line_number, 'copy of an earlier row'))
                continue

            new.append(expense)
            seen_keys.add(key)

    return new, skipped
