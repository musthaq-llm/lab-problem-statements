"""Check whether rubric.json is ready to use. This file is complete.

Example:
    python check_rubric.py
"""
import json
import sys
from pathlib import Path

RUBRIC_PATH = Path(__file__).resolve().parent.parent / "configuration" / "rubric.json"
FIVE_CS = ["Character", "Capacity", "Capital", "Collateral", "Conditions"]
DECISIONS = ["Approve", "Approve with Conditions", "Refer", "Decline"]


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def find_problems(rubric):
    problems = []
    if rubric.get("status") != "OFFICIAL":
        problems.append("status is not OFFICIAL")
    for field in ("total_method", "no_evidence_rule"):
        if not is_text(rubric.get(field)):
            problems.append(f"{field} is missing")

    weights = []
    for name in FIVE_CS:
        criterion = rubric.get("criteria", {}).get(name, {})
        weights.append(criterion.get("weight"))
        if not is_number(weights[-1]) or weights[-1] < 0:
            problems.append(f"{name}: weight is missing or is not a valid number")
        levels = criterion.get("levels", {})
        missing = [n for n in "12345" if not is_text(levels.get(n))]
        if missing:
            problems.append(f"{name}: no description for score {', '.join(missing)}")
    if all(is_number(w) for w in weights) and abs(sum(weights) - 100) > 0.001:
        problems.append(f"weights add up to {sum(weights)}, not 100")

    for decision in DECISIONS:
        limits = rubric.get("decision_ranges", {}).get(decision, {})
        low, high = limits.get("min"), limits.get("max")
        if not is_number(low) or not is_number(high):
            problems.append(f"{decision}: min or max is missing")
        elif low > high:
            problems.append(f"{decision}: min is larger than max")
    return problems


def load_rubric(path=RUBRIC_PATH):
    try:
        rubric = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read rubric.json: {error}") from error
    problems = find_problems(rubric)
    if problems:
        raise ValueError("rubric.json is not ready:\n  - " + "\n  - ".join(problems))
    return rubric


if __name__ == "__main__":
    try:
        load_rubric()
    except ValueError as error:
        sys.exit(str(error))
    print("rubric.json is ready.")
