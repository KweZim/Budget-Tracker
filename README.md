# Budget Tracker

A personal budget tracker written in python

## Features
- Record transactions made such as income and expenses which have categories, descriptions and dates
- Monthly budgets set for categories
- Data saved and loaded using a JSON file
Two interfaces: the command line and tkinter GUI

## Run it

From the budget_tracker folder:

python main.py       # command-line version
python main_gui.py   # GUI Version

Requires Python 3.10+. tkinter comes with the standard windows installer

## Run the tests

pip install pytest
python -m pytest


## Project structure

budget_tracker/
├── budget_app/
│   ├── models/      Transaction, Account, Budget
│   ├── storage/     Storage (abstract), JsonStorage, InMemoryStorage
│   ├── services/    BudgetTracker
│   ├── cli.py       command-line interface
│   └── gui.py       tkinter interface
├── tests/
├── main.py
└── main_gui.py

## Design

Each layer has one job. The models hold the money rules, the storage is behind an abstract claa so backeneds can be swapped and the `BudgetTracker` is responsible for coordinating them. Both of the interfaces only communicate to `BudgetTracker`.