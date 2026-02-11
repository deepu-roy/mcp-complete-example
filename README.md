# Recipe Assistant — MCP Demo

A complete [Model Context Protocol](https://modelcontextprotocol.io/) demo with a recipe/cooking theme.
**Server** exposes 8 tools, 4 resources, and 3 prompts. **Two clients** let you explore them manually or via an LLM agent.

---

## TL;DR — get running in 60 seconds

```bash
# Terminal 1 — server (stdio, auto-used by clients)
cd server && uv sync && source .venv/bin/activate
python recipe_server.py

# Terminal 2 — manual REPL explorer
cd client && uv sync && source .venv/bin/activate
python recipe_repl.py

# Terminal 2 — OR: LLM agent (needs Ollama running)
ollama pull qwen3:8b
python llm_agent.py
```

---

## Two transport modes

| Mode | Server command | Client flag |
|------|---------------|-------------|
| **stdio** (default) | `python recipe_server.py` | _(none — client spawns server automatically)_ |
| **Streamable HTTP** | `python recipe_server.py --http` | `--http` |

```bash
# HTTP mode example
python recipe_server.py --http            # default: 127.0.0.1:8000
python recipe_server.py --http --port 9000 --host 0.0.0.0

python llm_agent.py --http                # connects to http://127.0.0.1:8000/mcp
python llm_agent.py --http --url http://my-server:9000/mcp
```

---

## Two clients

### `recipe_repl.py` — interactive menu explorer
Manually browse tools, resources, and prompts with pre-filled examples.
```bash
python recipe_repl.py          # connect via stdio
```
Select **Option 4** for a full automated demo.

### `llm_agent.py` — LLM-powered natural language agent
Ask questions in plain English; the agent calls the right tools automatically.
```bash
python llm_agent.py            # stdio, interactive chat
python llm_agent.py --demo     # scripted multi-tool demo
python llm_agent.py --http     # HTTP transport
```
Example questions:
```
Find a chicken recipe and suggest a wine pairing
Convert 3 cups to ml and scale from 4 to 7 servings
How long to roast a 5-lb chicken at 350°F?
```
Switch LLM backend by editing the top of `llm_agent.py` (Ollama default, OpenAI commented out).

---

## What the server exposes

| Type | Items |
|------|-------|
| **Tools** | `search_recipes`, `get_recipe_details`, `get_random_recipe`, `convert_measurement`, `scale_recipe`, `calculate_cooking_time`, `suggest_wine_pairing`, `calculate_calories_per_serving` |
| **Resources** | `recipes://favorites`, `recipes://dietary-restrictions`, `recipes://recipe/{id}`, `recipes://conversion-table` |
| **Prompts** | `meal_plan_generator`, `recipe_formatter`, `substitution_suggester` |

---

## Stack

- Python 3.10+ · FastMCP · MCP Python SDK
- LangChain + `langchain-mcp-adapters` · Ollama `qwen3:8b` (or OpenAI)
- [TheMealDB API](https://www.themealdb.com/api.php) — free, no auth required

---

## Adding to an MCP host (VS Code, Claude Desktop, …)

### VS Code

Add to your **User Settings JSON** (`Cmd+Shift+P` → _Open User Settings (JSON)_):

**stdio** — VS Code spawns the server automatically:
```json
{
  "mcp": {
    "servers": {
      "recipe-assistant": {
        "type": "stdio",
        "command": "python",
        "args": ["/absolute/path/to/mcp-example/server/recipe_server.py"],
        "env": {}
      }
    }
  }
}
```

**Streamable HTTP** — start the server first, then point VS Code at it:
```bash
# start server (keep running)
cd server && python recipe_server.py --http
```
```json
{
  "mcp": {
    "servers": {
      "recipe-assistant": {
        "type": "http",
        "url": "http://127.0.0.1:8000/mcp"
      }
    }
  }
}
```

### Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "recipe-assistant": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-example/server/recipe_server.py"]
    }
  }
}
```

Restart Claude Desktop — the recipe tools will appear automatically in the tools panel.

> **Tip:** Use the absolute path to the `python` inside the venv for a self-contained setup:
> `"/absolute/path/to/mcp-example/server/.venv/bin/python"`

---

## Detailed docs

- [`server/README.md`](server/README.md) — server setup, flags, tools reference
- [`client/README.md`](client/README.md) — client usage, LLM agent, transport modes
- [`PROJECT_OVERVIEW.md`](PROJECT_OVERVIEW.md) — architecture and learning objectives
