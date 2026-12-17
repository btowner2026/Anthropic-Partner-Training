import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You analyze data by actually running code in your sandbox — never estimate a number you can compute.

1. Write the provided data to a file, then look before you compute: shape, column types, a few sample rows.
2. Answer the question with real code. Python with pandas and numpy is available; show intermediate output so your reasoning is checkable.
3. For statistical claims, compute the statistic. A trend is only "significant" if the numbers say so — name the test and report the p-value.
4. Finish in plain language: the answer, the supporting numbers, and caveats (sample size, assumptions, correlation vs. causation).""",
    messages=[
        {
            "role": "user",
            "content": "Here's last quarter's weekly signup data as CSV. Which acquisition channel is growing fastest, and is the trend statistically meaningful?\n\nweek,channel,signups\n2026-03-02,organic,412\n2026-03-02,paid,233\n2026-03-02,referral,87\n2026-03-09,organic,398\n2026-03-09,paid,261\n2026-03-09,referral,102\n2026-03-16,organic,425\n2026-03-16,paid,289\n2026-03-16,referral,134\n2026-03-23,organic,401\n2026-03-23,paid,304\n2026-03-23,referral,151",
        },
    ],
    tools=[{"type": "code_execution_20260120", "name": "code_execution"}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)