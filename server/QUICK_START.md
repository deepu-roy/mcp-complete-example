# Recipe Assistant MCP Server - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
cd /Users/deepu/Code/mcp-example/server
source .venv/bin/activate
uv pip install -r requirements.txt
```

### Step 2: Run the Server
```bash
# Option A: With Inspector (Recommended)
mcp dev recipe_server.py

# Option B: Direct Server
python recipe_server.py
```

### Step 3: Test It
Open the MCP Inspector at `http://localhost:6274` and try these:

**Test Tool: convert_measurement**
- value: `2`
- from_unit: `cups`
- to_unit: `ml`
- Expected: `473.18`

**Test Tool: search_recipes**
- ingredient: `chicken`
- limit: `5`
- Expected: List of chicken recipes from TheMealDB API

**Test Tool: suggest_wine_pairing**
- dish_name: `Beef Steak`
- cuisine: `American`
- Expected: Red wine suggestions

**Test Resource: recipes://favorites**
- Browse to this resource
- Expected: List of 4 favorite recipes

**Test Prompt: meal_plan_generator**
- dietary_prefs: `vegetarian`
- days: `7`
- Expected: Structured meal planning template

---

## 📋 What You Get

### 8 Tools
1. `search_recipes` - Find recipes by ingredient (API)
2. `get_recipe_details` - Full recipe information (API)
3. `convert_measurement` - Unit conversions (calculation)
4. `scale_recipe` - Adjust serving sizes (calculation)
5. `calculate_cooking_time` - Time estimates (logic)
6. `suggest_wine_pairing` - Wine recommendations (logic)
7. `get_random_recipe` - Random recipe (API)
8. `calculate_calories_per_serving` - Nutrition calculation

### 4 Resources
1. `recipes://favorites` - Saved recipes
2. `recipes://dietary-restrictions` - User preferences
3. `recipes://recipe/{id}` - Recipe by ID (parameterized)
4. `recipes://conversion-table` - Reference data

### 3 Prompts
1. `meal_plan_generator` - Create meal plans
2. `recipe_formatter` - Format recipe data
3. `substitution_suggester` - Ingredient swaps

---

## 🎯 Quick Test Commands

Test individual tools from command line:

```bash
# Test conversion
python3 -c "from recipe_server import convert_measurement; print(convert_measurement(1, 'cup', 'ml'))"

# Test scaling
python3 -c "from recipe_server import scale_recipe; print(scale_recipe(4, 8, 2.5))"

# Test wine pairing
python3 -c "from recipe_server import suggest_wine_pairing; import json; print(json.dumps(suggest_wine_pairing('Salmon', 'Mediterranean'), indent=2))"

# Test API (requires internet)
python3 -c "from recipe_server import search_recipes; import json; print(json.dumps(search_recipes('chicken', 3), indent=2))"
```

---

## 🔧 Troubleshooting

**"Module not found"**
```bash
source .venv/bin/activate
uv pip install -r requirements.txt
```

**"npx not found" (for mcp dev)**
```bash
# Use direct server instead
python recipe_server.py
```

**"API error" or "500 Server Error"**
- TheMealDB API may be temporarily down
- Other tools still work (conversions, wine pairing, etc.)
- Try again in a few minutes

**"Port 8000 already in use"**
- Server will auto-select next available port
- Check console output for actual port number

---

## 📚 Full Documentation

- **README.md** - Complete user guide
- **CLAUDE.md** - Developer architecture guide
- **IMPLEMENTATION_SUMMARY.md** - Implementation details

---

## 🎉 Demo Flow

For presentations or demos:

1. **Start simple**: Show `convert_measurement(2, "cups", "ml")` → 473.18
2. **Show API**: Demonstrate `search_recipes("chicken", 3)` with live results
3. **Complex data**: Use `get_recipe_details("52940")` to show parsing
4. **Resources**: Browse `recipes://favorites` and `recipes://conversion-table`
5. **Prompts**: Generate `meal_plan_generator("low-carb", 3)`
6. **Logic**: Demo `suggest_wine_pairing("Beef Wellington", "French")`

This progression showcases: calculations → API calls → data parsing → resources → prompts → logic

---

**Happy Cooking with MCP! 🍳**
