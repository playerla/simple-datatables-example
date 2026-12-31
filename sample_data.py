"""Deterministic sample rows, enough to demo the table at scale.
Generated, not stored: no big data file. Progress starts at the
model default (0%); the mock thread moves it."""

SAMPLE_SIZE = 250

_TASKS = ["Invoice", "Reconcile", "Audit", "Payroll", "Tax return",
          "Expense report", "Budget review", "Ledger entry"]
_ACCOUNTANTS = ["Alice", "Bob", "Carol", "David", "Emma", "Frank"]


def sample_todos(size=SAMPLE_SIZE):
    return [{
        "todo": f"{_TASKS[i % len(_TASKS)]} #{i + 1}",
        "accountant": _ACCOUNTANTS[i % len(_ACCOUNTANTS)],
    } for i in range(size)]
