# Lab 02: Loan Evaluator

## Objective

Banks score loan applications by hand against the Five C's of credit. It is slow, and two analysts often give different answers. Use Claude to build a tool that does it the same way every time.

## Tools

- Claude Code Desktop
- Claude Code command line
- Claude Agent SDK

## Files provided

| File | Purpose |
|---|---|
| `input-documents/` | Five fictional loan applications, each as PDF and DOCX |
| `configuration/rubric.json` | Scoring rules, weights and decision ranges |
| `output-format/result_template.json` | Format for your result |

> **Note:** `rubric.json` contains sample rules for practice. Use these rules exactly as written. They are not official bank rules.

## What to build

| Task | Your tool must |
|---|---|
| 2.1 | Read one loan application (PDF or DOCX) |
| 2.2 | Score Character, Capacity, Capital, Collateral and Conditions from 1 to 5 using `rubric.json` |
| 2.3 | Calculate the weighted total out of 100 |
| 2.4 | Give the decision: Approve, Approve with Conditions, Refer or Decline |
| 2.5 | If Capacity scores 1, make the decision Decline |
| 2.6 | Show the sentence from the document behind each score |

## Steps

1. Clone the repository:

   ```
   git clone https://github.com/musthaq-llm/lab-problem-statements.git
   ```

2. Open the `02-loan-evaluator` folder in the tool you are using:
   - **Claude Code Desktop:** open the **Code** tab, choose **Local** and select the folder.
   - **Claude Code command line:** open a terminal in the folder and run `claude`.
   - **Claude Agent SDK:** open a terminal in the folder and run `pip install claude-agent-sdk`. Set your API key as the `ANTHROPIC_API_KEY` environment variable. Do not write it in your code.
3. Write a prompt asking Claude to build the tool for tasks 2.1 to 2.6.
4. Run the tool on one loan application.
5. Save the result in the format of `result_template.json`.
6. Run it again on the same application and check that the result is the same.

## Expected output

- A score from 1 to 5 for each of the Five C's
- The sentence from the document behind each score
- The weighted total out of 100
- The final decision
