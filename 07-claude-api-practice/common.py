"""Shared setup for the five exercises. You do not need to change this file."""
import os
import sys
from contextlib import contextmanager
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

if os.getenv("ANTHROPIC_API_KEY", "").strip() in ("", "your-api-key-here"):
    sys.exit("Add your API key to the .env file first.")

MODEL = os.getenv("CLAUDE_MODEL") or "claude-opus-5-5"
client = anthropic.Anthropic()


def reply_text(message):
    """Return only the text of Claude's reply."""
    text = "".join(block.text for block in message.content if block.type == "text").strip()
    if message.stop_reason == "max_tokens":
        text += "\n[The answer was cut off. Increase max_tokens.]"
    elif message.stop_reason == "refusal":
        text = "[Claude declined to answer this request.]"
    return text


@contextmanager
def friendly_errors():
    """Show a short message instead of a long error."""
    try:
        yield
    except anthropic.AuthenticationError:
        sys.exit("Invalid API key. Check the .env file.")
    except anthropic.RateLimitError:
        sys.exit("Too many requests. Wait a minute and try again.")
    except anthropic.APIConnectionError:
        sys.exit("Cannot connect to Claude. Check your internet connection.")
    except anthropic.APIStatusError as error:
        sys.exit(f"Claude returned an error: {error.message}")
