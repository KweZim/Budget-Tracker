from abc import ABC, abstractmethod

from budget_app.models.account import Account
from budget_app.models.budget import Budget


class Storage(ABC):
    @abstractmethod
    def save(self, account: Account, budgets: dict[str, Budget]) -> None: ...

    @abstractmethod
    def load(self) -> tuple[Account, dict[str, Budget]]: ...