# Lab 02: Loan Evaluator

Build a Streamlit web app that scores a loan application against the Five C's of credit, the same way every time.

## Requirements

| Task | Your app must |
|---|---|
| 2.1 | Read one loan application (PDF or DOCX) |
| 2.2 | Score Character, Capacity, Capital, Collateral and Conditions from 1 to 5 using `rubric.json` |
| 2.3 | Calculate the weighted total out of 100 |
| 2.4 | Give the decision: Approve, Approve with Conditions, Refer or Decline |
| 2.5 | If Capacity scores 1, make the decision Decline |
| 2.6 | Show the sentence from the document behind each score |

## Tools

- Claude Code Desktop or command line, to build the app
- Claude Agent SDK, inside the app. Do not use the normal Claude API
- Streamlit
- Python 3.10 or newer
- Git
- Claude API key

## Files

| File | Purpose |
|---|---|
| `input-documents/` | Five fictional loan applications (PDF and DOCX) |
| `configuration/rubric.json` | Sample scoring rules |
| `output-format/` | Result template and one example |
| `image/`, `style/` | Logo and optional design |
| `app.py`, `src/` | Starter files to complete |

## Steps

### 1. Get the files

```
git clone https://github.com/musthaq-llm/lab-problem-statements.git
cd lab-problem-statements/02-loan-evaluator
```

### 2. Install

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Put your API key in `.env`. Never upload this file to GitHub.

### 3. Build

Open the `02-loan-evaluator` folder in Claude Code. Write your own prompts to complete these files in order:

| Order | File | Build | Task |
|---|---|---|---|
| 1 | `src/document_reader.py` | Read PDF and DOCX files | 2.1 |
| 2 | `src/scoring.py` | Total, decision, Capacity rule and evidence check | 2.3 to 2.6 |
| 3 | `src/evaluator.py` | Scores and evidence using Claude Agent SDK | 2.2, 2.6 |
| 4 | `app.py` | Web page | All |

### 4. Run

```
streamlit run app.py
```

Open `http://localhost:8501`, upload an application and evaluate it.

### 5. Test

Test all five applications as PDF and DOCX. Check tasks 2.1 to 2.6 for each one.

## Expected output

The app shows five scores with evidence, the total and the decision. For application 01:

| Character | Capacity | Capital | Collateral | Conditions | Total | Decision |
|---|---|---|---|---|---|---|
| 5 | 5 | 5 | 4 | 5 | 96 | Approve |
