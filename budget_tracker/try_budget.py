import datetime as dt
from decimal import Decimal

from budget_app.models.transactions import Transaction
from budget_app.models.account import Account
from budget_app.models.budget import Budget

acc = Account("My Account")
acc.add_transaction(Transaction(Decimal("-65"), "Food", "Shopping", dt.date(2024, 6, 1)))
acc.add_transaction(Transaction(Decimal("-80"), "Food", "Takeout", dt.date(2024, 6, 8)))
acc.add_transaction(Transaction(Decimal("-165"), "Food", "Corner shop", dt.date(2024, 6, 15)))

b = Budget("FOOD", Decimal("150"))
print("Category:", b.category)
print("Spent November:", b.spent(acc, 2024, 11))
print("Remaining November:", b.remaining(acc, 2024, 11))
print("Exceeded November:", b.is_exceeded(acc, 2024, 11))
print("Spent June:", b.spent(acc, 2024, 6))
print("Remaining June:", b.remaining(acc, 2024, 6))
print("Exceeded June:", b.is_exceeded(acc, 2024, 6))

try:
    Budget("Food", 0)
except ValueError as e:
    print("Rejected", e)