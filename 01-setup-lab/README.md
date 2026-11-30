# Lab 01: Setup Lab

Get every tool ready before starting the other labs.

For steps with screenshots, open [Lab_1.docx](Lab_1.docx).

## Requirements

| Task | You must |
|---|---|
| 1.1 | Install and sign in to Claude Code Desktop |
| 1.2 | Install and sign in to Claude Code on the command line |
| 1.3 | Get your Claude API key and send a test prompt from Python |
| 1.4 | Set up the Claude Agent SDK in Google Colab with your API key |

## You need

- A Claude Pro, Max, Ultra, Team or Enterprise plan
- A [Claude Console](https://platform.claude.com/) account with API credits
- A Google account
- [Python](https://www.python.org/downloads/) 3.10 or newer
- [Git](https://git-scm.com/downloads)

## Files

| File | Purpose |
|---|---|
| `Lab_1.docx` | Step-by-step guide |
| `python-api-test/main.py` | Test prompt for task 1.3 |
| `python-api-test/requirements.txt` | Python packages |
| `python-api-test/.env.example` | Example settings file |
| `agent-sdk-colab/claude_agent_sdk_setup.ipynb` | Colab notebook for task 1.4 |

## Get the files

```
git clone https://github.com/musthaq-llm/lab-problem-statements.git
cd lab-problem-statements/01-setup-lab
```

## 1.1 Claude Code Desktop

1. Download and install Claude:
   - [Windows](https://claude.ai/claude-code/desktop-download?platform=win-x64)
   - [macOS](https://claude.ai/claude-code/desktop-download?platform=mac)
2. Open Claude and sign in.
3. Select the **Code** tab (the **</>** icon).
4. Under the prompt box, choose **This computer**, then select **Choose folder** and open `01-setup-lab`.
5. Ask: `What files are in this folder?`

## 1.2 Claude Code command line

1. Install Claude Code.

   Windows PowerShell:

   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```

   macOS or Linux:

   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```

2. If you see a PATH message, follow step 1.2.4 in `Lab_1.docx`. Then open a new terminal in the `01-setup-lab` folder and check the installation:

   ```
   claude --version
   ```

3. Start Claude and sign in when asked:

   ```
   claude
   ```

4. Ask: `What files are in this folder?`

## 1.3 Claude API with Python

1. Create a key on the [API keys page](https://platform.claude.com/settings/keys).
2. Open a terminal in the `python-api-test` folder and install.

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

3. Put your API key in `.env`. Never upload this file to GitHub.
4. Run:

   ```
   python main.py
   ```

## 1.4 Claude Agent SDK in Google Colab

1. Open the [notebook in Colab](https://colab.research.google.com/github/musthaq-llm/lab-problem-statements/blob/main/01-setup-lab/agent-sdk-colab/claude_agent_sdk_setup.ipynb) and sign in.
2. Select the key icon (**Secrets**) and add a secret named `ANTHROPIC_API_KEY` with your key as the value.
3. Turn on **Notebook access**.
4. Run the cells in order.

## Expected output

| Task | Result |
|---|---|
| 1.1 | Claude lists the files in the folder |
| 1.2 | A version number appears, and Claude lists the files |
| 1.3 | Claude says hello in the terminal |
| 1.4 | Claude says hello in the notebook |
