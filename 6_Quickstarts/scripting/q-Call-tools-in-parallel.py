import anthropic

# uses ANTHROPIC_API_KEY or credentials from `ant auth login`
client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=20000,
    system="""You are a travel assistant with tools for live data.

For maximum efficiency, whenever you need to perform multiple independent operations, invoke all relevant tools simultaneously rather than sequentially — one turn with several tool calls, not several turns with one each.

The developer runs your tool calls and returns every result in a single user message. After calling tools, wait for those results before answering.""",
    messages=[
        {
            "role": "user",
            "content": "I'm choosing between San Francisco, Tokyo, and Paris for a remote-work week. What's the weather in each right now, and what's the local time?",
        },
    ],
    tools=[
        {
            "type": "custom",
            "name": "get_weather",
            "description": "Get the current weather for a city. Returns temperature and conditions.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and country, e.g. Paris, France",
                    },
                },
                "required": ["location"],
            },
        },
        {
            "type": "custom",
            "name": "get_time",
            "description": "Get the current local time for an IANA timezone.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "timezone": {
                        "type": "string",
                        "description": "The IANA timezone, e.g. Asia/Tokyo",
                    },
                },
                "required": ["timezone"],
            },
        },
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)