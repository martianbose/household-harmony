from src.scheduler.rotation import Chore, MemberCapacity, assign_chores
from src.ledger.household_ledger import Expense, requires_heads_up, split_equal

def test_rotation():
    members = [MemberCapacity("low", 0.4, 20.0), MemberCapacity("high", 1.4, 0.0)]
    chores = [Chore("scrub", 30, 2.0, urgent=True), Chore("dishes", 20, 1.2)]
    plan = assign_chores(members, chores)
    assert "scrub" in plan["high"]

def test_ledger():
    exps = [Expense("groceries", 100.0, "needs", "a"), Expense("lamp", 90.0, "shared_comfort", "b")]
    bal = split_equal(exps, ["a", "b"])
    assert bal["a"] + bal["b"] == 0.0
    assert requires_heads_up(exps[1], 75.0) is True
    assert requires_heads_up(exps[0], 75.0) is False
