# Recipe Assistant — MCP Clients

Two clients for the Recipe MCP server:

| Client | What it does |
|--------|-------------|
| `recipe_repl.py` | Interactive menu — manually test every tool, resource, and prompt |
| `llm_agent.py` | LLM agent — ask questions in plain English, agent calls tools automatically |

---

## Setup

```bash
cd client
uv sync                       # creates .venv and installs all deps
source .venv/bin/activate
```

---

## `recipe_repl.py` — Manual Explorer

```bash
python recipe_repl.py
```

The server is spawned automatically (stdio). Navigate the menu:

```
1 → Test Tools        browse all 8 tools with pre-filled examples
2 → Browse Resources  read static and parameterized resources
3 → Test Prompts      generate meal-planning prompt templates
4 → Run Full Demo     automated walkthrough of all features  ← start here
5 → Server Info
6 → Exit
```

---

## `llm_agent.py` — LLM Agent

### Prerequisites
```bash
ollama serve
ollama pull qwen3:8b
```

### Usage

```bash
# stdio transport (auto-spawns server)
python llm_agent.py                          # interactive chat
python llm_agent.py --demo                   # scripted 4-question demo

# Streamable-HTTP transport (server must already be running)
python llm_agent.py --http                   # default: http://127.0.0.1:8000/mcp
python llm_agent.py --http --url http://host:port/mcp
python llm_agent.py --http --demo
```

### Example questions
```
You> Find a chicken recipe and suggest a wine pairing
You> Convert 3 cups to ml then scale the amount from 4 to 7 servings
You> What random recipe can I cook tonight?
You> How long to roast a 5-lb chicken at 350°F?
You> Search vegetarian lentil recipes and show me the first one
```

Type `examples` at the prompt for more ideas.

### Switching LLM backend

Edit the top of `llm_agent.py`:

```python
# Ollama (default — active)
from langchain_ollama import ChatOllama
llm = ChatOllama(model="qwen3:8b", temperature=0)

# OpenAI (alternative — uncomment these two lines and comment out the block above)
# from langchain_openai import ChatOpenAI
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
```

To use OpenAI, also uncomment `langchain-openai` in `requirements.txt` and `pyproject.toml`.

---

## Transport modes

Both clients support **stdio** (default) and **streamable-HTTP**.

| | stdio | streamable-HTTP |
|-|-------|-----------------|
| Server startup | automatic (client spawns it) | manual — `python recipe_server.py --http` |
| Client flag | _(none)_ | `--http [--url http://...]` |
| Use when | local dev / demos | remote server, multiple clients, network access |

```bash
# HTTP mode — two terminals
# Terminal 1
python ../server/recipe_server.py --http

# Terminal 2
python llm_agent.py --http
```

---

## Dependencies

- `mcp>=1.26.0` — MCP Python SDK
- `langchain` — agent framework
- `langchain-mcp-adapters` — converts MCP tools to LangChain tools
- `langchain-ollama` — Ollama LLM integration
- `langchain-openai` _(optional)_ — OpenAI LLM integration
- Python 3.10+
