from decimal import Decimal

from .transactions import Transaction, normalize_category



class Account:
    def __init__(self, name: str):
        self.name = name
        self._transactions: list[Transaction] = []

    def add_transaction(self, transaction: Transaction) -> None:
        self._transactions.append(transaction)

    @property
    def transactions(self) -> tuple[Transaction, ...]:
        return tuple(self._transactions)

    @property
    def balance(self) -> Decimal:
        return sum((t.amount for t in self._transactions), Decimal("0"))

    @property
    def total_income(self) -> Decimal:
        return sum((t.amount for t in self._transactions if t.is_income), Decimal("0"))

    @property
    def total_expenses(self) -> Decimal:
        return -sum((t.amount for t in self._transactions if t.is_expense), Decimal("0"))

    def spent_on(self, category: str, year: int | None = None,
                 month: int | None = None) -> Decimal:
        category = normalize_category(category)
        return -sum((t.amount for t in self._transactions
                    if t.is_expense and t.category == category
                    and (year is None or t.date.year == year)
                    and (month is None or t.date.month == month)), Decimal("0"),
                    )
