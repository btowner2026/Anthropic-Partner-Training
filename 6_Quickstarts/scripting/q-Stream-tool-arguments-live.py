import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="You write content directly to disk using the make_file tool. Put the entire result into one make_file call — every line goes into the lines_of_text array. Don't print the content separately.",
    messages=[
        {
            "role": "user",
            "content": "Write a 24-line poem about debugging distributed systems at 3am and save it to poem.txt.",
        },
    ],
    tools=[
        {
            "type": "custom",
            "name": "make_file",
            "description": "Write text to a file, one entry per line.",
            "eager_input_streaming": True,
            "input_schema": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "The filename to write to.",
                    },
                    "lines_of_text": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Lines of text, in order.",
                    },
                },
                "required": ["filename", "lines_of_text"],
            },
        },
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)