import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="You have a code execution sandbox with the Anthropic xlsx skill loaded. Use it to produce a real spreadsheet file (not a CSV or markdown table) and return the file as an output.",
    messages=[
        {
            "role": "user",
            "content": "Create a quarterly budget spreadsheet for a small engineering team: rows for headcount, cloud spend, tooling, and travel; columns for Q1-Q4; include a totals row with formulas.",
        },
    ],
    tools=[{"type": "code_execution_20260120", "name": "code_execution"}],
    container={"skills": [{"type": "anthropic", "skill_id": "xlsx"}]},
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)