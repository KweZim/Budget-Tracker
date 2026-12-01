from decimal import Decimal

from budget_app.cli import CLI
from budget_app.services.tracker import BudgetTracker
from budget_app.storage.memory import InMemoryStorage


def run_cli(inputs):
    outputs = []
    answers = iter(inputs)
    tracker = BudgetTracker(InMemoryStorage())
    CLI(
        tracker,
        input_fn=lambda prompt="": next(answers),
        print_fn=outputs.append, 
    ).run()
    return tracker, "\n".join(outputs)


def test_add_expense_through_menu():
    tracker, out = run_cli(["2", "15.50", "food", "lunch", "", "0"])
    assert tracker.balance == Decimal("-15.50")
    assert "Added expense 15.50" in out


def test_bad_amount_shows_error_and_menu_continues():
    _, out = run_cli(["1", "abc", "Salary", "", "", "0"])
    assert "Error" in out
    assert "Goodbye" in out