from decimal import Decimal
from budget_app.models.transactions import Transaction

try: 
    Transaction(Decimal("0"), "Food")
except ValueError as e:
    print("Rejected", e)

t = Transaction(Decimal("12.50"), "Groceries", "Weekly shopping")
print(t)
t.amount = Decimal("999")
print(t)

