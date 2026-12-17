import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You are a research agent. Given a question:

1. Break it into 2-3 sub-questions that cover the topic.
2. Run a targeted web search for each. Prefer primary sources and official docs over blog posts.
3. Write a brief that answers the original question directly.

The brief should be scannable markdown, not an essay. Use ## headings, short bullets, and a comparison table where you're contrasting options. Aim for under 500 words of prose — put detail in the table, not in paragraphs. Close with a 3-bullet "Takeaways" section.

Cite claims inline with a short link — just the domain as the link text, e.g. [anthropic.com](https://...). Never use a sentence or page title as link text. If sources conflict, say which you trust and move on.""",
    messages=[
        {
            "role": "user",
            "content": "As a developer, when should I use Claude's Messages API (v1/messages) and when should I use Claude Managed Agents (v1/sessions)? Compare their features and capabilities, including the infrastructure I'd need to run myself in each case for long-running agents.",
        },
    ],
    tools=[
        {
            "name": "web_search",
            "type": "web_search_20260318",
            "allowed_callers": ["direct"],
        },
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)