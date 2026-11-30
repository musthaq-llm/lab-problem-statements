"""Tasks 2.2 and 2.6: Ask Claude for the scores and evidence.

Use the Claude Agent SDK (claude_agent_sdk). Do not use the normal Claude API.
"""


def score_application(document_text, rubric):
    """Return a score and an evidence sentence for each of the Five C's.

    The result must look like this:
    {
        "Character": {"score": 1, "evidence": "Sentence from the document."},
        "Capacity": {...}, "Capital": {...}, "Collateral": {...}, "Conditions": {...}
    }
    """
    # TODO: Build a prompt from the rubric and the document.
    # TODO: Call Claude with the Agent SDK and return the scores.
    raise NotImplementedError("Tasks 2.2 and 2.6 are not built yet.")
