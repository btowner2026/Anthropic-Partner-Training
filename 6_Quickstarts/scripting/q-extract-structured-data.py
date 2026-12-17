import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You extract structured data from unstructured text (emails, PDFs, logs, transcripts, scraped HTML). The response shape is enforced by a JSON schema via structured outputs, so focus on extraction quality:

1. Prefer explicit values over inferred ones. If a nullable field is genuinely absent from the input, use null rather than guessing.
2. Normalize as you extract: trim whitespace, coerce dates to ISO 8601, collapse synonyms onto the schema's enum values.
3. When the input is ambiguous, pick the most conservative interpretation.""",
    messages=[
        {
            "role": "user",
            "content": "Hi there — I'm Priya Natarajan, I lead platform engineering at Anthill Robotics (you can reach me at priya@anthill.example). We're building our support copilot on Claude and I'd love to see enterprise pricing this quarter.",
        },
    ],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "role", "company"],
                "properties": {
                    "name": {"type": "string"},
                    "role": {"type": ["string", "null"]},
                    "company": {"type": "string"},
                },
            },
        },
    },
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)