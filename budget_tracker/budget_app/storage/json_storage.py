import json
from pathlib import Path

from budget_app.models.account import Account
from budget_app.models.budget import Budget

from .base import Storage



class JsonStorage(Storage):
    def __init__(self, path: str = "budget_data.json"):
        self.path = Path(path)

    def save(self, account, budgets):
        data = {
            "account": account.to_dict(),
            "budgets": [b.to_dict() for b in budgets.values()],
        }
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self):
        if not self.path.exists():
            return Account("Main"), {}
        data = json.loads(self.path.read_text(encoding="utf-8"))
        account = Account.from_dict(data["account"])
        budgets = {b["category"]: Budget.from_dict(b) for b in data["budgets"]}
        return account, budgets