# Lab 03 prompts

Paste these prompts into Claude Code Desktop, one at a time.

## Prompt 1: Plan

```
Read README.md, configuration/scoring_guidelines.json and output-format/result_template.json.
Plan a Python tool named resume_scorer.py that does the following:

1. Read one resume (PDF or DOCX) given as a file path.
2. Follow the rules in scoring_guidelines.json exactly.
3. Score Experience, Skills and Education from 1 to 5.
4. Calculate the total out of 15.
5. Show the sentence from the resume behind each score, copied word for word.
6. Check that each sentence is in the resume.
7. Print the result and save it in a results folder, using the fields in result_template.json.

Use fixed rules in Python, so the same resume always gets the same result.
Do not call an AI model from the tool. Do not use file names or candidate names to decide scores.
Show me the plan. Do not write code yet.
```

## Prompt 2: Build

```
The plan is good. Install the packages in requirements.txt and build resume_scorer.py.
```

## Prompt 3: Score one resume

```
Run resume_scorer.py on sample-resumes/resume_01.pdf. Show the three scores, the total and the sentence behind each score.
```

## Prompt 4: Test

```
Run resume_scorer.py on every PDF and DOCX file in sample-resumes, three times each.
Show one table with the scores and total for each file. Tell me if any result changes,
or if the PDF and DOCX of the same resume give different results.
```
