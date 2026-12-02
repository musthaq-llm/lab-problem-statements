"""Task 7.3: Change the length of the answer."""
from common import MODEL, client, friendly_errors, reply_text

question = "What is machine learning?"

# Ask for the length in the prompt. max_tokens is only an upper limit.
lengths = {
    "short": "Answer in one sentence.",
    "medium": "Answer in one short paragraph.",
    "long": "Answer in about 150 words.",
}

for name, instruction in lengths.items():
    with friendly_errors():
        message = client.messages.create(
            model=MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": f"{question} {instruction}"}],
        )
    text = reply_text(message)
    print(f"--- {name} ({len(text.split())} words) ---")
    print(text)
    print()
