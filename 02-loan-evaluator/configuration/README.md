# About rubric.json

**Status: PLACEHOLDER.** The official scoring rules have not been supplied, so every scoring value is `null`.

| Field | What goes here |
|---|---|
| `total_method` | One sentence explaining how the 1 to 5 scores become a total out of 100 |
| `no_evidence_rule` | What to do when no sentence supports a score |
| `criteria.<name>.weight` | A number. This file format expects the five weights to add up to 100 |
| `criteria.<name>.levels` | A description of each score from 1 to 5 |
| `decision_ranges` | The lowest and highest total for each decision |

The rule "Capacity scores 1 means Decline" is official, so it is written in the lab README and does not depend on this file.

After the approved values are added and `status` is `OFFICIAL`, run this from the `starter` folder:

```
python check_rubric.py
```
