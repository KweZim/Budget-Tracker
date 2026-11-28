from decimal import Decimal
from .transactions import Transaction

class Account:
    def __init__(self, name: str):
        self.name = name
        self.transactions: list[Transaction] = []

    def add_transaction(self, transaction: Transaction) -> None:
        self.transactions.append(transaction)