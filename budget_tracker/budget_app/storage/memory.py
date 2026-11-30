from budget_app.models.account import Account
from budget_app.models.budget import Budget

from .base import Storage


class InMemoryStorage(Storage):
    def __init__(self):
        self._data = {"account": Account("Main").to_dict(), "budgets": []}

    def save(self, account, budgets):
        self._data = {
            "account": account.to_dict(),
            "budgets": [b.to_dict() for b in budgets.values()],
        }

    def load(self):
        account = Account.from_dict(self._data["account"])
        budgets = {b["category"]: Budget.from_dict(b) for b in self._data["budgets"]}
        return account, budgets