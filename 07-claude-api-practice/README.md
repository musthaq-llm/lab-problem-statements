# Lab 07: Claude API Practice

Practice calling Claude from Python with five short exercises.

For steps with screenshots, open [Lab_7.docx](Lab_7.docx).

## Requirements

| Task | You will | File |
|---|---|---|
| 7.1 | Send your first prompt and print the reply | `exercise_1_first_prompt.py` |
| 7.2 | Ask the user for the prompt | `exercise_2_ask_user.py` |
| 7.3 | Change the length of the answer | `exercise_3_answer_length.py` |
| 7.4 | Give Claude a role | `exercise_4_role.py` |
| 7.5 | Have a two-message conversation | `exercise_5_conversation.py` |

## You need

- Python 3.10 or newer
- Claude API key with credits (see Lab 1, task 1.3)

## Set up

Open a terminal in this folder.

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

## Run

```
python exercise_1_first_prompt.py
```

Run the other exercises the same way. Then change the prompt, length, role or messages in each file and run it again.

## Files

| File | Purpose |
|---|---|
| `Lab_7.docx` | Step-by-step guide |
| `exercise_1_first_prompt.py` to `exercise_5_conversation.py` | The five exercises |
| `common.py` | Shared setup: loads your key and shows short error messages |
| `requirements.txt` | Python packages |
| `.env.example` | Example settings file |
