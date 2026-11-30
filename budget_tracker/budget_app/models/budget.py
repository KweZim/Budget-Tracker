from decimal import Decimal

from .account import Account
from .transactions import normalize_category, to_decimal
from dataclasses import dataclass

@dataclass(frozen=True)
class BudgetStatus:
    category: str
    limit: Decimal
    spent: Decimal

    @property
    def remaining(self) -> Decimal:
        return self.limit - self.spent

    @property
    def exceeded(self) -> bool:
        return self.remaining < 0


class Budget:
    def __init__(self, category: str, limit):
        self.category = normalize_category(category)
        self.limit = to_decimal(limit)
        if not self.category:
            raise ValueError("Category cannot be empty.")
        if self.limit <= 0:
            raise ValueError("Budget limit must be positive.")

    def spent(self, account: Account, year: int, month: int)  -> Decimal:
        return account.spent_on(self.category, year, month)

    def remaining(self, account: Account, year: int, month: int) -> Decimal:
        return self.limit - self.spent(account, year, month)

    def is_exceeded(self, account: Account, year: int, month: int) -> bool:
        return self.remaining(account, year, month) < 0   

    def to_dict(self) -> dict:
        return {
            "category": self.category,
            "limit": str(self.limit)
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Budget":
        return cls(data["category"], data["limit"])

    def status(self, account: Account, year: int, month: int) -> BudgetStatus:
        return BudgetStatus(self.category, self.limit, self.spent(account, year, month))