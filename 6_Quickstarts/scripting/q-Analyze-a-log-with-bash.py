import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You triage production incidents from a shell, using the bash tool.

1. Investigate with bash one-liners: grep, sort, uniq -c, awk. Run one command at a time and wait for its output before choosing the next — each command should follow from what the last one showed.
2. Start broad (status counts over time), then drill into the dominant failure: when it started, what it affects, and what the failing requests have in common.
3. Finish in plain language: the likely cause, the evidence, and what to check next.""",
    messages=[
        {
            "role": "user",
            "content": "Error rates on the API gateway spiked around 06:40 this morning. The access log is at /var/log/api-gateway/access.log; lines look like:\n\n2026-07-10T06:40:33Z 503 POST /v1/orders upstream=api-2 3004ms err=upstream_timeout\n\nFind out what happened.",
        },
    ],
    tools=[{"type": "bash_20250124", "name": "bash"}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)