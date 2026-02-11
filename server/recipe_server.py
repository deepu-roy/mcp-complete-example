# Recipe Assistant MCP Server
from mcp.server.fastmcp import FastMCP
import requests

# Instantiate MCP server
mcp = FastMCP("Recipe Assistant")

# ============================================================================
# TOOLS - Recipe and Cooking Functions
# ============================================================================

@mcp.tool()
def search_recipes(ingredient: str, limit: int = 5) -> dict:
    """Search for recipes by main ingredient using TheMealDB API"""
    try:
        url = f"https://www.themealdb.com/api/json/v1/1/filter.php?i={ingredient}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        meals = data.get("meals", [])[:limit] if data.get("meals") else []
        return {
            "ingredient": ingredient,
            "count": len(meals),
            "recipes": meals
        }
    except requests.exceptions.Timeout:
        return {"error": "API request timed out"}
    except requests.exceptions.RequestException as e:
        return {"error": f"API error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


@mcp.tool()
def get_recipe_details(recipe_id: str) -> dict:
    """Get detailed recipe information including ingredients and instructions by recipe ID"""
    try:
        url = f"https://www.themealdb.com/api/json/v1/1/lookup.php?i={recipe_id}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        meal = data.get("meals", [{}])[0] if data.get("meals") else {}

        if not meal:
            return {"error": f"Recipe with ID {recipe_id} not found"}

        # Parse ingredients (TheMealDB has strIngredient1-20 fields)
        ingredients = []
        for i in range(1, 21):
            ing = meal.get(f"strIngredient{i}", "")
            measure = meal.get(f"strMeasure{i}", "")
            if ing and ing.strip():
                ingredients.append({
                    "ingredient": ing.strip(),
                    "measure": measure.strip() if measure else ""
                })

        return {
            "id": meal.get("idMeal"),
            "name": meal.get("strMeal"),
            "category": meal.get("strCategory"),
            "cuisine": meal.get("strArea"),
            "instructions": meal.get("strInstructions"),
            "ingredients": ingredients,
            "thumbnail": meal.get("strMealThumb"),
            "youtube": meal.get("strYoutube"),
            "tags": meal.get("strTags", "").split(",") if meal.get("strTags") else []
        }
    except requests.exceptions.Timeout:
        return {"error": "API request timed out"}
    except requests.exceptions.RequestException as e:
        return {"error": f"API error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


@mcp.tool()
def convert_measurement(value: float, from_unit: str, to_unit: str) -> float:
    """Convert between cooking measurement units (tsp, tbsp, cup, ml, oz, etc.)"""
    # Conversion table to ml (base unit)
    to_ml = {
        "tsp": 4.92892, "teaspoon": 4.92892,
        "tbsp": 14.7868, "tablespoon": 14.7868,
        "cup": 236.588, "cups": 236.588,
        "ml": 1, "milliliter": 1,
        "l": 1000, "liter": 1000,
        "floz": 29.5735, "oz": 29.5735,
        "pint": 473.176, "quart": 946.353,
        "gallon": 3785.41
    }

    from_unit_lower = from_unit.lower()
    to_unit_lower = to_unit.lower()

    if from_unit_lower not in to_ml:
        return -1  # Invalid from_unit
    if to_unit_lower not in to_ml:
        return -1  # Invalid to_unit

    # Convert to ml, then to target unit
    ml_value = value * to_ml[from_unit_lower]
    result = ml_value / to_ml[to_unit_lower]
    return round(result, 2)


@mcp.tool()
def scale_recipe(original_servings: int, desired_servings: int, ingredient_amount: float) -> float:
    """Scale recipe ingredient amounts for different serving sizes"""
    if original_servings <= 0:
        return 0.0
    multiplier = desired_servings / original_servings
    return round(ingredient_amount * multiplier, 2)


@mcp.tool()
def calculate_cooking_time(weight_lbs: float, temp_fahrenheit: int, method: str) -> int:
    """Estimate cooking time in minutes based on weight, temperature, and cooking method"""
    # Basic cooking time estimates (minutes per pound)
    time_per_lb = {
        "roast": 20 if temp_fahrenheit >= 375 else 25,
        "bake": 15 if temp_fahrenheit >= 350 else 20,
        "grill": 12,
        "slow_cook": 60,
        "pressure_cook": 6
    }

    method_lower = method.lower().replace(" ", "_")
    base_time = time_per_lb.get(method_lower, 20)
    total_time = int(weight_lbs * base_time)

    return total_time


@mcp.tool()
def suggest_wine_pairing(dish_name: str, cuisine: str) -> dict:
    """Suggest wine pairings based on dish name and cuisine type"""
    dish_lower = dish_name.lower()
    cuisine_lower = cuisine.lower()

    # Simple pairing logic
    suggestions = []

    # Protein-based suggestions
    if any(word in dish_lower for word in ["chicken", "turkey", "pork"]):
        suggestions.extend(["Chardonnay", "Pinot Noir", "Riesling"])
    elif any(word in dish_lower for word in ["beef", "steak", "lamb"]):
        suggestions.extend(["Cabernet Sauvignon", "Malbec", "Syrah"])
    elif any(word in dish_lower for word in ["fish", "salmon", "seafood"]):
        suggestions.extend(["Sauvignon Blanc", "Pinot Grigio", "Champagne"])
    elif any(word in dish_lower for word in ["pasta", "pizza"]):
        suggestions.extend(["Chianti", "Sangiovese", "Pinot Grigio"])

    # Cuisine-based suggestions
    if "italian" in cuisine_lower:
        suggestions.extend(["Chianti", "Barolo", "Prosecco"])
    elif "french" in cuisine_lower:
        suggestions.extend(["Bordeaux", "Burgundy", "Champagne"])
    elif any(word in cuisine_lower for word in ["asian", "chinese", "japanese", "thai"]):
        suggestions.extend(["Riesling", "Gewürztraminer", "Sake"])

    # Remove duplicates, keep first 3
    unique_suggestions = list(dict.fromkeys(suggestions))[:3]

    return {
        "dish": dish_name,
        "cuisine": cuisine,
        "wine_pairings": unique_suggestions if unique_suggestions else ["Dry White Wine", "Light Red Wine"],
        "pairing_reason": "Based on dish ingredients and cuisine type"
    }


@mcp.tool()
def get_random_recipe() -> dict:
    """Get a random recipe suggestion from TheMealDB"""
    try:
        url = "https://www.themealdb.com/api/json/v1/1/random.php"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        meal = data.get("meals", [{}])[0] if data.get("meals") else {}

        if not meal:
            return {"error": "No random recipe found"}

        return {
            "id": meal.get("idMeal"),
            "name": meal.get("strMeal"),
            "category": meal.get("strCategory"),
            "cuisine": meal.get("strArea"),
            "thumbnail": meal.get("strMealThumb")
        }
    except requests.exceptions.Timeout:
        return {"error": "API request timed out"}
    except requests.exceptions.RequestException as e:
        return {"error": f"API error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


@mcp.tool()
def calculate_calories_per_serving(total_calories: int, servings: int) -> int:
    """Calculate calories per serving from total calories and number of servings"""
    if servings <= 0:
        return 0
    return int(total_calories / servings)


# ============================================================================
# RESOURCES - Recipe Configuration and Reference Data
# ============================================================================

@mcp.resource("recipes://favorites")
def get_favorite_recipes() -> dict:
    """Get list of user's favorite saved recipes"""
    return {
        "favorites": [
            {"id": "52874", "name": "Beef and Mustard Pie", "category": "Beef"},
            {"id": "52772", "name": "Teriyaki Chicken Casserole", "category": "Chicken"},
            {"id": "52873", "name": "Beef Wellington", "category": "Beef"},
            {"id": "52940", "name": "Brown Stew Chicken", "category": "Chicken"}
        ],
        "count": 4
    }


@mcp.resource("recipes://dietary-restrictions")
def get_dietary_restrictions() -> dict:
    """Get user's dietary preferences and restrictions"""
    return {
        "restrictions": ["gluten-free"],
        "preferences": ["low-carb", "high-protein"],
        "allergies": ["peanuts", "shellfish"],
        "preferred_cuisines": ["Italian", "Mediterranean", "Asian"]
    }


@mcp.resource("recipes://recipe/{recipe_id}")
def get_cached_recipe(recipe_id: str) -> dict:
    """Get cached recipe information by ID (parameterized resource pattern example)"""
    # In a real implementation, this would check a cache/database
    # For demo purposes, we return metadata about caching
    return {
        "id": recipe_id,
        "cached": True,
        "note": f"Recipe {recipe_id} details would be cached here",
        "example": "In production, this would avoid repeated API calls"
    }


@mcp.resource("recipes://conversion-table")
def get_conversion_table() -> dict:
    """Get common cooking measurement conversions reference"""
    return {
        "volume": {
            "1 cup": "236.588 ml",
            "1 tbsp": "14.787 ml",
            "1 tsp": "4.929 ml",
            "1 fl oz": "29.574 ml"
        },
        "weight": {
            "1 oz": "28.35 g",
            "1 lb": "453.592 g"
        },
        "temperature": {
            "description": "Common oven temperatures",
            "warm": "300°F (150°C)",
            "moderate": "350°F (175°C)",
            "hot": "400°F (200°C)",
            "very_hot": "450°F (230°C)"
        }
    }


# ============================================================================
# PROMPTS - Meal Planning and Recipe Formatting Templates
# ============================================================================

@mcp.prompt()
def meal_plan_generator(dietary_prefs: str, days: int) -> str:
    """Generate a meal planning prompt based on dietary preferences and number of days"""
    return f"""
You are a professional meal planning assistant.

Create a {days}-day meal plan with the following requirements:
- Dietary preferences: {dietary_prefs}
- Include breakfast, lunch, and dinner for each day
- Provide variety across different cuisines
- Include estimated prep time for each meal
- List all ingredients needed for the week
- Consider nutritional balance

Format the meal plan as:
Day 1:
  Breakfast: [meal name] - [prep time]
  Lunch: [meal name] - [prep time]
  Dinner: [meal name] - [prep time]

[Continue for all days]

Shopping List:
[Consolidated ingredients list organized by category]
"""


@mcp.prompt()
def recipe_formatter(recipe_data: str) -> str:
    """Generate a prompt to format recipe data into a readable recipe card"""
    return f"""
You are a recipe formatting specialist.

Format the following recipe data into a clear, easy-to-read recipe card:

Recipe Data:
{recipe_data}

Please format it with:
1. Recipe title and cuisine type
2. Prep time, cook time, total time
3. Servings
4. Ingredients list (with measurements)
5. Step-by-step instructions
6. Optional: Chef's tips or substitution suggestions
7. Nutritional information if available

Use clear formatting with headers and bullet points.
"""


@mcp.prompt()
def substitution_suggester(ingredient: str, reason: str) -> str:
    """Generate a prompt for ingredient substitution suggestions"""
    return f"""
You are a culinary expert specializing in ingredient substitutions.

I need a substitution for: {ingredient}
Reason: {reason}

Please provide:
1. 3-5 suitable substitution options
2. For each substitution:
   - What to use (with measurements/ratios)
   - How it affects the taste
   - How it affects the texture
   - Any preparation differences
3. Best substitution recommendation with reasoning
4. Any substitutions to avoid and why

Consider common pantry items and accessibility.
"""


# ============================================================================
# Execute the MCP server
# ============================================================================
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Recipe Assistant MCP Server")
    parser.add_argument(
        "--http", action="store_true",
        help="Run as streamable-HTTP server instead of stdio (default: stdio)"
    )
    parser.add_argument("--host", default="127.0.0.1", help="HTTP host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="HTTP port (default: 8000)")
    args = parser.parse_args()

    if args.http:
        print(f"Starting Recipe MCP server via streamable-HTTP on {args.host}:{args.port}")
        mcp.settings.host = args.host
        mcp.settings.port = args.port
        mcp.run(transport="streamable-http")
    else:
        mcp.run()  # stdio — default, works with MCP Inspector and subprocess clients
