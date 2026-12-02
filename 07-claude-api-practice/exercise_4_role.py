"""Task 7.4: Give Claude a role."""
from common import MODEL, client, friendly_errors, reply_text

question = "Why is the sky blue?"

# The system prompt gives Claude a role. Try the same question with each role.
roles = {
    "Teacher for 10-year-old students": "You are a friendly science teacher for 10-year-old students. Use simple words. Answer in plain text in about 60 words.",
    "University professor": "You are a university physics professor. Name the scientific effect and explain it precisely. Answer in plain text in about 100 words.",
}

for name, role in roles.items():
    with friendly_errors():
        message = client.messages.create(
            model=MODEL,
            max_tokens=2000,
            system=role,
            messages=[{"role": "user", "content": question}],
        )
    print(f"--- {name} ---")
    print(reply_text(message))
    print()
