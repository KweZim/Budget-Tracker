from budget_app.services.tracker import BudgetTracker
from budget_app.storage.json_storage import JsonStorage

tracker = BudgetTracker(JsonStorage("tracker_test.json"))
tracker.add_income(1000, "Salary", "Pay")
tracker.add_expense("45.50", "food", "shop")
tracker.set_budget("Food", 100)
print("Balance:", tracker.balance)

for bad in (-5, "abc"):
    try:
        tracker.add_expense(bad, "Food")
    except ValueError as e:
        print("Rejected", e)


again = BudgetTracker(JsonStorage("tracker_test.json"))
print("Balance after relaod:", again.balance)
for s in again.budget_statuses():
    print(f"{s.category}: spent {s.spent} of {s.limit}, "
          f"remaining {s.remaining}, exceeded: {s.exceeded}")
    