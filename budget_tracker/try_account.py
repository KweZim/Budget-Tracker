from decimal import Decimal
from budget_app.models.transactions import Transaction
from budget_app.models.account import Account

acc = Account("My Account")
acc.add_transaction(Transaction(Decimal("1000"), "Salary", "Monthly salary"))
acc.add_transaction(Transaction(Decimal("-50"), "Entertainment", "Movie tickets"))
acc.add_transaction(Transaction(Decimal("-20"), "Groceries", "Weekly shopping"))
acc.add_transaction(Transaction(Decimal("-50"), "Gifts", "Birthday gift"))

print("Balance:", acc.balance)
print("Income:", acc.total_income)
print("Total Expenses:", acc.total_expenses)
print("Spent on Groceries:", acc.spent_on("Groceries"))

print(type(acc.transactions))
try:
    acc.transactions.append(Transaction(Decimal("1"), "Hack"))
except AttributeError as e:
    print("Can't tamper:", e)
print("Balance:", acc.balance)