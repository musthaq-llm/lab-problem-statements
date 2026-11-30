# Lab 03: Resume Scorer

Use Claude Code Desktop to build a tool that scores a resume the same way every time.

For the student manual, open [Lab_3.docx](Lab_3.docx).

## Requirements

| Task | Your tool must |
|---|---|
| 3.1 | Read one resume (PDF or DOCX) |
| 3.2 | Score Experience, Skills and Education from 1 to 5 |
| 3.3 | Calculate the total out of 15 |
| 3.4 | Show the sentence from the resume behind each score |

## You need

- Claude Code Desktop (see [Lab 01](../01-setup-lab/README.md))
- Python 3.10 or newer
- Git

## Files

| File | Purpose |
|---|---|
| `Lab_3.docx` | Student manual |
| `sample-resumes/` | Five fictional resumes (PDF and DOCX) |
| `configuration/scoring_guidelines.json` | Sample scoring rules |
| `output-format/` | Result template and one example |
| `prompts/lab_prompts.md` | Prompts for Claude Code |
| `requirements.txt` | Python packages |

## Steps

1. Get the files:

   ```
   git clone https://github.com/musthaq-llm/lab-problem-statements.git
   ```

2. Open Claude Code Desktop and select the **Code** tab (the **</>** icon).
3. Choose **This computer**, select **Choose folder** and open `03-resume-scorer`.
4. Open `prompts/lab_prompts.md`. Paste the prompts into Claude Code one at a time:
   - Prompt 1: plan
   - Prompt 2: build
   - Prompt 3: score one resume
   - Prompt 4: test all resumes
5. Check tasks 3.1 to 3.4.

## Expected output

For resume 01:

| Experience | Skills | Education | Total |
|---|---|---|---|
| 4 | 5 | 4 | 13 |

Classroom practice only. Do not use real resumes or use the scores for real hiring decisions.
