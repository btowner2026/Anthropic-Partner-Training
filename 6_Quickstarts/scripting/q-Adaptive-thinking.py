import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="You review specifications before anything gets built. Cross-check every requirement against every other one — most conflicts hide in pairs that each read fine alone. Report each contradiction as: the requirements involved, the scenario that triggers the conflict, and the smallest change that resolves it. If something is ambiguous rather than contradictory, call that out separately.",
    messages=[
        {
            "role": "user",
            "content": "Here's the requirements list for our notification service. Find every internal contradiction before we start building:\n\n1. Every notification must be delivered within 60 seconds of its triggering event.\n2. Users in quiet hours (22:00-07:00 local) receive no notifications; anything triggered during quiet hours is delivered at 07:00.\n3. Security alerts bypass quiet hours and must always be delivered.\n4. To prevent spam, each user receives at most 5 notifications per hour; anything beyond the cap is dropped.\n5. Notifications are never lost — every triggered notification is eventually delivered.\n6. The daily digest is sent at 06:00 local time and counts toward the hourly cap.",
        },
    ],
    thinking={"type": "adaptive"},
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)