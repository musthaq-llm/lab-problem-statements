"""Tasks 2.3 to 2.6: Total, decision and evidence check.

This file uses plain Python, so the same scores always give the same answer.
Do not ask Claude to do these steps when the app runs.
"""


def calculate_total(scores, rubric):
    """Task 2.3: Return the weighted total out of 100."""
    # TODO: Follow "total_method" in rubric.json.
    raise NotImplementedError("Task 2.3 is not built yet.")


def choose_decision(scores, total, rubric):
    """Tasks 2.4 and 2.5: Return the decision."""
    # TODO: If Capacity scores 1, return "Decline".
    # TODO: Otherwise, use "decision_ranges" in rubric.json.
    raise NotImplementedError("Tasks 2.4 and 2.5 are not built yet.")


def evidence_is_in_document(evidence, document_text):
    """Task 2.6: Return True if the evidence sentence is in the document."""
    # TODO: Ignore differences in spaces and line breaks.
    # TODO: Think about what to do with "No evidence found".
    raise NotImplementedError("Task 2.6 is not built yet.")
