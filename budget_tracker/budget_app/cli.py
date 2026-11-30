import datetime as dt

from budget_app.services.tracker import BudgetTracker

MENU = """
=== Budget Tracker ===
1. Add income
2. Add expense
0. Quit
"""


class CLI:
    def __init__(self, tracker: BudgetTracker, input_fn = input, print_fn = print):
        self.tracker = tracker
        self._in = input_fn
        self._out = print_fn
        self._actions = {
            "1": self.add_income,
            "2": self.add_expense,
        }

    def run(self) -> None:
        while True:
            self._out(MENU)
            self._out(f"Balance: {self.tracker.balance:.2f}")
            choice = self._in("Choose: ").strip()
            if choice == "0":
                self._out("Goodbye!")
                return
            action = self._actions.get(choice)
            if action is None:
                self._out("Invalid choice.")
                continue
            try:
                action()
            except ValueError as e:
                self._out(f"Error: {e}")

    def _ask_date(self) -> dt.date:
        raw = self._in("Date (YYYY-MM-DD, blank = today): ").strip()
        return dt.date.fromisoformat(raw) if raw else dt.date.today()

    def _ask_transaction(self):
        amount = self._in("Amount: ")
        category = self._in("Category: ")
        description = self._in("Description (optional): ")
        return amount, category, description, self._ask_date()

    def add_income(self) -> None:
        t = self.tracker.add_income(*self._ask_transaction())
        self._out(f"Added income {t.amount:.2f} to {t.category}.")

    def add_expense(self) -> None:
        t = self.tracker.add_expense(*self._ask_transaction())
        self._out(f"Added expense {-t.amount:.2f} to {t.category}.")