import datetime as dt
from dataclasses import dataclass, field
from decimal import Decimal

@dataclass
class Transaction:
    amount: Decimal
    category: str
    description: str
    date: dt.date = field(default_factory=dt.date.today)
