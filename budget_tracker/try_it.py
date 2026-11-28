from decimal import Decimal
from budget_app.models.transactions import Transaction

try: 
    Transaction(Decimal("0"), "Food")
except ValueError as e:
    print("Rejected", e)

t = Transaction(Decimal("12.50"), "Groceries", "Weekly shopping")
print(t)

try:
    t.amount = Decimal("999")
    print(t)
except Exception as e:
    print("Can't change it", type(e).__name__)

a = Transaction(Decimal("1000"), "Salary", "Monthly salary")
expense = Transaction(Decimal("-50"), "Entertainment", "Movie tickets")
print(a)
print(f"Is income: {a.is_income}")
print(f"Is expense: {a.is_expense}")
print(expense)
print(f"Is income: {expense.is_income}")
print(f"Is expense: {expense.is_expense}")

