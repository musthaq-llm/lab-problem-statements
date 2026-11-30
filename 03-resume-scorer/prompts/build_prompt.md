# Build prompt

Paste this prompt into Claude Code Desktop.

```
Build a resume scorer in Python in this folder. Create resume_scorer.py.

1. Read one resume (PDF or DOCX) given as a file path.
2. Read configuration/scoring_guidelines.json and follow its rules exactly.
3. Score Experience, Skills and Education from 1 to 5.
4. Calculate the total out of 15.
5. Show the sentence from the resume behind each score, copied word for word.
6. Check that each sentence is in the resume.
7. Print the result and save it in a results folder, using the fields in output-format/result_template.json.

Use fixed rules in Python for the scores, so the same resume always gets the same result.
Do not call an AI model from the tool. Do not use file names or candidate names to decide scores.
Explain your plan first. After I agree, build the tool and test it with every file in sample-resumes.
```
