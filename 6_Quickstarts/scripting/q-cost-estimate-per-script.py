import anthropic

client = anthropic.Anthropic()

# Rates in USD per 1M tokens (as of Nov 2026)
PRICING = {
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},
    "claude-opus-5-5": {"input": 4.00, "output": 20.00},
}

MODEL = "claude-sonnet-5-5"
total_cost = 0.0


def tracked_message(**kwargs):
  global total_cost
  response = client.messages.create(model=MODEL, **kwargs)

  in_tokens = response.usage.input_tokens
  out_tokens = response.usage.output_tokens

  # Account for prompt caching if used (cache reads = 0.1x, 5m writes = 1.25x)
  cache_read = getattr(response.usage, "cache_read_input_tokens", 0) or 0
  cache_write = getattr(response.usage, "cache_creation_input_tokens", 0) or 0

  rates = PRICING[MODEL]
  call_cost = (
      (in_tokens * rates["input"])
      + (cache_read * rates["input"] * 0.10)
      + (cache_write * rates["input"] * 1.25)
      + (out_tokens * rates["output"])
  ) / 1_000_000

  total_cost += call_cost
  return response


# Example usage
res = tracked_message(
    max_tokens=500, messages=[{"role": "user", "content": "Summarize this."}]
)
print(f"Total script spend: ${total_cost:.6f}")
