from dataclasses import dataclass

@dataclass(frozen=True)
class Expense:
    item: str
    amount: float
    category: str
    paid_by: str

def split_equal(expenses, members):
    if not members:
        raise ValueError("members must not be empty")
    bal = {m: 0.0 for m in members}
    for exp in expenses:
        if exp.amount < 0:
            raise ValueError("expense amount cannot be negative")
        share = exp.amount / len(members)
        for m in members:
            bal[m] -= share
        if exp.paid_by in bal:
            bal[exp.paid_by] += exp.amount
    return {k: round(v, 2) for k, v in bal.items()}

def requires_heads_up(expense, threshold):
    return expense.category != "needs" and expense.amount >= threshold
