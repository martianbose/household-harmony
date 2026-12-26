from dataclasses import dataclass

@dataclass(frozen=True)
class MemberCapacity:
    member_id: str
    capacity: float
    recent_dread_load: float = 0.0

@dataclass(frozen=True)
class Chore:
    chore_id: str
    effort_minutes: int
    dread_weight: float = 1.0
    urgent: bool = False

def assign_chores(members, chores):
    if not members:
        raise ValueError("members must not be empty")
    loads = {m.member_id: m.recent_dread_load for m in members}
    caps = {m.member_id: max(0.2, float(m.capacity)) for m in members}
    plan = {m.member_id: [] for m in members}
    ordered = sorted(chores, key=lambda c: (not c.urgent, -(c.effort_minutes * c.dread_weight)))
    for chore in ordered:
        target = min(members, key=lambda m: (loads[m.member_id] / caps[m.member_id], len(plan[m.member_id]))).member_id
        plan[target].append(chore.chore_id)
        loads[target] += chore.effort_minutes * chore.dread_weight
    return plan
