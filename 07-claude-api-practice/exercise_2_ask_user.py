"""Task 7.2: Ask the user for the prompt."""
from common import MODEL, client, friendly_errors, reply_text

prompt = input("Your prompt: ").strip()
if not prompt:
    raise SystemExit("Type a prompt and press Enter.")

with friendly_errors():
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

print()
print("Claude:", reply_text(message))
