"""Deterministic sample rows, enough to demo the table and the
component list at scale. Generated, not stored: no big data file."""

SAMPLE_SIZE = 1000

_TASKS = ["Invoice", "Reconcile", "Audit", "Payroll", "Tax return",
          "Expense report", "Budget review", "Ledger entry"]
_ACCOUNTANTS = ["Alice", "Bob", "Carol", "David", "Emma", "Frank"]


def sample_todos(size=SAMPLE_SIZE):
    return [{
        "todo": f"{_TASKS[i % len(_TASKS)]} #{i + 1}",
        "accountant": _ACCOUNTANTS[i % len(_ACCOUNTANTS)],
        "progress": f"{(i * 37) % 101}%",
    } for i in range(size)]
