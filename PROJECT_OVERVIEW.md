# Recipe Assistant MCP Project

Complete implementation of a Model Context Protocol (MCP) server and client demonstrating **Tools**, **Resources**, and **Prompts** with a cohesive recipe and cooking theme.

## 📁 Project Structure

```
mcp-example/
├── server/                      # Recipe MCP Server
│   ├── recipe_server.py         # Main server (8 tools, 4 resources, 3 prompts)
│   ├── calculator.py            # Legacy calculator server (reference)
│   ├── README.md                # Server documentation
│   ├── CLAUDE.md                # Architecture guide
│   ├── IMPLEMENTATION_SUMMARY.md # Implementation details
│   ├── QUICK_START.md           # Quick reference
│   ├── requirements.txt         # Server dependencies
│   └── pyproject.toml           # Server configuration
│
├── client/                      # Recipe REPL Client
│   ├── recipe_repl.py           # Interactive REPL (558 lines)
│   ├── demo_app.py              # LangChain demo (legacy)
│   ├── README.md                # Client documentation
│   ├── CLIENT_SUMMARY.md        # Client implementation details
│   ├── QUICK_START.md           # Quick reference
│   ├── requirements.txt         # Client dependencies
│   └── pyproject.toml           # Client configuration
│
└── PROJECT_OVERVIEW.md          # This file
```

## 🎯 Project Goals

### Achieved Objectives
✅ **Cohesive Theme** - All features relate to recipes and cooking
✅ **API Integration** - TheMealDB API (free, no auth)
✅ **Mixed Tool Types** - API calls, calculations, and logic
✅ **Comprehensive Demo** - Interactive REPL client
✅ **Production Ready** - Error handling, documentation, testing
✅ **Educational Value** - Clear examples and patterns

## 🍽️ Recipe MCP Server

### Features (8 Tools)
1. **search_recipes** - Search by ingredient (API)
2. **get_recipe_details** - Full recipe info (API)
3. **convert_measurement** - Unit conversion (calculation)
4. **scale_recipe** - Ingredient scaling (calculation)
5. **calculate_cooking_time** - Time estimation (logic)
6. **suggest_wine_pairing** - Wine recommendations (logic)
7. **get_random_recipe** - Random recipe (API)
8. **calculate_calories_per_serving** - Nutrition (calculation)

### Resources (4 Total)
1. **recipes://favorites** - Favorite recipes list
2. **recipes://dietary-restrictions** - User preferences
3. **recipes://recipe/{id}** - Cached recipe (parameterized)
4. **recipes://conversion-table** - Conversion reference

### Prompts (3 Total)
1. **meal_plan_generator** - Meal planning template
2. **recipe_formatter** - Recipe formatting instructions
3. **substitution_suggester** - Ingredient substitution guide

### Technologies
- **Framework:** FastMCP
- **Transport:** stdio (default), streamable-http (optional)
- **API:** TheMealDB (free, no authentication)
- **Dependencies:** mcp, requests

### Quick Start
```bash
cd server
source .venv/bin/activate
pip install -r requirements.txt
python recipe_server.py
```

**Documentation:** See `server/README.md`

---

## 💻 Recipe REPL Client

### Features
- **Interactive Menu** - User-friendly CLI interface
- **8 Tool Tests** - Pre-filled examples for each tool
- **4 Resource Browser** - Explore static and parameterized resources
- **3 Prompt Generator** - Generate meal planning prompts
- **Full Demo Mode** - Automated showcase of all features
- **Color Output** - ANSI colors for better UX
- **Error Handling** - Graceful error messages

### Menu Options
1. **Test Tools** - Interactive tool testing with examples
2. **Browse Resources** - Read static and parameterized resources
3. **Test Prompts** - Generate prompts with parameters
4. **Run Full Demo** - Automated demonstration
5. **Server Info** - Connection and feature information
6. **Exit** - Quit the REPL

### Technologies
- **SDK:** MCP Python SDK
- **Transport:** stdio client
- **UI:** Interactive REPL with colors
- **Dependencies:** mcp

### Quick Start
```bash
# Terminal 1: Start server
cd server && python recipe_server.py

# Terminal 2: Run client
cd client
source .venv/bin/activate
pip install -r requirements.txt
python recipe_repl.py
```

**Documentation:** See `client/README.md`

---

## 🚀 Quick Demo (5 Minutes)

### Terminal 1: Start the Server
```bash
cd /Users/deepu/Code/mcp-example/server
source .venv/bin/activate
python recipe_server.py
```

### Terminal 2: Run the Client
```bash
cd /Users/deepu/Code/mcp-example/client
source .venv/bin/activate
python recipe_repl.py
```

### In the REPL
1. Press **4** (Run Full Demo)
2. Press **Y** to proceed
3. Watch automated tests of:
   - Unit conversion
   - Recipe scaling
   - Wine pairing
   - Resource reading
   - Prompt generation

---

## 📚 Documentation Guide

### For Users
1. **Server Setup:** `server/README.md`
2. **Client Setup:** `client/README.md`
3. **Quick Start:** `server/QUICK_START.md` and `client/QUICK_START.md`

### For Developers
1. **Server Architecture:** `server/CLAUDE.md`
2. **Implementation Details:** `server/IMPLEMENTATION_SUMMARY.md`
3. **Client Implementation:** `client/CLIENT_SUMMARY.md`

### For Presenters
1. Run full demo (REPL option 4)
2. Show specific features interactively
3. Reference implementation summaries

---

## 🔧 Technical Architecture

### Communication Flow
```
┌─────────────────┐         stdio          ┌─────────────────┐
│                 │  ←──────────────────→   │                 │
│  Recipe REPL    │   MCP Protocol Messages │  Recipe Server  │
│  (Client)       │                         │  (FastMCP)      │
│                 │   Tools/Resources/      │                 │
└─────────────────┘   Prompts               └─────────────────┘
```

### Server Components
- **FastMCP Framework** - Server implementation
- **TheMealDB API** - Recipe data source
- **Requests Library** - HTTP client
- **Error Handling** - Timeout and exception handling

### Client Components
- **MCP Python SDK** - Client library
- **stdio_client** - Transport layer
- **ClientSession** - Session management
- **ANSI Colors** - Terminal formatting

---

## ✅ Testing

### Server Tests
```bash
cd server
python -c "
from recipe_server import convert_measurement
print(convert_measurement(1, 'cup', 'ml'))  # Should print 236.59
"
```

### Client Tests
```bash
cd client
python recipe_repl.py
# Select option 4 (Full Demo)
```

### Integration Test
1. Start server: `cd server && python recipe_server.py`
2. Run client: `cd client && python recipe_repl.py`
3. Test each menu option
4. Verify all tools, resources, and prompts work

---

## 🎓 Learning Objectives

This project demonstrates:

### MCP Server Concepts
- ✅ Tool registration with `@mcp.tool()`
- ✅ Resource registration with `@mcp.resource()`
- ✅ Prompt registration with `@mcp.prompt()`
- ✅ External API integration
- ✅ Error handling patterns
- ✅ Multiple transport types

### MCP Client Concepts
- ✅ ClientSession management
- ✅ stdio client transport
- ✅ Tool calling
- ✅ Resource reading
- ✅ Prompt generation
- ✅ Feature discovery (list_tools, list_resources, list_prompts)

### Best Practices
- ✅ Cohesive theme design
- ✅ Comprehensive error handling
- ✅ User-friendly interfaces
- ✅ Complete documentation
- ✅ Example-driven testing
- ✅ Production-ready patterns

---

## 🔗 Quick Links

### Server
- [Server README](server/README.md)
- [Server Architecture](server/CLAUDE.md)
- [Implementation Summary](server/IMPLEMENTATION_SUMMARY.md)
- [Quick Start](server/QUICK_START.md)

### Client
- [Client README](client/README.md)
- [Client Summary](client/CLIENT_SUMMARY.md)
- [Quick Start](client/QUICK_START.md)

### Resources
- [MCP Documentation](https://modelcontextprotocol.io/)
- [FastMCP Framework](https://github.com/modelcontextprotocol/python-sdk)
- [TheMealDB API](https://www.themealdb.com/api.php)

---
