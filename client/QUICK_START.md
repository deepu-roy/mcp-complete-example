# Recipe REPL Client - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
cd /Users/deepu/Code/mcp-example/client
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Start the Server (Separate Terminal)
```bash
cd /Users/deepu/Code/mcp-example/server
source .venv/bin/activate
python recipe_server.py
```

### Step 3: Run the REPL Client
```bash
cd /Users/deepu/Code/mcp-example/client
source .venv/bin/activate
python recipe_repl.py
```

---

## 📋 What You Can Do

### Interactive Menu Options

**1. Test Tools** - Try all 8 recipe tools
- Convert measurements
- Scale recipes
- Get wine pairings
- Search recipes (API)
- And more!

**2. Browse Resources** - Explore 4 resources
- Favorite recipes list
- Dietary restrictions
- Conversion tables
- Cached recipes

**3. Test Prompts** - Generate 3 types of prompts
- Meal plan generator
- Recipe formatter
- Ingredient substitutions

**4. Run Full Demo** - Automated showcase
- Tests multiple tools
- Reads resources
- Generates prompts
- Perfect for presentations!

**5. Server Info** - View connection details

**6. Exit** - Quit the REPL

---

## 🎯 Quick Test Examples

### Test 1: Convert Measurement
```
Select: 1 (Test Tools)
Choose: 3 (convert_measurement)
Example: 2 cups → 473.18 ml
```

### Test 2: Wine Pairing
```
Select: 1 (Test Tools)
Choose: 6 (suggest_wine_pairing)
Example: Grilled Salmon → Sauvignon Blanc, Pinot Grigio, Champagne
```

### Test 3: View Favorites
```
Select: 2 (Browse Resources)
Choose: 1 (recipes://favorites)
Result: List of 4 favorite recipes
```

### Test 4: Generate Meal Plan
```
Select: 3 (Test Prompts)
Choose: 1 (meal_plan_generator)
Example: 3-day vegetarian plan prompt
```

---

## 🔧 Troubleshooting

**"Could not find recipe_server.py"**
```bash
# Make sure you're in the client directory
cd /Users/deepu/Code/mcp-example/client
# Server should be at ../server/recipe_server.py
```

**"Failed to connect to server"**
```bash
# Start the server first in a separate terminal
cd ../server
python recipe_server.py
```

**"Module 'mcp' not found"**
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 💡 Pro Tips

1. **Try the full demo first** (Option 4) - Great overview of all features
2. **Keep server running** - The REPL needs an active connection
3. **Use example parameters** - Pre-filled for convenience
4. **Watch for colors** - Green=success, Red=error, Blue=results
5. **Ctrl+C to exit** - Works anytime in the REPL

---

## 📚 Full Documentation

For detailed information, see **README.md** in this directory.

---

**Happy Testing! 🍳**
