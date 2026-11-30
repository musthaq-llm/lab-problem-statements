"""Task 1.3: Send a test prompt to Claude."""
import os
import sys
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

if os.getenv("ANTHROPIC_API_KEY", "").strip() in ("", "your-api-key-here"):
    sys.exit("Add your API key to the .env file first.")

client = anthropic.Anthropic()

try:
    message = client.messages.create(
        model=os.getenv("CLAUDE_MODEL") or "claude-opus-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Say hello in one short sentence."}],
    )
except anthropic.AuthenticationError:
    sys.exit("Invalid API key. Check the .env file.")
except anthropic.APIConnectionError:
    sys.exit("Cannot connect to Claude. Check your internet connection.")
except anthropic.APIStatusError as error:
    sys.exit(f"Claude returned an error: {error.message}")

for block in message.content:
    if block.type == "text":
        print(block.text)
