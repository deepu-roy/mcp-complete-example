# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/claude-code) when working with this codebase.

## Project Overview

This is a **Model Context Protocol (MCP)** demonstration project featuring a Recipe Assistant theme. It consists of:
- **Server** (`server/`): A FastMCP server exposing tools, resources, and prompts
- **Client** (`client/`): An interactive REPL client that connects to the server via stdio

## Tech Stack

- **Python 3.x** with virtual environments
- **FastMCP** framework for the MCP server
- **MCP Python SDK** for the client
- **TheMealDB API** (free, no authentication required) for recipe data

## Project Structure

```
mcp-example/
├── server/
│   ├── recipe_server.py    # Main MCP server (8 tools, 4 resources, 3 prompts)
│   ├── requirements.txt    # Server dependencies (mcp, requests)
│   └── .venv/              # Server virtual environment
├── client/
│   ├── recipe_repl.py      # Interactive REPL client
│   ├── requirements.txt    # Client dependencies (mcp)
│   └── .venv/              # Client virtual environment
└── PROJECT_OVERVIEW.md     # Detailed project documentation
```

## Key Files

- `server/recipe_server.py:1-358` - Complete MCP server implementation
- `client/recipe_repl.py:1-538` - Interactive REPL client

## Common Commands

### Server
```bash
cd server
source .venv/bin/activate
pip install -r requirements.txt
python recipe_server.py
```

### Client (requires server running)
```bash
cd client
source .venv/bin/activate
pip install -r requirements.txt
python recipe_repl.py
```

### MCP Inspector (for debugging)
```bash
cd server
npx @modelcontextprotocol/inspector python recipe_server.py
```

## Architecture

### MCP Server Features

**8 Tools** (`server/recipe_server.py:12-206`):
1. `search_recipes` - Search by ingredient (API call)
2. `get_recipe_details` - Full recipe info (API call)
3. `convert_measurement` - Unit conversion (calculation)
4. `scale_recipe` - Ingredient scaling (calculation)
5. `calculate_cooking_time` - Time estimation (logic)
6. `suggest_wine_pairing` - Wine recommendations (logic)
7. `get_random_recipe` - Random recipe (API call)
8. `calculate_calories_per_serving` - Nutrition (calculation)

**4 Resources** (`server/recipe_server.py:208-272`):
1. `recipes://favorites` - Favorite recipes list
2. `recipes://dietary-restrictions` - User preferences
3. `recipes://recipe/{id}` - Cached recipe (parameterized)
4. `recipes://conversion-table` - Conversion reference

**3 Prompts** (`server/recipe_server.py:274-350`):
1. `meal_plan_generator` - Meal planning template
2. `recipe_formatter` - Recipe formatting instructions
3. `substitution_suggester` - Ingredient substitution guide

### Communication Flow
```
Recipe REPL (Client) <--stdio/MCP Protocol--> Recipe Server (FastMCP)
                                                     |
                                              TheMealDB API
```

## Development Guidelines

### Adding New Tools
Tools are registered with the `@mcp.tool()` decorator in `recipe_server.py`:
```python
@mcp.tool()
def my_new_tool(param: str) -> dict:
    """Tool description"""
    return {"result": "value"}
```

### Adding New Resources
Resources use `@mcp.resource()` with a URI pattern:
```python
@mcp.resource("recipes://my-resource")
def get_my_resource() -> dict:
    """Resource description"""
    return {"data": "value"}
```

### Adding New Prompts
Prompts use `@mcp.prompt()` and return a formatted string:
```python
@mcp.prompt()
def my_prompt(param: str) -> str:
    """Prompt description"""
    return f"Prompt template with {param}"
```

### Testing Changes
1. Restart the server after making changes
2. Use the REPL client option 4 (Full Demo) to test all features
3. Use MCP Inspector for detailed debugging

## External Dependencies

- **TheMealDB API**: `https://www.themealdb.com/api/json/v1/1/`
  - `filter.php?i={ingredient}` - Search by ingredient
  - `lookup.php?i={recipe_id}` - Get recipe details
  - `random.php` - Get random recipe

## Notes

- Both server and client have separate virtual environments
- The server uses stdio transport by default (can switch to HTTP)
- Client spawns the server as a subprocess via stdio
- All API calls have 10-second timeouts with error handling
