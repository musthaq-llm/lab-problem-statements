# Lab 04: Sales Database Operations

A Streamlit web app for a small sales system on a PostgreSQL database, where a recorded sale never changes.

For steps with screenshots, open [Lab_4.docx](Lab_4.docx).

## Requirements

| Task | The app must |
|---|---|
| 4.1 | Use three tables: customer, product and sales |
| 4.2 | Add and browse records using forms |
| 4.3 | Do the same work by chatting with Claude |
| 4.4 | Allow only adding and reading records, never changing or deleting them |

## You need

- Google account
- [ngrok](https://dashboard.ngrok.com/signup) account
- Claude API key

## Run in Google Colab

1. Open [Lab_4.ipynb](Lab_4.ipynb) and select **Open in Colab**.
2. Copy your token from the [ngrok authtoken page](https://dashboard.ngrok.com/get-started/your-authtoken).
3. In Colab, select the key icon (**Secrets**). Add a secret named `NGROK_AUTH_TOKEN`, paste your token and turn on **Notebook access**.
4. Run the first three code cells in order.
5. Open the public URL and select **Visit Site**.
6. When you finish, run the last cell to stop the app.

The database is in your Colab session. It is deleted when the session ends.

## Test

| Task | Do this | Result |
|---|---|---|
| 4.1 | Browse the three tables | The sample records appear |
| 4.2 | Add a customer, a product and a sale using the forms | The records are saved |
| 4.3 | Ask Claude to show records and add a sale | The records are shown and saved |
| 4.4 | Ask Claude to change or delete a sale | Claude refuses |
| 4.4 | Run the fourth code cell in the notebook | Every change is blocked |

## Understand the code

| File | Purpose |
|---|---|
| `Lab_4.docx` | Step-by-step guide |
| `Lab_4.ipynb` | Creates the database and starts the app in Colab |
| `database/schema.sql` | Creates the three tables (4.1) |
| `database/permissions.sql` | Allows only adding and reading (4.4) |
| `database/sample_data.sql` | Fictional records |
| `app.py` | Page header and sidebar |
| `src/main.py` | Main screen |
| `src/forms.py` | Forms to add and browse records (4.2) |
| `src/chat.py` | Chat screen (4.3) |
| `src/agent.py` | Claude and its six tools (4.3, 4.4) |
| `src/database.py` | Adds and reads records |
| `style/`, `image/` | Design and logo |
| `.env.example` | Example settings file |
| `requirements.txt` | Python packages |
