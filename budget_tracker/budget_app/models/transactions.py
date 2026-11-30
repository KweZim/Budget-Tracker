import datetime as dt
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

def to_decimal(value) -> Decimal:
    try:
        return Decimal(str(value)).quantize(Decimal("0.01"))
    except InvalidOperation:
        raise ValueError(f"Invalid amount: {value!r}") from None

def normalize_category(name: str) -> str:
    return name.strip().title()

@dataclass(frozen=True)
class Transaction:
    amount: Decimal
    category: str
    description: str = ""
    date: dt.date = field(default_factory=dt.date.today)

    def __post_init__(self):
        object.__setattr__(self, "category", normalize_category(self.category))
        if self.amount == 0:
            raise ValueError("Amount cannot be zero.")
        if not self.category:
            raise ValueError("Category cannot be empty.")


    @property
    def is_expense(self) -> bool:
        return self.amount < 0

    @property
    def is_income(self) -> bool:
        return self.amount > 0    

    def to_dict(self) -> dict:
        return {
            "amount": str(self.amount),
            "category": self.category,
            "description": self.description,
            "date": self.date.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(
            amount = Decimal(data["amount"]),
            category = data["category"],
            description = data.get("description", ""),
            date = dt.date.fromisoformat(data["date"]),
        )