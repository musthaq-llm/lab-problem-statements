"""Tasks 2.3 to 2.5: Total and decision.

This file uses plain Python, so the same scores always give the same answer.
"""


def calculate_total(scores, rubric):
    """Task 2.3: Return the weighted total out of 100."""
    total = 0
    for name, criterion in rubric["criteria"].items():
        total += scores[name]["score"] / 5 * criterion["weight"]
    return round(total, 2)


def choose_decision(scores, total, rubric):
    """Tasks 2.4 and 2.5: Return the decision."""
    if scores["Capacity"]["score"] == 1:
        return "Decline"
    for decision, limits in rubric["decision_ranges"].items():
        if limits.get("at_least", 0) <= total < limits.get("less_than", 101):
            return decision
    raise ValueError(f"No decision found for total {total}.")
