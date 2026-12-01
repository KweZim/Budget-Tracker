from budget_app.gui import BudgetApp
from budget_app.services.tracker import BudgetTracker
from budget_app.storage.json_storage import JsonStorage


if __name__ == "__main__":
    tracker = BudgetTracker(JsonStorage("budget_data.json"))
    BudgetApp(tracker).mainloop()