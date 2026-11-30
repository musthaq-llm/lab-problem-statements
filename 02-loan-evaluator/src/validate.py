"""Task 2.6: Check the evidence behind each score."""

NO_EVIDENCE = "No evidence found"


def simplify(text):
    """Make spaces and quote marks the same, so line breaks do not matter."""
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("“", '"').replace("”", '"')
    return " ".join(text.split())


def evidence_is_valid(score, evidence, document_text):
    """Return True if the evidence sentence is in the document."""
    evidence = simplify(evidence)
    if evidence == NO_EVIDENCE:
        return score == 1
    return len(evidence) >= 15 and evidence in simplify(document_text)
