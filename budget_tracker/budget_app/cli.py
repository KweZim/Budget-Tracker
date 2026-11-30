import datetime as dt

from budget_app.services.tracker import BudgetTracker

MENU = """
=== Budget Tracker ===
1. Add income
2. Add expense
3. List transactions
4. Set monthly budget
5. Budget status (this month)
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
            "3": self.list_transactions,
            "4": self.set_budget,
            "5": self.budget_status,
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

    def list_transactions(self) -> None:
        transactions = self.tracker.account.transactions
        if not transactions:
            self._out("No transactions yet.")
        for t in sorted(transactions, key=lambda t: t.date):
            self._out(f"{t.date} {t.amount:>10.2f} {t.category:<15} {t.description}")    

    def set_budget(self) -> None:
        category = self._in("Category: ")
        limit = self._in("Monthly limit: ")
        b = self.tracker.set_budget(category, limit)
        self._out(f"Budget for {b.category} set to {b.limit:.2f}.")

    def budget_status(self) -> None:
        statuses = self.tracker.budget_statuses()
        if not statuses:
            self._out("No budgets set.")
        for s in statuses:
            flag = " ** OVER BUDGET!! **" if s.exceeded else""
            self._out(f"{s.category:<15} spent {s.spent:.2f} / {s.limit:.2f}{flag}")
