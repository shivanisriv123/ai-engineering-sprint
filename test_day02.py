"""Day 2 tests — 8 tests. Green = done. Run: python -m pytest test_day02.py -q"""

import pytest

from day02_tracker import (
    Expense,
    add_expense,
    load_expenses,
    main,
    save_expenses,
    total_by_category,
    total_spent,
)


def test_expense_normalizes_category_and_note():
    e = Expense(12.5, "  Food ", "  lunch ")
    assert e.category == "food"
    assert e.note == "lunch"


def test_expense_rejects_non_positive_amount():
    with pytest.raises(ValueError):
        Expense(0, "food")
    with pytest.raises(ValueError):
        Expense(-3, "food")


def test_expense_rejects_empty_category():
    with pytest.raises(ValueError):
        Expense(5, "   ")


def test_add_and_total():
    expenses = []
    add_expense(expenses, 10, "food")
    add_expense(expenses, 2.5, "transport")
    assert len(expenses) == 2
    assert total_spent(expenses) == 12.5
    assert total_spent([]) == 0.0


def test_total_by_category():
    expenses = []
    add_expense(expenses, 10, "food")
    add_expense(expenses, 5, "Food")
    add_expense(expenses, 3, "transport")
    assert total_by_category(expenses) == {"food": 15.0, "transport": 3.0}


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "expenses.json"
    expenses = []
    add_expense(expenses, 12.5, "food", "lunch")
    add_expense(expenses, 3, "transport")
    save_expenses(expenses, path)
    loaded = load_expenses(path)
    assert loaded == expenses


def test_load_missing_file_returns_empty(tmp_path):
    assert load_expenses(tmp_path / "nope.json") == []


def test_cli_add_then_total(tmp_path, capsys):
    path = str(tmp_path / "expenses.json")
    assert main(["--file", path, "add", "10", "food", "lunch"]) == 0
    assert main(["--file", path, "add", "-5", "food"]) == 1
    assert main(["--file", path, "total"]) == 0
    out = capsys.readouterr().out
    assert "10" in out
