# Lab 02: Loan Evaluator

## Objective

Banks score loan applications by hand against the Five C's of credit. It is slow, and two analysts often give different answers. Build a tool that does it the same way every time.

> **Rubric pending:** `configuration/rubric.json` is a placeholder. You can set up the tools and read the applications now. Do not score an application until your instructor gives you the official rubric, and do not make up the missing values.

## Requirements

| Task | What your tool must do |
|---|---|
| 2.1 | Read one loan application (PDF or DOCX) |
| 2.2 | Score Character, Capacity, Capital, Collateral and Conditions from 1 to 5 using `rubric.json` |
| 2.3 | Calculate the weighted total out of 100 |
| 2.4 | Give the decision: Approve, Approve with Conditions, Refer or Decline |
| 2.5 | If Capacity scores 1, make the decision Decline |
| 2.6 | Show the sentence from the document behind each score |

## Files provided

| Location | Purpose |
|---|---|
| `input-documents/` | Four fictional applications, each as PDF and DOCX with the same wording |
| `configuration/rubric.json` | Scoring rules (placeholder) |
| `output-format/` | The shape of a result file |
| `starter/read_document.py` | Reads a PDF or DOCX (complete) |
| `starter/check_rubric.py` | Checks that the rubric is ready (complete) |
| `starter/check_result.py` | Checks the rules of your result (complete) |
| `starter/evaluate_agent_sdk.py` | Agent SDK exercise with four TODO parts |
| `results/` | Save your results here. Git ignores them |

## Prerequisites

- Python 3.10 or newer ([download](https://www.python.org/downloads/))
- Git
- For Claude Code Desktop: the Claude desktop app and a Pro, Max, Ultra, Team or Enterprise plan
- For Claude Code command line: one of those plans or a Claude Console account
- For the Agent SDK: a Claude API key. API use is paid for separately from a Claude plan

VS Code is a useful editor, but any editor works.

## Install the Python packages

Open a terminal in `02-loan-evaluator/starter`.

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Test that a document can be read:

```
python read_document.py ../input-documents/loan_application_01.pdf
```

You should see the application text. Then check the rubric:

```
python check_rubric.py
```

Until the official rubric arrives, this prints `rubric.json is not ready` and a list of missing values. That is expected.

## Path A: Claude Code Desktop

1. Open the Claude desktop app and sign in.
2. Select the **Code** tab.
3. In the row under the prompt box, choose the **Local** environment.
4. Select the folder control, choose **Open folder...** and open `02-loan-evaluator`.
5. Ask Claude to read the README, the rubric and the files in `starter`, and to explain the task before writing code.
6. Write your own prompt asking Claude to build the tool in a new file, `starter/evaluate_desktop.py`. Cover all six requirements and the output format.
7. Once the rubric is official, run your tool, save the result and check it (see below).

## Path B: Claude Code command line

1. Install Claude Code.

   Windows PowerShell:

   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```

   macOS, Linux or WSL:

   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```

2. Open a new terminal and run `claude --version`.
3. Go to the `02-loan-evaluator` folder and start Claude. Sign in when asked.

   ```
   claude
   ```

4. Follow steps 5 to 7 of Path A, but build `starter/evaluate_cli.py`.

## Path C: Claude Agent SDK

1. In `starter`, copy the example settings file.

   Windows PowerShell: `Copy-Item .env.example .env`

   macOS or Linux: `cp .env.example .env`

2. Put your API key in `.env`. Never put it in a Python file.
3. Open `evaluate_agent_sdk.py` and complete TODO 1 to TODO 4.
4. Once the rubric is official, run:

   ```
   python evaluate_agent_sdk.py ../input-documents/loan_application_01.pdf
   ```

Each run uses paid API tokens. The starter sets a spending limit of 1 US dollar per run.

## Check your result

For the Path C example, run this from `starter`:

```
python check_result.py ../results/loan_application_01_pdf_result.json ../input-documents/loan_application_01.pdf
```

Expected output:

```
All basic checks passed.
```

The checker looks at score ranges, whether each evidence text is in the document, the decision name and the Capacity rule. It does **not** recalculate your total or judge your scores, so check those against the rubric yourself.

## Test that it works the same way every time

1. Run the same PDF three times and compare the scores.
2. Run the DOCX version of the same application. It has the same wording.
3. If a score changes, make your prompt or the rubric wording clearer.

Calculate the total and decision in Python, so the same scores always give the same answer. Claude's own scores can still vary between runs.

## Troubleshooting

| Problem | What to do |
|---|---|
| `python` is not recognized | Install Python, tick **Add Python to PATH**, then open a new terminal. On Windows, also try `py` |
| PowerShell blocks `Activate.ps1` | Skip activation and use `.venv\Scripts\python` instead of `python` |
| `No module named ...` | Activate `.venv`, then install `requirements.txt` again |
| `rubric.json is not ready` | Expected while the rubric is a placeholder. Ask your instructor |
| `Add your API key to starter/.env first.` | Create `.env` inside `starter` and add your key |
| Authentication or credit error | Check the key and your balance in the Claude Console |
| `claude` is not recognized | Close the terminal and open a new one |
| `Complete TODO ...` | Finish that part of `evaluate_agent_sdk.py` |
| Evidence was not found | Copy the sentence exactly, without changing words |
| No text found in a PDF | The PDF is scanned. Use a PDF with selectable text |

## Data notice

All people, businesses and amounts are fictional. Do not use real loan applications in this lab. This is a learning exercise and must not be used for real lending decisions.
