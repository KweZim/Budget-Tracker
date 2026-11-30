from budget_app.cli import CLI
from budget_app.services.tracker import BudgetTracker
from budget_app.storage.json_storage import JsonStorage

if __name__ == "__main__":
    tracker = BudgetTracker(JsonStorage("budget_data.json"))
    CLI(tracker).run()