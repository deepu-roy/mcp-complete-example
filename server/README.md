# Recipe Assistant MCP Server

A Model Context Protocol (MCP) server that provides recipe search, cooking conversions, and meal planning tools. Built using the FastMCP framework with integration to TheMealDB API.

## Quick Start

**Option A: Full Setup with Inspector (Recommended)**

```bash
source .venv/bin/activate
nodeenv --node=18.19.0 --npm=10.2.0 .venv --force  # First time only
mcp dev recipe_server.py  # Opens inspector at http://localhost:6274
```

**Option B: Run Server Only**

```bash
source .venv/bin/activate
python recipe_server.py  # Server on http://localhost:8000
```

## Overview

This MCP server provides recipe search, cooking utilities, and meal planning capabilities through a standardized MCP interface. It demonstrates both external API integration (TheMealDB) and local calculation tools, making it ideal for learning MCP server development.

## Features

- **Recipe Search**: Search recipes by ingredient using TheMealDB API
- **Recipe Details**: Get detailed recipe information including ingredients and instructions
- **Cooking Conversions**: Convert between cooking measurement units
- **Recipe Scaling**: Scale ingredient amounts for different serving sizes
- **Cooking Time Calculator**: Estimate cooking times based on weight, temperature, and method
- **Wine Pairing Suggestions**: Get wine pairing recommendations
- **Random Recipe Generator**: Discover new recipes
- **Nutrition Calculation**: Calculate calories per serving
- **Resources**: Access favorite recipes, dietary restrictions, and conversion tables
- **Prompts**: Generate meal plans, format recipes, and get ingredient substitutions

## Setup

### Prerequisites

- Python 3.10 or higher
- `uv` (optional, for faster setup)
- Internet connection (for TheMealDB API access)

### Installing uv (Optional, for faster setup)

`uv` is a blazing-fast Python package installer written in Rust. Install it with:

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Or visit: [uv Installation Guide](https://docs.astral.sh/uv/getting-started/installation/)

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd /Users/deepu/Code/mcp-example/server
   ```

2. **Create and activate a virtual environment (using uv):**
   ```bash
   uv venv --python 3.12
   source .venv/bin/activate
   ```

   On Windows:
   ```bash
   uv venv --python 3.12
   .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   uv pip install -r requirements.txt
   ```

   **Or use the faster `uv sync` method (recommended):**
   ```bash
   uv sync
   ```

   This automatically creates the virtual environment and installs all dependencies from `pyproject.toml` in one step.

### Alternative: Setup without uv (using pip/venv)

If you don't have `uv` installed, you can use Python's built-in tools:

```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# On Windows:
# python -m venv .venv
# .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Optional: Install Node.js (For MCP Inspector)

If you want to use the interactive `mcp dev` inspector, install Node.js:

**macOS (using Homebrew):**
```bash
brew install node
```

**macOS (using MacPorts):**
```bash
sudo port install nodejs
```

**Or download from:** https://nodejs.org/

Once installed, you can use: `mcp dev recipe_server.py`

**Note:** Node.js is optional. You can test everything directly by running the server.

## Running the Server

Once the virtual environment is activated and dependencies are installed, you have multiple options:

### Option 1: With Interactive Inspector (Recommended) ✨

```bash
source .venv/bin/activate

# First time: Install Node.js into virtual environment (one-time setup)
nodeenv --node=18.19.0 --npm=10.2.0 .venv --force

# Then run the inspector
mcp dev recipe_server.py
```

The inspector opens at **`http://localhost:6274`** with a beautiful UI to test your tools.

### Option 2: Run Server Directly

```bash
source .venv/bin/activate
python recipe_server.py
```

The server starts on **`http://localhost:8000`**.

### Option 3: Run via MCP CLI

```bash
source .venv/bin/activate
mcp run recipe_server.py
```

## Available Tools

### Recipe Search & Information (API-based)

- **`search_recipes(ingredient: str, limit: int = 5) → dict`** - Search for recipes by ingredient
  - Example: `search_recipes("chicken", 5)` returns up to 5 chicken recipes

- **`get_recipe_details(recipe_id: str) → dict`** - Get full recipe details including ingredients and instructions
  - Example: `get_recipe_details("52940")` returns complete recipe information

- **`get_random_recipe() → dict`** - Get a random recipe suggestion
  - Returns a surprise recipe to try

### Cooking Utilities (Calculation-based)

- **`convert_measurement(value: float, from_unit: str, to_unit: str) → float`** - Convert cooking measurements
  - Supports: tsp, tbsp, cup, ml, l, floz, oz, pint, quart, gallon
  - Example: `convert_measurement(2, "cups", "ml")` returns 473.18

- **`scale_recipe(original_servings: int, desired_servings: int, ingredient_amount: float) → float`** - Scale recipe ingredients
  - Example: `scale_recipe(4, 8, 2.5)` returns 5.0 (doubles the amount)

- **`calculate_cooking_time(weight_lbs: float, temp_fahrenheit: int, method: str) → int`** - Estimate cooking time
  - Supports methods: roast, bake, grill, slow_cook, pressure_cook
  - Example: `calculate_cooking_time(5, 350, "roast")` returns estimated minutes

- **`calculate_calories_per_serving(total_calories: int, servings: int) → int`** - Calculate per-serving calories
  - Example: `calculate_calories_per_serving(800, 4)` returns 200

### Food Pairing (Logic-based)

- **`suggest_wine_pairing(dish_name: str, cuisine: str) → dict`** - Get wine pairing suggestions
  - Example: `suggest_wine_pairing("Grilled Salmon", "Mediterranean")` suggests appropriate wines

## Available Resources

### Static Resources

- **`recipes://favorites`** - List of user's favorite saved recipes
  - Returns 4 pre-configured favorite recipes

- **`recipes://dietary-restrictions`** - User's dietary preferences and restrictions
  - Returns preferences, allergies, and preferred cuisines

- **`recipes://conversion-table`** - Common cooking measurement conversions
  - Quick reference for volume, weight, and temperature conversions

### Parameterized Resources

- **`recipes://recipe/{recipe_id}`** - Cached recipe information by ID
  - Example: `recipes://recipe/52940` returns cached recipe data
  - Demonstrates parameterized resource pattern

## Available Prompts

- **`meal_plan_generator(dietary_prefs: str, days: int) → str`** - Generate meal planning prompt
  - Creates a structured prompt for generating meal plans
  - Example: `meal_plan_generator("vegetarian, gluten-free", 7)` for a 7-day plan

- **`recipe_formatter(recipe_data: str) → str`** - Format recipe data into readable card
  - Takes raw recipe data and generates formatting instructions
  - Useful for transforming API responses into user-friendly formats

- **`substitution_suggester(ingredient: str, reason: str) → str`** - Get ingredient substitution suggestions
  - Example: `substitution_suggester("butter", "lactose intolerance")`
  - Provides detailed substitution options and considerations

## API Information

This server uses **TheMealDB API** for recipe data:
- **Base URL**: https://www.themealdb.com/api/json/v1/1/
- **Free tier**: No API key required
- **Rate limits**: No limits on free tier
- **Documentation**: https://www.themealdb.com/api.php

The API is free, reliable, and requires no authentication, making it perfect for demos and learning.

## Testing the Server

### Using MCP Inspector (Interactive)

The best way to test all features interactively:

```bash
source .venv/bin/activate
mcp dev recipe_server.py
```

This launches the inspector at `http://localhost:6274` where you can:
- Browse all 8 tools with descriptions
- Execute tools with custom parameters
- View API responses in real-time
- Inspect all 4 resources
- Test prompt generation
- See raw MCP protocol messages

### Example Tests in Inspector

1. **Test Recipe Search**:
   - Tool: `search_recipes`
   - Parameters: `ingredient="chicken"`, `limit=3`
   - Expected: Returns 3 chicken recipes from TheMealDB

2. **Test Measurement Conversion**:
   - Tool: `convert_measurement`
   - Parameters: `value=1`, `from_unit="cup"`, `to_unit="ml"`
   - Expected: Returns ~236.59

3. **Test Wine Pairing**:
   - Tool: `suggest_wine_pairing`
   - Parameters: `dish_name="Beef Steak"`, `cuisine="American"`
   - Expected: Returns red wine suggestions (Cabernet Sauvignon, Malbec, Syrah)

4. **View Resources**:
   - Browse to `recipes://favorites` to see favorite recipes
   - Browse to `recipes://conversion-table` for reference data

5. **Generate Prompts**:
   - Prompt: `meal_plan_generator`
   - Parameters: `dietary_prefs="low-carb"`, `days=3`
   - Expected: Returns structured meal planning prompt template

## Project Structure

```
.
├── recipe_server.py      # Main MCP server implementation
├── calculator.py         # Original calculator server (kept for reference)
├── requirements.txt      # Python dependencies (pip format)
├── pyproject.toml        # Project configuration (uv/modern Python)
├── .venv/                # Virtual environment (auto-generated after setup)
└── README.md             # This file
```

## Dependencies

- **mcp** - Model Context Protocol framework with FastMCP support (>=1.26.0)
- **requests** - HTTP library for API calls (>=2.31.0)
- **nodeenv** - Optional, for installing Node.js in venv (for MCP Inspector)

See `requirements.txt` for the complete list.

## Development

### Adding New Tools

To add a new tool to the server, use the `@mcp.tool()` decorator:

```python
@mcp.tool()
def my_tool(param1: int, param2: str) -> str:
    """Tool description for the LLM"""
    # implementation here
    return result
```

### Adding New Resources

Use the `@mcp.resource()` decorator:

```python
# Static resource
@mcp.resource("recipes://my-resource")
def my_resource() -> dict:
    """Resource description"""
    return data

# Parameterized resource
@mcp.resource("recipes://item/{item_id}")
def get_item(item_id: str) -> dict:
    """Get item by ID"""
    return {"id": item_id, "data": "..."}
```

### Adding New Prompts

Use the `@mcp.prompt()` decorator:

```python
@mcp.prompt()
def my_prompt(input_param: str) -> str:
    return f"Prompt template with {input_param}"
```

### Error Handling for API Calls

All API-calling tools include comprehensive error handling:

```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    # Process data
except requests.exceptions.Timeout:
    return {"error": "API request timed out"}
except requests.exceptions.RequestException as e:
    return {"error": f"API error: {str(e)}"}
except Exception as e:
    return {"error": f"Unexpected error: {str(e)}"}
```

## Troubleshooting

### npx not found

**Error:**
```
ERROR: npx not found. Please ensure Node.js and npm are properly installed...
```

**Solution:** Node.js is not installed. You have options:

1. **Run server without inspector** (Works everywhere):
   ```bash
   python recipe_server.py
   ```

2. **Install Node.js** (if you want the inspector):
   ```bash
   brew install node    # macOS
   # Or download from https://nodejs.org/
   ```

Then you can use: `mcp dev recipe_server.py`

### Port Already in Use

If port 8000 is already in use, the server will automatically use the next available port. Check the console output for the actual port.

### Module Not Found Error

Ensure the virtual environment is activated and dependencies are installed:
```bash
source .venv/bin/activate
uv sync  # or uv pip install -r requirements.txt
```

### API Connection Issues

If recipe search tools return errors:
- Check your internet connection
- Verify TheMealDB API is accessible: https://www.themealdb.com/api.php
- The API is free and requires no authentication
- Check for timeout errors (default: 10 seconds)

### MCP CLI Not Found

Ensure you've installed the MCP CLI in the same virtual environment:
```bash
uv pip install 'mcp[cli]'
```

## Demo Flow Suggestion

When demonstrating this server to others:

1. **Start with simple tools**: Show `convert_measurement` (no API needed)
2. **Show API integration**: Demonstrate `search_recipes` with live API calls
3. **Display complex data**: Use `get_recipe_details` to show parsed responses
4. **Browse resources**: Show static (`recipes://favorites`) and parameterized resources
5. **Generate prompts**: Create a meal plan with `meal_plan_generator`
6. **Logic demonstration**: Show `suggest_wine_pairing` rule-based decisions

This progression shows the full range of MCP capabilities: calculations, API integration, resources, and prompts.

## Resources

- [MCP Documentation](https://modelcontextprotocol.io/)
- [FastMCP Framework](https://github.com/modelcontextprotocol/python-sdk)
- [MCP CLI Documentation](https://modelcontextprotocol.io/docs/tools/cli)
- [TheMealDB API](https://www.themealdb.com/api.php)

## License

This project is provided as-is for educational and development purposes.
