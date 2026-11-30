# Lab 02: Loan Evaluator

A Streamlit web app that scores a loan application against the Five C's of credit, the same way every time.

For steps with screenshots, open [Lab_2.docx](Lab_2.docx).

## Requirements

| Task | The app must |
|---|---|
| 2.1 | Read one loan application (PDF or DOCX) |
| 2.2 | Score Character, Capacity, Capital, Collateral and Conditions from 1 to 5 using `rubric.json` |
| 2.3 | Calculate the weighted total out of 100 |
| 2.4 | Give the decision: Approve, Approve with Conditions, Refer or Decline |
| 2.5 | If Capacity scores 1, make the decision Decline |
| 2.6 | Show the sentence from the document behind each score |

## You need

- Google account
- [ngrok](https://dashboard.ngrok.com/signup) account
- Claude API key

## Run in Google Colab

1. Open [Lab_2.ipynb in Colab](https://colab.research.google.com/github/musthaq-llm/lab-problem-statements/blob/main/02-loan-evaluator/Lab_2.ipynb).
2. Copy your token from the [ngrok authtoken page](https://dashboard.ngrok.com/get-started/your-authtoken).
3. In Colab, select the key icon (**Secrets**). Add a secret named `NGROK_AUTH_TOKEN`, paste your token and turn on **Notebook access**.
4. Run the first two code cells in order.
5. Open the public URL and select **Visit Site**.
6. Enter your Claude API key, choose an application and select **Evaluate**.
7. When you finish, run the last cell to stop the app.

## Run on your computer

You need Python 3.10 or newer and Git.

```
git clone https://github.com/musthaq-llm/lab-problem-statements.git
cd lab-problem-statements/02-loan-evaluator
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501` and enter your Claude API key.

## Test

Evaluate all five applications as PDF and DOCX. Check tasks 2.1 to 2.6 for each one. For application 01:

| Character | Capacity | Capital | Collateral | Conditions | Total | Decision |
|---|---|---|---|---|---|---|
| 5 | 5 | 5 | 4 | 5 | 96 | Approve |

## Understand the code

| File | Purpose |
|---|---|
| `Lab_2.docx` | Step-by-step guide |
| `Lab_2.ipynb` | Starts the app in Colab |
| `app.py` | Page header and sidebar |
| `src/main.py` | Main screen |
| `src/document_reader.py` | Reads PDF and DOCX (2.1) |
| `src/evaluator.py` | Gets scores and evidence using Claude Agent SDK (2.2, 2.6) |
| `src/scoring.py` | Total, decision and Capacity rule (2.3 to 2.5) |
| `src/validate.py` | Checks the evidence (2.6) |
| `configuration/rubric.json` | Sample scoring rules |
| `input-documents/` | Five fictional applications |
| `output-format/` | Result template and one example |
| `style/`, `image/` | Design and logo |
| `requirements.txt` | Python packages |
