import datetime as dt
from decimal import Decimal

from budget_app.models.transactions import Transaction
from budget_app.models.account import Account
from budget_app.models.budget import Budget
from budget_app.storage.base import Storage
from budget_app.storage.json_storage import JsonStorage

try:
    Storage()
except TypeError as e:
    print("Can't create it:", e)

acc = Account("My Account")
acc.add_transaction(Transaction(Decimal("1000"), "Salary", "Pay", dt.date(2026, 12, 1)))
acc.add_transaction(Transaction(Decimal("-500"), "Rent", "Paid", dt.date(2026, 12, 3)))
budgets = {"Rent": Budget("Rent", Decimal("500"))}

JsonStorage("test_data.json").save(acc, budgets)
print("Saved.")

loaded_acc, loaded_budgets = JsonStorage("test_data.json").load()
print("Balance:", loaded_acc.balance)
print("Transactions:", len(loaded_acc.transactions))
print("Budgets:", list(loaded_budgets))
print("Same transaction?", loaded_acc.transactions[1] == acc.transactions[1])
