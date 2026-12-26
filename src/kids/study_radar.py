from __future__ import annotations
from dataclasses import dataclass
from datetime import date

VALID_TIERS = {"foundation", "guided-autonomy", "coach-mode"}

@dataclass(frozen=True)
class StudyCheck:
    learner_alias: str
    age_tier: str
    subject: str
    due_date: date
    confidence: int
    focused_minutes: int = 0
    blocker: str | None = None

    def __post_init__(self) -> None:
        if self.age_tier not in VALID_TIERS:
            raise ValueError(f"Invalid age_tier: {self.age_tier}")
        if not 1 <= self.confidence <= 5:
            raise ValueError("confidence must be between 1 and 5")
        if self.focused_minutes < 0:
            raise ValueError("focused_minutes cannot be negative")

def evaluate_study_item(item: StudyCheck, today: date) -> dict[str, str]:
    days_left = (item.due_date - today).days
    if days_left < 0:
        action = "reset_and_replan"
    elif days_left <= 2 and item.confidence <= 2:
        action = "offer_calm_co_study"
    elif item.blocker and item.blocker.strip():
        action = "schedule_quick_unblock"
    elif days_left <= 5 and item.confidence <= 3:
        action = "light_check_in"
    else:
        action = "on_track"
    tone = "supportive_no_blame" if action != "on_track" else "effort_praise"
    return {"learner_alias": item.learner_alias, "subject": item.subject, "action": action, "tone": tone}
