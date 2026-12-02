"""Task 7.1: Send your first prompt and print the reply."""
from common import MODEL, client, friendly_errors, reply_text

prompt = "Explain what an API is in two sentences."

with friendly_errors():
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

print(reply_text(message))
