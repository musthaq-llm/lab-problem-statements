# Lab 03: Resume Scorer

Use Claude Code Desktop to build a tool that scores a resume the same way every time.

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
| `sample-resumes/` | Five fictional resumes (PDF and DOCX) |
| `configuration/scoring_guidelines.json` | Sample scoring rules |
| `output-format/` | Result template and one example |
| `prompts/build_prompt.md` | Prompt for Claude Code |
| `requirements.txt` | Python packages |

## Steps

### 1. Get the files

```
git clone https://github.com/musthaq-llm/lab-problem-statements.git
cd lab-problem-statements/03-resume-scorer
python -m pip install -r requirements.txt
```

### 2. Open the folder

Open Claude Code Desktop and select the **Code** tab (the **</>** icon). Choose **This computer**, select **Choose folder** and open `03-resume-scorer`.

### 3. Build

Paste the prompt from `prompts/build_prompt.md`. Read the plan, then ask Claude to build the tool.

### 4. Run

```
python resume_scorer.py sample-resumes/resume_01.pdf
```

### 5. Test

Score all five resumes as PDF and DOCX. Run the same resume three times. The result must not change.

## Expected output

For resume 01:

| Experience | Skills | Education | Total |
|---|---|---|---|
| 4 | 5 | 4 | 13 |

Classroom practice only. Do not use real resumes or use the scores for real hiring decisions.
