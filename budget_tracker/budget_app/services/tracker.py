import datetime as dt
from decimal import Decimal

from budget_app.models.account import Account
from budget_app.models.budget import Budget, BudgetStatus
from budget_app.models.transactions import Transaction, to_decimal
from budget_app.storage.base import Storage


class BudgetTracker:
    def __init__(self, storage: Storage):
        self._storage = storage
        self._account, self._budgets = storage.load()


    def add_income(self, amount, category: str, description: str = "",
                   date: dt.date | None = None) -> Transaction:
        return self._record(self._positive(amount), category, description, date)

    def add_expense(self, amount, category: str, description: str = "",
                    date: dt.date | None = None) -> Transaction:
        return self._record(-self._positive(amount), category, description, date)

    @staticmethod
    def _positive(amount) -> Decimal:
        value = to_decimal(amount)
        if value <= 0:
            raise ValueError("Amount must be greater than zero.")
        return value

    def _record(self, amount, category, description, date) -> Transaction:
        transaction = Transaction(amount, category, description, date or dt.date.today())
        self._account.add_transaction(transaction)
        self._save()
        return transaction


    def set_budget(self, category: str, limit) -> Budget:
        budget = Budget(category, limit)
        self._budgets[budget.category] = budget
        self._save()
        return budget

    def budget_statuses(self, year: int | None = None,
                        month: int | None = None) -> list[BudgetStatus]:
        today = dt.date.today()
        year, month = year or today.year, month or today.month
        return [b.status(self._account, year, month) for b in self._budgets.values()]


    @property
    def account(self) -> Account:
        return self._account

    @property
    def balance(self) -> Decimal:
        return self._account.balance

    def _save(self) -> None:
        self._storage.save(self._account, self._budgets)