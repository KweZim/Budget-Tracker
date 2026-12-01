from decimal import Decimal

import pytest

from budget_app.services.tracker import BudgetTracker
from budget_app.storage.json_storage import JsonStorage
from budget_app.storage.memory import InMemoryStorage


def test_income_and_expenses_update_balance():
    tracker = BudgetTracker(InMemoryStorage())
    tracker.add_income(500, "Salary")
    tracker.add_expense("120.25", "Food")
    assert tracker.balance == Decimal("379.75")


@pytest.mark.parametrize("bad", [-5, 0, "abc"])
def test_bad_amounts_rejected(bad):
    tracker = BudgetTracker(InMemoryStorage())
    with pytest.raises(ValueError):
        tracker.add_expense(bad, "Food")


def test_json_storage_persists(tmp_path):
    path = tmp_path / "data.json"
    first = BudgetTracker(JsonStorage(str(path)))
    first.add_income(1000, "Salary")
    first.set_budget("Food", 200)

    second = BudgetTracker(JsonStorage(str(path)))
    assert second.balance == Decimal("1000")
    assert len(second.budget_statuses()) == 1