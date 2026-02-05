# Recipe Assistant MCP Client

An interactive REPL (Read-Eval-Print Loop) client for testing and demonstrating all features of the Recipe Assistant MCP Server.

## Overview

This client provides a user-friendly command-line interface to:
- Test all 8 recipe and cooking tools
- Browse and read all 4 resources
- Generate and test all 3 prompts
- Run a comprehensive demo of all features
- View server information

## Features

### 🔧 Tools (8 Total)
1. **search_recipes** - Search for recipes by ingredient (TheMealDB API)
2. **get_recipe_details** - Get detailed recipe information
3. **convert_measurement** - Convert cooking measurements
4. **scale_recipe** - Scale ingredient amounts
5. **calculate_cooking_time** - Estimate cooking time
6. **suggest_wine_pairing** - Get wine recommendations
7. **get_random_recipe** - Get a random recipe
8. **calculate_calories_per_serving** - Calculate nutrition per serving

### 📚 Resources (4 Total)
1. **recipes://favorites** - List of favorite recipes
2. **recipes://dietary-restrictions** - User dietary preferences
3. **recipes://recipe/{id}** - Cached recipe by ID (parameterized)
4. **recipes://conversion-table** - Cooking conversion reference

### 💬 Prompts (3 Total)
1. **meal_plan_generator** - Generate meal planning prompts
2. **recipe_formatter** - Format recipe data prompts
3. **substitution_suggester** - Ingredient substitution prompts

## Prerequisites

- Python 3.10 or higher
- Recipe MCP Server running (see ../server/README.md)

## Installation

### 1. Navigate to the client directory
```bash
cd /Users/deepu/Code/mcp-example/client
```

### 2. Create and activate virtual environment
```bash
# Create virtual environment
python3 -m venv .venv

# Activate (macOS/Linux)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Step 1: Start the Recipe Server

In a separate terminal:
```bash
cd ../server
source .venv/bin/activate
python recipe_server.py
```

The server must be running for the client to work.

### Step 2: Run the REPL Client

In the client directory:
```bash
source .venv/bin/activate
python recipe_repl.py
```

## Interactive Menu

Once launched, you'll see the main menu:

```
==================================================================
  🍽️  RECIPE ASSISTANT - MAIN MENU
==================================================================

1. 🔧 Test Tools (8 available)
2. 📚 Browse Resources (4 available)
3. 💬 Test Prompts (3 available)
4. 🎯 Run Full Demo
5. ℹ️  Server Info
6. 🚪 Exit
```

### Menu Options Explained

#### 1. Test Tools
- Browse all 8 available tools
- Select any tool to test
- Uses pre-defined example parameters
- View results in formatted JSON

**Example Flow:**
```
1. Select "Test Tools"
2. Choose "3. convert_measurement"
3. See example: {"value": 2.0, "from_unit": "cups", "to_unit": "ml"}
4. Press Y to use example
5. View result: 473.18 ml
```

#### 2. Browse Resources
- List all static and parameterized resources
- Select any resource to read
- For parameterized resources, enter values or use examples
- View resource contents

**Example Flow:**
```
1. Select "Browse Resources"
2. Choose "1. recipes://favorites"
3. View list of 4 favorite recipes
```

#### 3. Test Prompts
- List all 3 available prompts
- Select a prompt to generate
- Provide parameters (or use examples)
- View the generated prompt template

**Example Flow:**
```
1. Select "Test Prompts"
2. Choose "1. meal_plan_generator"
3. Use example: {"dietary_prefs": "vegetarian, gluten-free", "days": "3"}
4. View generated meal planning prompt
```

#### 4. Run Full Demo
- Automatically tests multiple tools
- Reads several resources
- Generates sample prompts
- Perfect for presentations or quick overview

**Demo includes:**
- Unit conversion example
- Recipe scaling example
- Wine pairing example
- Resource reading
- Prompt generation

#### 5. Server Info
- Display server name and protocol
- Show count of available features
- View connection status

#### 6. Exit
- Gracefully exit the REPL

## Example Test Cases

### Testing Unit Conversion
```
Tool: convert_measurement
Parameters:
{
  "value": 2.0,
  "from_unit": "cups",
  "to_unit": "ml"
}
Result: 473.18
```

### Testing Recipe Scaling
```
Tool: scale_recipe
Parameters:
{
  "original_servings": 4,
  "desired_servings": 8,
  "ingredient_amount": 2.5
}
Result: 5.0
```

### Testing Wine Pairing
```
Tool: suggest_wine_pairing
Parameters:
{
  "dish_name": "Grilled Salmon",
  "cuisine": "Mediterranean"
}
Result:
{
  "dish": "Grilled Salmon",
  "cuisine": "Mediterranean",
  "wine_pairings": ["Sauvignon Blanc", "Pinot Grigio", "Champagne"],
  "pairing_reason": "Based on dish ingredients and cuisine type"
}
```

### Reading Resources
```
Resource: recipes://favorites
Result:
{
  "favorites": [
    {"id": "52874", "name": "Beef and Mustard Pie", "category": "Beef"},
    {"id": "52772", "name": "Teriyaki Chicken Casserole", "category": "Chicken"},
    ...
  ],
  "count": 4
}
```

## Troubleshooting

### "Could not find recipe_server.py"
**Solution:** Make sure the server file exists at `../server/recipe_server.py`

### "Failed to connect to server"
**Solution:**
1. Ensure the recipe server is running in another terminal
2. Check that the server is using stdio transport (not streamable-http)
3. Verify the server path in the client code

### "Connection refused" or timeout errors
**Solution:**
1. Stop any running server processes
2. Restart the recipe server
3. Restart the client

### Import errors
**Solution:**
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Architecture

### Communication Flow
```
┌─────────────────┐         stdio          ┌─────────────────┐
│                 │  ←──────────────────→   │                 │
│  Recipe REPL    │   MCP Protocol Messages │  Recipe Server  │
│  (Client)       │                         │  (Server)       │
│                 │   Tools/Resources/      │                 │
└─────────────────┘   Prompts               └─────────────────┘
```

### Key Components

**RecipeREPL Class:**
- Manages MCP session
- Provides interactive menus
- Handles tool calls, resource reads, prompt generation
- Pretty-prints results with colors

**Main Functions:**
- `show_tools_menu()` - Interactive tool testing
- `browse_resources()` - Resource exploration
- `test_prompts()` - Prompt generation
- `run_full_demo()` - Automated demo
- `show_server_info()` - Display server details

## Color-Coded Output

The REPL uses ANSI colors for better readability:
- **Green (✅)** - Success messages
- **Red (❌)** - Error messages
- **Cyan (ℹ️)** - Info messages
- **Blue** - JSON output
- **Yellow** - Warnings
- **Purple** - Headers

## Tips for Best Experience

1. **Keep server running** - The client needs an active server connection
2. **Use examples** - Pre-defined examples are provided for all features
3. **Try full demo first** - Option 4 gives a great overview
4. **Explore systematically** - Test tools → Browse resources → Test prompts
5. **Check server info** - Use option 5 to verify connection

## Advanced Usage

### Custom Tool Parameters

Instead of using examples, you can modify the code to test custom parameters:

```python
# In recipe_repl.py, modify the examples dictionary
examples = {
    "convert_measurement": {
        "value": 5.0,  # Your custom value
        "from_unit": "tbsp",  # Your custom unit
        "to_unit": "ml"
    }
}
```

### Testing API Calls

Some tools call external APIs (TheMealDB):
- `search_recipes` - Requires internet connection
- `get_recipe_details` - Requires valid recipe ID
- `get_random_recipe` - May return different results each time

If API calls fail, check:
- Internet connectivity
- TheMealDB API status (https://www.themealdb.com)
- Server logs for error details

## Project Structure

```
client/
├── recipe_repl.py          # Main REPL application (this file)
├── demo_app.py             # LangChain demo (legacy)
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── .venv/                  # Virtual environment
└── .vscode/                # VS Code settings
```

## Dependencies

- **mcp** (>=1.26.0) - Model Context Protocol SDK for client-server communication

## Related Files

- **Server:** `../server/recipe_server.py`
- **Server Docs:** `../server/README.md`
- **Server Architecture:** `../server/CLAUDE.md`

## Resources

- [MCP Documentation](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Recipe Server Features](../server/README.md)

## License

This project is provided as-is for educational and development purposes.

---

**Built with ❤️ for the MCP community**
