import datetime as dt
from decimal import Decimal

import pytest

from budget_app.models.account import Account
from budget_app.models.budget import Budget
from budget_app.models.transactions import Transaction


def test_zero_amount_rejected():
    with pytest.raises(ValueError):
        Transaction(Decimal("0"), "Food")


def test_category_is_normalised():
    assert Transaction(Decimal("5"), "  food").category == "Food"


def test_transaction_is_immutable():
    t = Transaction(Decimal("5"), "Food")
    with pytest.raises(Exception):
        t.amount = Decimal("1")


def test_account_balance():
    acc = Account("Main")
    acc.add_transaction(Transaction(Decimal("1000"), "Salary"))
    acc.add_transaction(Transaction(Decimal("-250.50"), "Rent"))
    assert acc.balance == Decimal("749.50")


def test_spent_on_filters_by_month():
    acc = Account("Main")
    acc.add_transaction(Transaction(Decimal("-10"), "Food", date = dt.date(2026, 1, 5)))
    acc.add_transaction(Transaction(Decimal("-20"), "Food", date = dt.date(2026, 2, 5)))
    assert acc.spent_on("food", 2026, 1) == Decimal("10")


def test_budget_exceeded():
    acc = Account("Main")
    acc.add_transaction(Transaction(Decimal("-120"), "Food", date = dt.date(2026, 3, 1)))
    budget = Budget("Food", 100)
    assert budget.remaining(acc, 2026, 3) == Decimal("-20")
    assert budget.is_exceeded(acc, 2026, 3)