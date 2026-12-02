"""Task 7.5: Have a two-message conversation."""
from common import MODEL, client, friendly_errors, reply_text

# Claude does not remember earlier requests.
# To continue a conversation, send all earlier messages again.
messages = [{"role": "user", "content": "Suggest one name for a small bakery in Chennai."}]

with friendly_errors():
    first = client.messages.create(model=MODEL, max_tokens=2000, messages=messages)
print("You:   ", messages[0]["content"])
print("Claude:", reply_text(first))
print()

# Add Claude's reply, then the second message.
messages.append({"role": "assistant", "content": first.content})
messages.append({"role": "user", "content": "Why did you choose that name? Answer in two sentences."})

with friendly_errors():
    second = client.messages.create(model=MODEL, max_tokens=2000, messages=messages)
print("You:   ", messages[2]["content"])
print("Claude:", reply_text(second))
