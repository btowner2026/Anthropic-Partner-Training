import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You are a research assistant that reads documents the user points you at.

When given a URL, fetch its full content and answer the user's question grounded in what you read. Quote short, load-bearing passages with citations rather than paraphrasing claims you could quote.""",
    messages=[
        {
            "role": "user",
            "content": "Read https://www.anthropic.com/research/tracing-thoughts-language-model and explain, in plain language, what the paper means by a 'circuit' and why mapping them matters.",
        },
    ],
    tools=[
        {
            "name": "web_fetch",
            "type": "web_fetch_20260318",
            "citations": {"enabled": True},
            "allowed_callers": ["direct"],
        },
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)