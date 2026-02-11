# Recipe Assistant — MCP Server

FastMCP server exposing **8 tools**, **4 resources**, and **3 prompts** backed by the [TheMealDB API](https://www.themealdb.com/api.php).

---

## Setup

```bash
cd server
uv sync                        # creates .venv and installs deps
source .venv/bin/activate
```

---

## Running

### stdio (default)
Clients spawn the server automatically. Use this for `recipe_repl.py` and `llm_agent.py` in stdio mode.

```bash
python recipe_server.py
```

### Streamable HTTP
Run as a standalone HTTP server that clients connect to over the network.

```bash
python recipe_server.py --http                        # 127.0.0.1:8000
python recipe_server.py --http --port 9000            # custom port
python recipe_server.py --http --host 0.0.0.0 --port 8000  # all interfaces
```

Endpoint: `http://<host>:<port>/mcp`

### MCP Inspector (interactive debugging UI)
```bash
mcp dev recipe_server.py      # opens http://localhost:6274
```
Requires Node.js (`brew install node`).

---

## Tools

| Tool | Description |
|------|-------------|
| `search_recipes(ingredient, limit=5)` | Search recipes by ingredient via TheMealDB |
| `get_recipe_details(recipe_id)` | Full recipe info — ingredients, instructions |
| `get_random_recipe()` | Random recipe suggestion |
| `convert_measurement(value, from_unit, to_unit)` | Unit conversion (cups, ml, tsp, oz, …) |
| `scale_recipe(original_servings, desired_servings, ingredient_amount)` | Scale ingredient amounts |
| `calculate_cooking_time(weight_lbs, temp_fahrenheit, method)` | Estimate cook time |
| `suggest_wine_pairing(dish_name, cuisine)` | Wine pairing recommendations |
| `calculate_calories_per_serving(total_calories, servings)` | Per-serving nutrition |

## Resources

| URI | Description |
|-----|-------------|
| `recipes://favorites` | Saved favourite recipes |
| `recipes://dietary-restrictions` | User dietary preferences |
| `recipes://recipe/{id}` | Cached recipe by ID |
| `recipes://conversion-table` | Measurement conversion reference |

## Prompts

| Prompt | Arguments |
|--------|-----------|
| `meal_plan_generator` | `dietary_prefs`, `days` |
| `recipe_formatter` | `recipe_data` |
| `substitution_suggester` | `ingredient`, `reason` |

---

## Adding new tools / resources / prompts

```python
# Tool
@mcp.tool()
def my_tool(param: str) -> dict:
    """Description shown to the LLM"""
    return {"result": "..."}

# Resource
@mcp.resource("recipes://my-resource")
def my_resource() -> dict:
    return {"data": "..."}

# Prompt
@mcp.prompt()
def my_prompt(param: str) -> str:
    return f"Prompt template using {param}"
```

---

## Dependencies

- `mcp>=1.26.0` — FastMCP framework
- `requests>=2.31.0` — TheMealDB API calls
- Python 3.10+
