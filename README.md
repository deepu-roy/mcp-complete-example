# Recipe Assistant MCP Demo

A complete demonstration of the Model Context Protocol (MCP) with a cohesive recipe and cooking theme.

## Overview

This repository contains a working MCP server and interactive client showcasing:
- **8 Recipe Tools** - Search recipes, convert measurements, scale ingredients, suggest wine pairings
- **4 Resources** - Favorites, dietary preferences, conversion tables, cached recipes
- **3 Prompts** - Meal planning, recipe formatting, ingredient substitutions

## Project Structure

```
mcp-example/
├── server/          # Recipe MCP Server (FastMCP)
│   └── recipe_server.py - 8 tools, 4 resources, 3 prompts
│
├── client/          # Interactive REPL Client
│   └── recipe_repl.py - Color-coded menu, example tests, full demo
│
└── README.md        # This file
```

## Quick Start

### 1. Start the Server

```bash
cd server
source .venv/bin/activate
pip install -r requirements.txt
python recipe_server.py
```

### 2. Run the Client (in another terminal)

```bash
cd client
source .venv/bin/activate
pip install -r requirements.txt
python recipe_repl.py
```

### 3. Try the Demo

In the REPL menu, select **Option 4** (Run Full Demo) to see all features in action.

## Features

### Server (MCP Provider)
- External API integration (TheMealDB)
- Calculation tools (measurement conversion, recipe scaling)
- Logic-based tools (wine pairing, cooking time estimation)
- Static and parameterized resources
- Prompt templates for meal planning

### Client (MCP Consumer)
- Interactive REPL with color-coded output
- Pre-filled examples for easy testing
- Resource browser
- Prompt generator
- Automated demo mode

## Documentation

- **Server Guide:** `server/README.md`
- **Client Guide:** `client/README.md`
- **Quick Start:** `server/QUICK_START.md` and `client/QUICK_START.md`
- **Architecture:** `server/CLAUDE.md`
- **Project Overview:** `PROJECT_OVERVIEW.md`

## Technologies

- **MCP Framework:** FastMCP (server), MCP Python SDK (client)
- **Transport:** stdio
- **External API:** TheMealDB (free, no authentication)
- **Language:** Python 3.10+

## What You Can Do

**Test Tools:**
- Convert 2 cups to milliliters
- Scale recipe from 4 to 8 servings
- Get wine pairing for Grilled Salmon
- Search for chicken recipes
- Calculate cooking time

**Browse Resources:**
- View favorite recipes
- Check dietary restrictions
- Access conversion tables

**Generate Prompts:**
- Create 3-day vegetarian meal plan
- Format recipe data
- Find ingredient substitutions

## Requirements

- Python 3.10 or higher
- Internet connection (for recipe API calls)

## License

Educational and demonstration purposes.

---

**Built with the Model Context Protocol**
