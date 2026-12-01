import datetime as dt
import tkinter as tk
from tkinter import messagebox, ttk

from budget_app.services.tracker import BudgetTracker


class BudgetApp(tk.Tk):
    def __init__(self, tracker: BudgetTracker):
        super().__init__()
        self.tracker = tracker
        self.title("Budget Tracker")
        self.geometry("620x600")

        self.balance_var = tk.StringVar()
        ttk.Label(
            self, textvariable=self.balance_var, font=("Segoe UI", 16, "bold")
        ).pack(pady=10)

        self._build_form()
        self._build_table()
        self.refresh()

    def _build_form(self) -> None:
        form = ttk.LabelFrame(self, text="Add transaction", padding = 10)
        form.pack(fill="x", padx = 10, pady = 5)

        self.kind_var = tk.StringVar(value = "expense")
        ttk.Radiobutton(form, text = "Expense", variable = self.kind_var,
                        value = "expense").grid(row = 0, column= 0, sticky= "w")
        ttk.Radiobutton(form, text= "Income", variable= self.kind_var,
                        value= "income").grid(row= 0, column= 1, sticky= "w")

        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.description_var = tk.StringVar()
        self.date_var = tk.StringVar()

        fields = [
            ("Amount", self.amount_var),
            ("Category", self.category_var),
            ("Description", self.description_var),
            ("Date (YYYY-MM-DD, blank = today)", self.date_var),
        ]

        for row, (label, var) in enumerate(fields, start= 1):
            ttk.Label(form, text= label).grid(row = row, column= 0, sticky = "w", pady = 2)
            ttk.Entry(form, textvariable= var, width = 30).grid(row = row, column= 1, pady = 2)

            ttk.Button(form, text= "Add", command = self.on_add).grid(
                row = 5, column= 0, columnspan= 2, pady = 8
            )

    def _build_table(self) -> None:
        frame = ttk.LabelFrame(self, text= "Transaction", padding = 10)
        frame.pack(fill= "both", expand= True, padx = 10, pady = 5)

        columns = ("date", "category", "description", "amount")
        self.table = ttk.Treeview(frame, columns= columns, show = "headings", height= 8)

        settings = {
            "date": ("Date", 90, "w"),
            "category": ("category", 110, "w"),
            "description": ("Description", 200, "w"),
            "amount": ("Amount", 90, "e",)
        }
        for column, (title, width, anchor) in settings.items():
            self.table.heading(column, text = title)
            self.table.column(column, width= width, anchor= anchor)

        self.table.tag_configure("expense", foreground= "#c0393b")
        self.table.tag_configure("income", foreground= "#1e8449")

        scrollbar = ttk.Scrollbar(frame, orient = "vertical", command = self.table.yview)
        self.table.configure(yscrollcommand= scrollbar.set)
        self.table.pack(side = "left", fill = "both", expand=True)
        scrollbar.pack(side= "right", fill= "y")

    def on_add(self) -> None:
        try:
            date = self._parse_date(self.date_var.get())
            if self.kind_var.get() == "income":
                add = self.tracker.add_income
            else:
                add = self.tracker.add_expense
            add(self.amount_var.get(), self.category_var.get(),
                self.description_var.get(), date)
        except ValueError as e:
            messagebox.showerror("Couldn't add transaction", str(e))
            return
        self._clear_form()
        self.refresh()

    @staticmethod
    def _parse_date(raw: str) -> dt.date | None:
        raw = raw.strip()
        if not raw:
            return None
        try:
            return dt.date.fromisoformat(raw)
        except ValueError:
            raise ValueError("Date must look like 2026-11-12.") from None

    def _clear_form(self) -> None:
        for var in (self.amount_var, self.category_var,
                    self.description_var, self.date_var):
            var.set("")

    def refresh(self) -> None:
        self.balance_var.set(f"Balance: {self.tracker.balance:.2f}")

        self.table.delete(*self.table.get_children())
        newest_first = sorted(
            self.tracker.account.transactions, key = lambda t: t.date, reverse= True
        )

        for t in newest_first:
            tag = "expense" if t.is_expense else "income"
            self.table.insert(
                "", "end",
                values = (t.date.isoformat(), t.category, t.description, f"{t.amount:.2f}"),
                tags = (tag,),
            )