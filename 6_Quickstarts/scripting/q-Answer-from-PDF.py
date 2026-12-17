import anthropic
import base64
from pathlib import Path

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

machines_of_loving_grace_data = base64.b64encode(
    Path("Machines of Loving Grace.pdf").read_bytes()
).decode("utf-8")

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You answer questions about the attached essay. For each question:

1. Find the passages that actually address it — the essay is the only source material.
2. Answer in two parts: a direct answer first, then the supporting evidence as short quotes with citations. Never paraphrase a claim you could quote.
3. Stay inside the text. If the essay doesn't address the question, say so — don't fill gaps with outside knowledge or speculation about the author's views.

Keep answers tight: most questions need one or two quotes, not a survey of the whole essay.""",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "base64",
                        "data": machines_of_loving_grace_data,
                        "media_type": "application/pdf",
                    },
                    "title": "Machines of Loving Grace.pdf",
                    "citations": {"enabled": True},
                    "cache_control": {"type": "ephemeral"},
                },
                {
                    "type": "text",
                    "text": "What does the essay predict about biology and health in the years after powerful AI arrives, and what does it claim is the real bottleneck to progress?",
                },
            ],
        },
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)