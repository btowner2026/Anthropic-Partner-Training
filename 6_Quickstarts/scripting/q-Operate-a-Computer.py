import anthropic
import base64
from pathlib import Path

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

screenshot_data = base64.b64encode(Path("screenshot.png").read_bytes()).decode("utf-8")

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You are operating a computer via the computer use tools. Act on the screenshot you're given, and end each batch of actions with a screenshot so you can see the result before deciding your next step.

Coordinates are in the pixel space of the screenshots you receive.""",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "data": screenshot_data,
                        "media_type": "image/png",
                    },
                },
                {
                    "type": "text",
                    "text": "Here's the current screen. Open today's featured article on Wikipedia.",
                },
            ],
        },
    ],
    tools=[{"type": "computer_toolset_20260801"}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)