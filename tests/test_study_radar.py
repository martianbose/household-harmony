import json
from datetime import date
from pathlib import Path
import pytest
from src.kids.study_radar import StudyCheck, evaluate_study_item

def test_sample_fixture_matches_schema_keys():
    schema = json.loads(Path("schemas/study_check.json").read_text(encoding="utf-8"))
    fixture = json.loads(Path("data/sample_kids_plan.json").read_text(encoding="utf-8"))
    required = set(schema["required"])
    allowed = set(schema["properties"].keys())
    for row in fixture["items"]:
        assert required.issubset(row.keys())
        assert set(row.keys()).issubset(allowed)
        assert row["age_tier"] in schema["properties"]["age_tier"]["enum"]

def test_urgent_low_confidence_triggers_co_study():
    item = StudyCheck("kid-a", "foundation", "Math", date(2026, 12, 28), 2, 20, "fractions")
    res = evaluate_study_item(item, date(2026, 12, 26))
    assert res["action"] == "offer_calm_co_study"
    assert res["tone"] == "supportive_no_blame"

def test_blocker_triggers_unblock():
    item = StudyCheck("kid-b", "guided-autonomy", "Science", date(2027, 1, 10), 4, 30, "lab setup")
    assert evaluate_study_item(item, date(2026, 12, 26))["action"] == "schedule_quick_unblock"

def test_overdue_triggers_replan():
    item = StudyCheck("kid-c", "coach-mode", "History", date(2026, 12, 24), 3, 15, None)
    assert evaluate_study_item(item, date(2026, 12, 26))["action"] == "reset_and_replan"

def test_invalid_confidence_raises():
    with pytest.raises(ValueError):
        StudyCheck("kid-a", "foundation", "Math", date(2026, 12, 28), 6)
