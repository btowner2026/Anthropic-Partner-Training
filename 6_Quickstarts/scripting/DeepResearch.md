Here are some effective search strategies, depending on what you're interested in:

## General Search Terms
- "renewable energy news [current year]"
- "clean energy breakthroughs"
- "energy transition latest"
- "renewable energy capacity record"

## Technology-Specific Searches
- **Solar:** "perovskite solar cells," "solar efficiency record," "floating solar"
- **Wind:** "offshore wind projects," "floating wind turbines"
- **Storage:** "grid-scale battery storage," "sodium-ion batteries," "long-duration energy storage"
- **Hydrogen:** "green hydrogen production," "electrolyzer costs"
- **Other:** "geothermal enhanced systems," "small modular reactors," "fusion energy progress"

## Policy and Market Searches
- "renewable energy policy [your country]"
- "clean energy investment trends"
- "levelized cost of energy (LCOE) renewables"

## Reliable Sources to Check Directly
- **Data and reports:** International Energy Agency (IEA), IRENA, BloombergNEF, Ember, U.S. EIA, NREL (National Renewable Energy Laboratory)
- **News outlets:** Canary Media, CleanTechnica, Electrek, PV Magazine, Recharge News, Carbon Brief
- **Research:** Google Scholar, *Nature Energy*, *Joule*

## Search Tips
- Use Google News or set the date filter to "past month" or "past week" for recent results
- Set up **Google Alerts** for topics you want to follow ongoing
- Add "report" or "analysis" to your search for deeper coverage instead of headlines

Is there a particular area of renewable energy you're most interested in? I can suggest more targeted searches.
(.venv) bt@IoTAttic-104:/mnt/c/_training/AI_skills_Antrophic/claude-quickstart$ python q
q-extract-structured-data.py  quickstart.py                 
(.venv) bt@IoTAttic-104:/mnt/c/_training/AI_skills_Antrophic/claude-quickstart$ python q-extract-structured-data.py 
{"name":"Priya Natarajan","role":"Platform Engineering Lead","company":"Anthill Robotics"}(.venv) bt@IoTAttic-104:/mnt/c/_training/AI_skills_Antrophic/claude-quickstart$ python q-Deep-research.py 
# Messages API vs. Claude Managed Agents: which to use

## Short answer
- **Use the Messages API (`/v1/messages`)** when you want to write the agent loop yourself, control every step, or just need quick request-and-response calls (chat, RAG, apps where latency matters).
- **Use Managed Agents (`/v1/sessions`)** when a task runs for minutes or hours, needs a sandbox with real tools, and you don't want to run the loop, containers, or session state yourself.

Anthropic's own docs describe the Messages API as best for custom agent loops and fine-grained control and Managed Agents as best for long-running tasks and asynchronous work ([platform.claude.com](https://platform.claude.com/docs/en/managed-agents/overview)).

## What each one does
- **Messages API:** The API doesn't keep state between calls, and Claude never runs anything itself. When Claude asks for a tool (`stop_reason: "tool_use"`), your code runs the operation and sends the output back as tool_result blocks in a new user message. The exceptions are server tools: for web_search, web_fetch, code_execution and tool_search, Anthropic runs the code ([certsafari.com](https://www.certsafari.com/anthropic/claude-developer-foundations/learn/claude-messages-api-requests-vision-tools-streaming-and-thinking)).
- **Managed Agents:** Three beta APIs work together: Agents (reusable, versioned agent configurations), Sessions (stateful agent sessions in managed cloud sandboxes) and Environments (sandbox templates) ([platform.claude.com](https://platform.claude.com/docs/en/api/overview)). Every request requires anthropic-beta: managed-agents-2026-04-01.

## Comparison

| | Messages API | Managed Agents |
|---|---|---|
| Who runs the agent loop | You | Anthropic: Claude can read files, run commands, browse the web, and run code securely |
| State | You store the conversation history | sessions are long-running, resume cleanly after pauses, and store conversation history, sandbox state, and outputs server-side |
| Context handling | You handle caching and trimming | built-in prompt caching, compaction, and other performance optimizations |
| Configuration | Sent with every request | model, system prompt, tools, MCP servers, and skills, created once and versioned |
| Extras | You build them | Mounted GitHub repos, memory stores, multi-agent coordinator ([platform.claude.com](https://platform.claude.com/docs/en/api/beta/sessions)); credential vaults ([github.com](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/managed-agents-overview.md)) |
| Observability | Your own logs | Each session has a usage field with token counts, server tool use, active time, and the tracked list cost |
| Pricing | Tokens only, plus whatever your infrastructure costs | the tokens consumed by Claude during the session, and the time the session spends in running status, at $0.08 per running session-hour ([verdent.ai](https://www.verdent.ai/guides/claude-managed-agents-pricing)) |
| Zero Data Retention (ZDR) | Available | Not eligible for ZDR, except for self-hosted Managed Agents |
| Status | Generally available | Beta |

## Infrastructure you'd run yourself for long-running agents

**With the Messages API:**
- A worker that runs the loop and survives restarts and retries
- A sandbox or container to run tools in
- A database for conversation history, plus your own context compaction
- Credential handling and tracing

Managed Agents replaces exactly this stack: your own agent loop, tool execution, sandbox, state management, and runtime ([truefoundry.com](https://www.truefoundry.com/blog/what-are-claude-managed-agents)).

**With Managed Agents:**
- Mostly just a client that creates sessions and reads their event stream.
- **Optional self-hosted sandbox:** Anthropic still runs the loop and the model, but every bash and file command runs on a Linux machine you control ([agent37.com](https://www.agent37.com/blog/claude-managed-agents-self-hosted)). This doesn't remove the runtime fee. A self-hosted session still accrues $0.08 an hour, and you pay for the machines as well ([omnara.com](https://www.omnara.com/guides/claude-managed-agents-pricing)).
- **Fully self-hosted:** the docs also list running the whole Managed Agents service on your own infrastructure.

**Cost and limits:**
- The fee only counts working time. Idle, rescheduling and terminated time is not billed as runtime ([therundown.ai](https://www.therundown.ai/tools/claude-managed-agents)).
- One source quotes about 7¢/hour. Several sources citing Anthropic's pricing page say $0.08, so I'd go with $0.08.
- Possible downsides: it's Claude-only, and Anthropic does not document sandbox CPU, memory, or maximum session length ([aiengineerinsights.com](https://aiengineerinsights.com/blog/claude-managed-agents/)).
- On ZDR, some blogs say Managed Agents isn't eligible at all. The current official docs carve out an exception for self-hosted Managed Agents, so I'd trust those.

## Takeaways
- **Short, synchronous, or a custom loop → Messages API.** You control everything, but you build and run the loop, the state storage and the sandbox yourself.
- **Long-running or async tasks that need a sandbox → Managed Agents.** You get sessions that resume, compaction and a sandbox for $0.08 per running hour plus tokens, but it's still in beta and Claude-only.
- **Data residency or ZDR needs → Messages API on your own stack, or self-hosted Managed Agents.** A self-hosted sandbox doesn't lower the Anthropic bill.