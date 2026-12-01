import tkinter as tk
from tkinter import ttk

from budget_app.services.tracker import BudgetTracker


class BudgetApp(tk.Tk):
    def __init__(self, tracker: BudgetTracker):
        super().__init__()
        self.tracker = tracker
        self.title("Budget Tracker")
        self.geometry("600x400")

        self.balance_var = tk.StringVar()
        ttk.Label(
            self, textvariable=self.balance_var, font=("Segoe UI", 16, "bold")
        ).pack(pady=10)

        self.refresh()

    def refresh(self) -> None:
        self.balance_var.set(f"Balance: {self.tracker.balance:.2f}")