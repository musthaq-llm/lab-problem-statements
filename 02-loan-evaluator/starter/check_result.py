"""Check the rules of one result file. This file is complete.

It does not recalculate the total or check whether a score is right.

Example:
    python check_result.py ../results/result.json ../input-documents/loan_application_01.pdf
"""
import json
import sys
from pathlib import Path

from check_rubric import DECISIONS, FIVE_CS, is_number, is_text
from read_document import read_document

MIN_EVIDENCE_LENGTH = 20


def simplify(text):
    """Make spacing and quote marks the same, so line breaks do not matter."""
    for old, new in {"‘": "'", "’": "'", "“": '"', "”": '"'}.items():
        text = text.replace(old, new)
    return " ".join(text.split())


def find_problems(result, document_text):
    if not isinstance(result, dict):
        return ["The result must be a JSON object"]
    problems = []
    text = simplify(document_text)
    scores = result.get("scores")
    scores = scores if isinstance(scores, dict) else {}

    for name in FIVE_CS:
        item = scores.get(name)
        item = item if isinstance(item, dict) else {}
        score, evidence = item.get("score"), item.get("evidence")
        if type(score) is not int or not 1 <= score <= 5:
            problems.append(f"{name}: score must be a whole number from 1 to 5")
        if not is_text(evidence) or len(simplify(evidence)) < MIN_EVIDENCE_LENGTH:
            problems.append(f"{name}: evidence must be a full sentence")
        elif simplify(evidence) not in text:
            problems.append(f"{name}: evidence was not found in the document")

    total = result.get("total")
    if not is_number(total) or not 0 <= total <= 100:
        problems.append("total must be a number from 0 to 100")

    decision = result.get("decision")
    if decision not in DECISIONS:
        problems.append("decision must be one of: " + ", ".join(DECISIONS))
    capacity = scores.get("Capacity")
    if isinstance(capacity, dict) and capacity.get("score") == 1 and decision != "Decline":
        problems.append("Capacity scores 1, so the decision must be Decline")
    return problems


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python check_result.py RESULT_JSON APPLICATION_FILE")
    try:
        result = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        text = read_document(sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"Cannot check the result: {error}")

    problems = find_problems(result, text)
    if isinstance(result, dict) and result.get("document") != Path(sys.argv[2]).name:
        problems.insert(0, "document does not match the application file name")
    if problems:
        sys.exit("Please fix:\n  - " + "\n  - ".join(problems))
    print("All basic checks passed.")


if __name__ == "__main__":
    main()
