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

        notebook = ttk.Notebook(self)
        notebook.pack(fill= "both", expand = True, padx = 5, pady = 5)
        transactions_tab = ttk.Frame(notebook)
        budgets_tab = ttk.Frame(notebook)
        notebook.add(transactions_tab, text = "Transactions")
        notebook.add(budgets_tab, text = "Budgets")

        self._build_form(transactions_tab)
        self._build_table(transactions_tab)
        self._build_budgets(budgets_tab)
        self.refresh()

    def _build_form(self, parent) -> None:
        form = ttk.LabelFrame(parent, text="Add transaction", padding = 10)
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

    def _build_table(self, parent) -> None:
        frame = ttk.LabelFrame(parent, text= "Transaction", padding = 10)
        frame.pack(fill= "both", expand= True, padx = 10, pady = 5)

        columns = ("date", "category", "description", "amount")
        self.table = ttk.Treeview(frame, columns= columns, show = "headings", height= 8)

        settings = {
            "date": ("Date", 90, "w"),
            "category": ("Category", 110, "w"),
            "description": ("Description", 200, "w"),
            "amount": ("Amount", 90, "e",)
        }
        for column, (title, width, anchor) in settings.items():
            self.table.heading(column, text = title)
            self.table.column(column, width= width, anchor= anchor)

        self.table.tag_configure("expense", foreground= "#c0392b")
        self.table.tag_configure("income", foreground= "#1e8449")

        scrollbar = ttk.Scrollbar(frame, orient = "vertical", command = self.table.yview)
        self.table.configure(yscrollcommand= scrollbar.set)
        self.table.pack(side = "left", fill = "both", expand=True)
        scrollbar.pack(side= "right", fill= "y")

    def _build_budgets(self, parent) -> None:
        form = ttk.LabelFrame(parent, text= "Set monthly budget", padding = 10)
        form.pack(fill = "x", padx = 10, pady = 5)

        self.budget_category_var = tk.StringVar()
        self.budget_limit_var = tk.StringVar()
        ttk.Label(form, text = "Category").grid(row = 0, column= 0, sticky= "w")
        ttk.Entry(form, textvariable= self.budget_category_var, width = 18).grid(
            row = 0, column= 1, padx = 5)
        ttk.Label(form, text= "Monthly Limit").grid(row=0, column=2, sticky= "w")
        ttk.Entry(form, textvariable= self.budget_limit_var, width=10).grid(
            row=0, column=3, padx=5)
        ttk.Button(form, text= "Set", command= self.on_set_budget).grid(
            row=0, column=4, padx=5)

        frame = ttk.LabelFrame(parent, text= "This month", padding=10)
        frame.pack(fill= "both", expand= True, padx = 10, pady=5)

    
        settings = {
            "category": ("Category", 120, "w"),
            "spent": ("Spent", 80, "e"),
            "limit": ("Limit", 80, "e"),
            "remaining": ("Remaining", 90, "e"),
            "status": ("Status", 100, "w")
        }
        self.budget_table = ttk.Treeview(
                    frame, columns=tuple(settings), show="headings", height=8)
        for column, (title, width, anchor) in settings.items():
            self.budget_table.heading(column, text=title)
            self.budget_table.column(column, width=width, anchor=anchor)

        self.budget_table.tag_configure("over", foreground="#c0392b")
        self.budget_table.tag_configure("ok", foreground="#1e8449")
        self.budget_table.pack(fill="both", expand= True)

    def on_set_budget(self) -> None:
        try:
            self.tracker.set_budget(
                self.budget_category_var.get(), self.budget_limit_var.get())
        except ValueError as e:
            messagebox.showerror("Couldn't set budget", str(e))
            return
        self.budget_category_var.set("")
        self.budget_limit_var.set("")
        self.refresh()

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

        self.budget_table.delete(*self.budget_table.get_children())
        for s in self.tracker.budget_statuses():
            self.budget_table.insert(
                "", "end",
                values = (s.category, f"{s.spent:.2f}", f"{s.limit:.2f}",
                          f"{s.remaining:.2f}",
                          "Over budget" if s.exceeded else "OK"),
                tags = ("over" if s.exceeded else "ok",),     
            )