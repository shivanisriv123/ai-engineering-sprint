"""Day 2 — Python core II: OOP, files, errors, tests.

Build a small expense tracker. Implement each stub yourself; the tests in
test_day02.py are the definition of done. Hints only — no solutions here.

Run:  python -m pytest test_day02.py -q
CLI:  python day02_tracker.py add 12.50 food "lunch"
      python day02_tracker.py list
      python day02_tracker.py total
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Expense:
    amount: float
    category: str
    note: str = ""

    def __post_init__(self) -> None:
        """Validate and normalize.

        - amount must be > 0, else raise ValueError
        - category must be non-empty after stripping, else raise ValueError
        - store category stripped and lowercased; note stripped
        Hint: this runs automatically after __init__.
        """
        if (self.amount <= 0):
            raise ValueError("Amount cannot less than or equal to 0")
        self.category = self.category.strip().lower() 
        if self.category == "":
            raise ValueError("Category cannot be empty")
        self.note = self.note.strip()


def add_expense(expenses: list[Expense], amount: float, category: str,
                note: str = "") -> Expense:
    """Create an Expense, append it to `expenses`, and return it.

    Validation is Expense's job — let its ValueError propagate.
    """
    expense = Expense(amount,category,note)
    expenses.append(expense)
    return expense
def total_spent(expenses: list[Expense]) -> float:
    """Return the sum of all amounts (0.0 for an empty list)."""
    sum_exp = 0
    for a in expenses:
        sum_exp += a.amount
    return sum_exp

def total_by_category(expenses: list[Expense]) -> dict[str, float]:
    """Return {category: total} for every category present."""
    dict1 = {}
    for e in expenses:
        dict1[e.category] = dict1.get(e.category,0)+ e.amount
    return dict1

def save_expenses(expenses: list[Expense], path: str | Path) -> None:
    """Write expenses to `path` as a JSON list of dicts.

    Hint: dataclasses.asdict turns an Expense into a dict.
    """
    data = []
    for e in expenses:
        data.append(asdict(e))
    with open(path,"w") as f:
        json.dump(data,f)
        

def load_expenses(path: str | Path) -> list[Expense]:
    """Read expenses back from a JSON file written by save_expenses.

    If the file does not exist, return an empty list (first run is not
    an error). Hint: Path(path).exists()
    """
    if(Path(path).exists()):
        with open(path) as f:
            data = json.load(f)
        expenses = []
        for items in data:
            expense = Expense(items["amount"],items["category"],items["note"])
            expenses.append(expense)
        return expenses
    return []


def main(argv: list[str] | None = None) -> int:
    """CLI: add / list / total, storing data in expenses.json by default.

    - add AMOUNT CATEGORY [NOTE]: append and save; print the added expense
    - list: print one line per expense: amount, category, note
    - total: print the overall total and the per-category totals
    - bad input (e.g. negative amount) should print an error and return 1,
      not crash with a traceback. Hint: try/except ValueError.
    Support a --file option to choose the JSON file.
    """
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
