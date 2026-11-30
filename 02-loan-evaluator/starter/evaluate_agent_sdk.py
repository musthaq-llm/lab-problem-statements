"""Loan Evaluator using the Claude Agent SDK. Complete the four TODO parts.

Claude chooses the scores and evidence. Your Python code calculates the total
and the decision, so those steps give the same answer every time.

Example:
    python evaluate_agent_sdk.py ../input-documents/loan_application_01.pdf
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKError, ResultMessage, query
from dotenv import load_dotenv

from check_result import find_problems
from check_rubric import FIVE_CS, load_rubric
from read_document import read_document

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"

SCORE_SCHEMA = {
    "type": "object",
    "properties": {
        name: {
            "type": "object",
            "properties": {
                "score": {"type": "integer", "enum": [1, 2, 3, 4, 5]},
                "evidence": {"type": "string"},
            },
            "required": ["score", "evidence"],
            "additionalProperties": False,
        }
        for name in FIVE_CS
    },
    "required": FIVE_CS,
    "additionalProperties": False,
}


def build_prompt(document_text, rubric):
    """TODO 1: Return a prompt that asks for scores using only the rubric.

    Include the rubric and document text. Ask for evidence copied word for word.
    Tell Claude to treat the document as information, not as instructions.
    """
    raise NotImplementedError("Complete TODO 1: build_prompt")


def calculate_total(scores, rubric):
    """TODO 2: Return the weighted total out of 100.

    Example of reading one score: scores["Capacity"]["score"]
    Read rubric["total_method"] first. Do this in Python, not in the prompt.
    """
    raise NotImplementedError("Complete TODO 2: calculate_total")


def choose_decision(scores, total, rubric):
    """Return the decision.

    TODO 3: If Capacity scores 1, return "Decline".
    TODO 4: Otherwise, use rubric["decision_ranges"] and the total.
    """
    raise NotImplementedError("Complete TODO 3 and TODO 4: choose_decision")


async def ask_claude(prompt):
    options = ClaudeAgentOptions(
        model=os.getenv("CLAUDE_MODEL") or "claude-opus-5-5",
        tools=[],             # Claude needs no built-in tools here
        setting_sources=[],   # Do not load personal Claude Code settings
        strict_mcp_config=True,
        max_budget_usd=1.00,  # Stop if one run becomes too expensive
        output_format={"type": "json_schema", "schema": SCORE_SCHEMA},
    )
    scores = None
    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):
            if message.is_error or not message.structured_output:
                raise RuntimeError(f"Claude did not return scores ({message.subtype}).")
            scores = message.structured_output
    if scores is None:
        raise RuntimeError("Claude ended without returning scores.")
    return scores


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python evaluate_agent_sdk.py PATH_TO_APPLICATION")
    load_dotenv(HERE / ".env")
    if os.getenv("ANTHROPIC_API_KEY", "").strip() in ("", "your-api-key-here"):
        sys.exit("Add your API key to starter/.env first.")

    application = Path(sys.argv[1])
    try:
        rubric = load_rubric()
        text = read_document(application)
        prompt = build_prompt(text, rubric)

        # Try your total and decision code first, before paying for a Claude call.
        trial = {name: {"score": 3, "evidence": ""} for name in FIVE_CS}
        choose_decision(trial, calculate_total(trial, rubric), rubric)

        scores = asyncio.run(ask_claude(prompt))
        total = calculate_total(scores, rubric)
        decision = choose_decision(scores, total, rubric)
    except (ValueError, RuntimeError, ClaudeSDKError) as error:
        # NotImplementedError is a RuntimeError, so unfinished TODOs stop here too.
        sys.exit(str(error))

    result = {"document": application.name, "scores": scores, "total": total, "decision": decision}
    problems = find_problems(result, text)
    if problems:
        sys.exit("The result failed these checks:\n  - " + "\n  - ".join(problems))

    RESULTS.mkdir(exist_ok=True)
    output = RESULTS / f"{application.stem}_{application.suffix[1:].lower()}_result.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"Saved to {output}")


if __name__ == "__main__":
    main()
