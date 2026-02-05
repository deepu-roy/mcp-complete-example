"""
Recipe Assistant MCP Client - Interactive REPL
==============================================
A feature-rich REPL client to demonstrate all capabilities of the Recipe Assistant MCP Server.

Features:
- 8 Recipe & Cooking Tools
- 4 Recipe Resources
- 3 Meal Planning Prompts
- Interactive menu system
- Example demonstrations
- Error handling

Usage:
1. Start the Recipe MCP server:
   cd ../server
   python recipe_server.py

2. Run this REPL client:
   python recipe_repl.py
"""

import asyncio
import json
import sys
from typing import Optional
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# ANSI color codes for pretty output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text: str):
    """Print a styled header"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'=' * 70}")
    print(f"  {text}")
    print(f"{'=' * 70}{Colors.ENDC}\n")


def print_success(text: str):
    """Print success message"""
    print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")


def print_error(text: str):
    """Print error message"""
    print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")


def print_info(text: str):
    """Print info message"""
    print(f"{Colors.OKCYAN}ℹ️  {text}{Colors.ENDC}")


def print_result(data: dict):
    """Pretty print JSON result"""
    print(f"{Colors.OKBLUE}{json.dumps(data, indent=2)}{Colors.ENDC}")


class RecipeREPL:
    """Interactive REPL for Recipe Assistant MCP Server"""

    def __init__(self, session: ClientSession):
        self.session = session
        self.running = True

    async def initialize(self):
        """Initialize MCP session"""
        await self.session.initialize()
        print_success("Connected to Recipe Assistant MCP Server!")

    def show_main_menu(self):
        """Display the main menu"""
        print_header("🍽️  RECIPE ASSISTANT - MAIN MENU")
        print(f"{Colors.BOLD}1.{Colors.ENDC} 🔧 Test Tools (8 available)")
        print(f"{Colors.BOLD}2.{Colors.ENDC} 📚 Browse Resources (4 available)")
        print(f"{Colors.BOLD}3.{Colors.ENDC} 💬 Test Prompts (3 available)")
        print(f"{Colors.BOLD}4.{Colors.ENDC} 🎯 Run Full Demo")
        print(f"{Colors.BOLD}5.{Colors.ENDC} ℹ️  Server Info")
        print(f"{Colors.BOLD}6.{Colors.ENDC} 🚪 Exit")
        print()

    async def show_tools_menu(self):
        """Display and test tools menu"""
        while True:
            print_header("🔧 RECIPE TOOLS MENU")

            # List all tools
            tools_result = await self.session.list_tools()
            for i, tool in enumerate(tools_result.tools, 1):
                print(f"{Colors.BOLD}{i}.{Colors.ENDC} {tool.name}")
                print(f"   {Colors.OKCYAN}{tool.description}{Colors.ENDC}")

            print(f"{Colors.BOLD}0.{Colors.ENDC} ← Back to Main Menu")
            print()

            choice = input(f"{Colors.BOLD}Select a tool to test (0-{len(tools_result.tools)}): {Colors.ENDC}").strip()

            if choice == "0":
                break

            try:
                tool_index = int(choice) - 1
                if 0 <= tool_index < len(tools_result.tools):
                    await self.test_tool(tools_result.tools[tool_index])
                else:
                    print_error("Invalid tool number")
            except ValueError:
                print_error("Please enter a valid number")

    async def test_tool(self, tool):
        """Test a specific tool with examples"""
        print_header(f"Testing Tool: {tool.name}")
        print(f"{Colors.OKCYAN}Description: {tool.description}{Colors.ENDC}\n")

        # Provide pre-defined examples for each tool
        examples = {
            "search_recipes": {
                "ingredient": "chicken",
                "limit": 3
            },
            "get_recipe_details": {
                "recipe_id": "52940"
            },
            "convert_measurement": {
                "value": 2.0,
                "from_unit": "cups",
                "to_unit": "ml"
            },
            "scale_recipe": {
                "original_servings": 4,
                "desired_servings": 8,
                "ingredient_amount": 2.5
            },
            "calculate_cooking_time": {
                "weight_lbs": 5.0,
                "temp_fahrenheit": 350,
                "method": "roast"
            },
            "suggest_wine_pairing": {
                "dish_name": "Grilled Salmon",
                "cuisine": "Mediterranean"
            },
            "get_random_recipe": {},
            "calculate_calories_per_serving": {
                "total_calories": 800,
                "servings": 4
            }
        }

        # Show example for this tool
        if tool.name in examples:
            example_args = examples[tool.name]
            print(f"{Colors.BOLD}Example parameters:{Colors.ENDC}")
            print_result(example_args)
            print()

            use_example = input(f"{Colors.BOLD}Use example parameters? (Y/n): {Colors.ENDC}").strip().lower()

            if use_example != 'n':
                try:
                    print_info(f"Calling {tool.name}...")
                    result = await self.session.call_tool(tool.name, arguments=example_args)

                    print_success("Tool executed successfully!")
                    print(f"\n{Colors.BOLD}Result:{Colors.ENDC}")

                    # Parse and display result
                    for content in result.content:
                        if hasattr(content, 'text'):
                            try:
                                data = json.loads(content.text)
                                print_result(data)
                            except json.JSONDecodeError:
                                print(content.text)

                except Exception as e:
                    print_error(f"Error calling tool: {str(e)}")

        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def browse_resources(self):
        """Browse and read resources"""
        while True:
            print_header("📚 RECIPE RESOURCES")

            # List static resources
            resources_result = await self.session.list_resources()
            print(f"{Colors.BOLD}Static Resources:{Colors.ENDC}")
            for i, resource in enumerate(resources_result.resources, 1):
                print(f"{Colors.BOLD}{i}.{Colors.ENDC} {resource.uri}")
                print(f"   {Colors.OKCYAN}{resource.name}{Colors.ENDC}")

            # List resource templates
            templates_result = await self.session.list_resource_templates()
            template_offset = len(resources_result.resources)
            print(f"\n{Colors.BOLD}Parameterized Resources (Templates):{Colors.ENDC}")
            for i, template in enumerate(templates_result.resourceTemplates, 1):
                idx = template_offset + i
                print(f"{Colors.BOLD}{idx}.{Colors.ENDC} {template.uriTemplate}")
                print(f"   {Colors.OKCYAN}{template.name}{Colors.ENDC}")

            print(f"\n{Colors.BOLD}0.{Colors.ENDC} ← Back to Main Menu")
            print()

            total_resources = len(resources_result.resources) + len(templates_result.resourceTemplates)
            choice = input(f"{Colors.BOLD}Select a resource to read (0-{total_resources}): {Colors.ENDC}").strip()

            if choice == "0":
                break

            try:
                idx = int(choice) - 1

                if 0 <= idx < len(resources_result.resources):
                    # Static resource
                    resource = resources_result.resources[idx]
                    await self.read_resource(resource.uri)
                elif idx < total_resources:
                    # Template resource
                    template_idx = idx - len(resources_result.resources)
                    template = templates_result.resourceTemplates[template_idx]
                    await self.read_template_resource(template.uriTemplate)
                else:
                    print_error("Invalid resource number")
            except ValueError:
                print_error("Please enter a valid number")

    async def read_resource(self, uri: str):
        """Read a specific resource"""
        print_header(f"Reading Resource: {uri}")

        try:
            result = await self.session.read_resource(uri)

            print_success("Resource read successfully!")
            print(f"\n{Colors.BOLD}Content:{Colors.ENDC}")

            for content in result.contents:
                if hasattr(content, 'text'):
                    try:
                        data = json.loads(content.text)
                        print_result(data)
                    except json.JSONDecodeError:
                        print(content.text)

        except Exception as e:
            print_error(f"Error reading resource: {str(e)}")

        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def read_template_resource(self, template: str):
        """Read a parameterized resource"""
        print_header(f"Reading Template Resource: {template}")

        # Provide examples for template parameters
        examples = {
            "recipes://recipe/{recipe_id}": "52940"
        }

        # Extract parameter name from template
        param_start = template.find("{")
        param_end = template.find("}")
        if param_start != -1 and param_end != -1:
            param_name = template[param_start+1:param_end]

            # Suggest example value
            example_value = examples.get(template, "")
            if example_value:
                print(f"{Colors.BOLD}Example value for '{param_name}': {example_value}{Colors.ENDC}")

            value = input(f"{Colors.BOLD}Enter value for '{param_name}' (or press Enter for example): {Colors.ENDC}").strip()

            if not value and example_value:
                value = example_value

            if value:
                # Construct the URI
                uri = template.replace(f"{{{param_name}}}", value)
                await self.read_resource(uri)
            else:
                print_error("No value provided")
                input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def test_prompts(self):
        """Test prompts menu"""
        while True:
            print_header("💬 RECIPE PROMPTS MENU")

            # List all prompts
            prompts_result = await self.session.list_prompts()
            for i, prompt in enumerate(prompts_result.prompts, 1):
                print(f"{Colors.BOLD}{i}.{Colors.ENDC} {prompt.name}")
                if prompt.description:
                    print(f"   {Colors.OKCYAN}{prompt.description}{Colors.ENDC}")
                if prompt.arguments:
                    args = [arg.name for arg in prompt.arguments]
                    print(f"   {Colors.WARNING}Arguments: {', '.join(args)}{Colors.ENDC}")

            print(f"{Colors.BOLD}0.{Colors.ENDC} ← Back to Main Menu")
            print()

            choice = input(f"{Colors.BOLD}Select a prompt to test (0-{len(prompts_result.prompts)}): {Colors.ENDC}").strip()

            if choice == "0":
                break

            try:
                prompt_index = int(choice) - 1
                if 0 <= prompt_index < len(prompts_result.prompts):
                    await self.generate_prompt(prompts_result.prompts[prompt_index])
                else:
                    print_error("Invalid prompt number")
            except ValueError:
                print_error("Please enter a valid number")

    async def generate_prompt(self, prompt):
        """Generate a prompt with parameters"""
        print_header(f"Generating Prompt: {prompt.name}")

        # Pre-defined examples
        examples = {
            "meal_plan_generator": {
                "dietary_prefs": "vegetarian, gluten-free",
                "days": "3"
            },
            "recipe_formatter": {
                "recipe_data": '{"name": "Pasta Carbonara", "ingredients": ["pasta", "eggs", "bacon"], "instructions": "Cook pasta, fry bacon, mix with eggs"}'
            },
            "substitution_suggester": {
                "ingredient": "butter",
                "reason": "lactose intolerance"
            }
        }

        # Get example arguments
        if prompt.name in examples:
            example_args = examples[prompt.name]
            print(f"{Colors.BOLD}Example arguments:{Colors.ENDC}")
            print_result(example_args)
            print()

            use_example = input(f"{Colors.BOLD}Use example arguments? (Y/n): {Colors.ENDC}").strip().lower()

            if use_example != 'n':
                try:
                    print_info(f"Generating prompt '{prompt.name}'...")
                    result = await self.session.get_prompt(prompt.name, arguments=example_args)

                    print_success("Prompt generated successfully!")
                    print(f"\n{Colors.BOLD}Generated Prompt:{Colors.ENDC}")

                    for message in result.messages:
                        print(f"\n{Colors.BOLD}[{message.role}]:{Colors.ENDC}")
                        print(message.content.text if hasattr(message.content, 'text') else str(message.content))

                except Exception as e:
                    print_error(f"Error generating prompt: {str(e)}")

        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def run_full_demo(self):
        """Run a comprehensive demo of all features"""
        print_header("🎯 RUNNING FULL FEATURE DEMO")

        print(f"{Colors.BOLD}This demo will showcase:{Colors.ENDC}")
        print("• All 8 tools with example calls")
        print("• All 4 resources")
        print("• All 3 prompts")
        print()

        proceed = input(f"{Colors.BOLD}Proceed with full demo? (Y/n): {Colors.ENDC}").strip().lower()

        if proceed == 'n':
            return

        # Demo Tools
        print_header("🔧 DEMO: Testing Tools")
        tools_result = await self.session.list_tools()

        # Test conversion tool
        print(f"\n{Colors.BOLD}1. Testing: convert_measurement{Colors.ENDC}")
        result = await self.session.call_tool("convert_measurement", {
            "value": 2.0,
            "from_unit": "cups",
            "to_unit": "ml"
        })
        print(f"   2 cups = {json.loads(result.content[0].text)} ml")

        # Test scaling
        print(f"\n{Colors.BOLD}2. Testing: scale_recipe{Colors.ENDC}")
        result = await self.session.call_tool("scale_recipe", {
            "original_servings": 4,
            "desired_servings": 8,
            "ingredient_amount": 2.5
        })
        print(f"   Scaling 2.5 from 4 to 8 servings = {json.loads(result.content[0].text)}")

        # Test wine pairing
        print(f"\n{Colors.BOLD}3. Testing: suggest_wine_pairing{Colors.ENDC}")
        result = await self.session.call_tool("suggest_wine_pairing", {
            "dish_name": "Beef Wellington",
            "cuisine": "French"
        })
        pairing = json.loads(result.content[0].text)
        print(f"   Wine pairings for {pairing['dish']}: {', '.join(pairing['wine_pairings'])}")

        # Demo Resources
        print_header("📚 DEMO: Reading Resources")

        print(f"\n{Colors.BOLD}1. Reading: recipes://favorites{Colors.ENDC}")
        result = await self.session.read_resource("recipes://favorites")
        favorites = json.loads(result.contents[0].text)
        print(f"   Found {favorites['count']} favorite recipes")

        print(f"\n{Colors.BOLD}2. Reading: recipes://dietary-restrictions{Colors.ENDC}")
        result = await self.session.read_resource("recipes://dietary-restrictions")
        dietary = json.loads(result.contents[0].text)
        print(f"   Restrictions: {', '.join(dietary['restrictions'])}")

        # Demo Prompts
        print_header("💬 DEMO: Generating Prompts")

        print(f"\n{Colors.BOLD}1. Generating: meal_plan_generator{Colors.ENDC}")
        result = await self.session.get_prompt("meal_plan_generator", {
            "dietary_prefs": "low-carb",
            "days": "3"
        })
        print("   ✅ Meal planning prompt generated (3-day low-carb plan)")

        print_success("\n🎉 Full demo completed!")
        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def show_server_info(self):
        """Display server information"""
        print_header("ℹ️  SERVER INFORMATION")

        # Get server info
        print(f"{Colors.BOLD}Server Name:{Colors.ENDC} Recipe Assistant MCP Server")
        print(f"{Colors.BOLD}Protocol:{Colors.ENDC} Model Context Protocol (MCP)")
        print(f"{Colors.BOLD}Transport:{Colors.ENDC} stdio")
        print()

        # Count features
        tools_result = await self.session.list_tools()
        resources_result = await self.session.list_resources()
        templates_result = await self.session.list_resource_templates()
        prompts_result = await self.session.list_prompts()

        print(f"{Colors.BOLD}Available Features:{Colors.ENDC}")
        print(f"  • Tools: {len(tools_result.tools)}")
        print(f"  • Static Resources: {len(resources_result.resources)}")
        print(f"  • Resource Templates: {len(templates_result.resourceTemplates)}")
        print(f"  • Prompts: {len(prompts_result.prompts)}")

        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

    async def run(self):
        """Main REPL loop"""
        while self.running:
            self.show_main_menu()
            choice = input(f"{Colors.BOLD}Enter your choice (1-6): {Colors.ENDC}").strip()

            try:
                if choice == "1":
                    await self.show_tools_menu()
                elif choice == "2":
                    await self.browse_resources()
                elif choice == "3":
                    await self.test_prompts()
                elif choice == "4":
                    await self.run_full_demo()
                elif choice == "5":
                    await self.show_server_info()
                elif choice == "6":
                    print_info("Exiting Recipe REPL...")
                    self.running = False
                else:
                    print_error("Invalid choice. Please select 1-6.")
            except KeyboardInterrupt:
                print_info("\n\nExiting Recipe REPL...")
                self.running = False
            except Exception as e:
                print_error(f"An error occurred: {str(e)}")


async def main():
    """Main entry point"""
    print_header("🍽️  RECIPE ASSISTANT MCP CLIENT")
    print(f"{Colors.OKCYAN}Interactive REPL for testing the Recipe MCP Server{Colors.ENDC}\n")

    print_info("Starting server connection...")
    print(f"{Colors.WARNING}Note: Make sure the recipe server is running!{Colors.ENDC}")
    print(f"{Colors.WARNING}      Run: python ../server/recipe_server.py{Colors.ENDC}\n")

    # Server parameters for stdio connection
    server_params = StdioServerParameters(
        command="python",
        args=["../server/recipe_server.py"],
        env=None
    )

    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                repl = RecipeREPL(session)
                await repl.initialize()
                await repl.run()

    except FileNotFoundError:
        print_error("Could not find recipe_server.py")
        print_error("Make sure the server file is at ../server/recipe_server.py")
    except Exception as e:
        print_error(f"Failed to connect to server: {str(e)}")
        print_info("Make sure the recipe server is properly configured")

    print_header("👋 GOODBYE!")
    print(f"{Colors.OKCYAN}Thank you for using Recipe Assistant!{Colors.ENDC}\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Interrupted by user{Colors.ENDC}")
        sys.exit(0)
