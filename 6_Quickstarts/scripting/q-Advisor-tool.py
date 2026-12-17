import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.beta.messages.stream(
    model="claude-sonnet-5-5",
    max_tokens=20000,
    system="""You have access to an advisor tool backed by a stronger reviewer model. It takes no parameters — when you call advisor(), your entire conversation history is automatically forwarded.

Call advisor before substantive work: before writing code, before committing to an interpretation. Orientation (reading the task) is not substantive work; writing and declaring an answer are. Give the advice serious weight, then implement.""",
    messages=[
        {
            "role": "user",
            "content": "Build a tiny generative art sketch in TypeScript: a field of particles that drift toward the cursor and leave soft color trails. Keep it under 100 lines and runnable from a single HTML file.",
        },
    ],
    tools=[
        {"type": "advisor_20260301", "name": "advisor", "model": "claude-fable-5-2"},
    ],
    betas=["advisor-tool-2026-03-01"],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)