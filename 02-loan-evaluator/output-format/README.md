# Output format

Save your result as JSON in the `results` folder. `result_template.json` shows the shape. Replace every `null` and empty string.

| Field | Value |
|---|---|
| `document` | File name of the application |
| `scores.<name>.score` | Whole number from 1 to 5 |
| `scores.<name>.evidence` | A sentence copied exactly from the application |
| `total` | Weighted total, from 0 to 100 |
| `decision` | `Approve`, `Approve with Conditions`, `Refer` or `Decline` |

The template has no sample scores because the official rubric is pending.
