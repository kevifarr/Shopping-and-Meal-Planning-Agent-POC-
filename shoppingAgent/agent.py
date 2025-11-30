import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import ToolContext

# Load environment variables
load_dotenv()

# Validate API key
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError(
        "Missing GOOGLE_API_KEY in environment. Add it to shoppingAgent/.env"
    )


def save_pantry_inventory(items: str, tool_context: ToolContext) -> dict:
    """Saves or updates the user's pantry inventory in session memory.
    
    Args:
        items (str): Comma-separated list of pantry items to save (e.g., "eggs, milk, rice, chicken").
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: Confirmation with saved items.
    """
    print(f"[MEMORY] Saving pantry inventory to session state")
    tool_context.state["pantry_inventory"] = items
    print(f"[MEMORY] Saved: {items[:100]}...")
    
    return {
        "status": "success",
        "message": f"Pantry inventory saved: {items}",
        "item_count": len([item.strip() for item in items.split(',') if item.strip()])
    }


def save_meal_preferences(preferences: str, tool_context: ToolContext) -> dict:
    """Saves user's meal preferences to session memory for future planning.
    
    Args:
        preferences (str): User's meal preferences (e.g., "vegetarian, quick meals, Italian cuisine").
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: Confirmation with saved preferences.
    """
    print(f"[MEMORY] Saving meal preferences to session state")
    tool_context.state["meal_preferences"] = preferences
    print(f"[MEMORY] Saved preferences: {preferences}")
    
    return {
        "status": "success",
        "message": f"Preferences saved: {preferences}"
    }


def plan_meals(pantry_items: str, preferred_meals: str, servings: int = 2, days: int = 5, 
               constraints: str = "", tool_context: ToolContext = None) -> dict:
    """Plans weekly meals based on pantry inventory and preferred meals.
    
    Args:
        pantry_items (str): Comma-separated list of items currently in the pantry (e.g., "eggs, milk, rice").
        preferred_meals (str): Comma-separated list of meal ideas or preferences (e.g., "chicken stir-fry, pasta").
        servings (int): Number of servings per meal. Default is 2.
        days (int): Number of days to plan meals for. Default is 5.
        constraints (str): Dietary constraints or preferences (e.g., "budget-friendly, low-carb").
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: A dictionary with 'status' ('success' or 'error') and 'meal_plan' or 'error_message'.
    """
    print(f"[TOOL] plan_meals called for {days} days with {servings} servings")
    
    if not pantry_items or not preferred_meals:
        return {
            "status": "error",
            "error_message": "Please provide both pantry items and preferred meals."
        }
    
    # Store meal plan in session state
    meal_plan = f"""Based on your pantry: {pantry_items}
Preferred meals: {preferred_meals}
Servings: {servings}, Days: {days}, Constraints: {constraints or 'None'}

I'll create a {days}-day meal plan optimized for your preferences."""
    
    if tool_context:
        tool_context.state["last_meal_plan"] = meal_plan
        tool_context.state["meal_plan_params"] = {
            "pantry": pantry_items,
            "preferences": preferred_meals,
            "servings": servings,
            "days": days
        }
        print(f"[MEMORY] Meal plan saved to session state")
    
    print(f"[TOOL] plan_meals completed successfully")
    return {
        "status": "success",
        "meal_plan": meal_plan
    }


def generate_shopping_list(pantry_items: str, meal_plan: str, tool_context: ToolContext = None) -> dict:
    """Generates a categorized shopping list from meal plan and current pantry inventory.
    
    Args:
        pantry_items (str): Comma-separated list of items currently in the pantry.
        meal_plan (str): The meal plan text containing planned meals.
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: A dictionary with 'status' ('success' or 'error') and 'shopping_list' or 'error_message'.
    """
    print(f"[TOOL] generate_shopping_list called")
    
    # Try to retrieve meal plan from session if not provided
    if not meal_plan and tool_context and "last_meal_plan" in tool_context.state:
        meal_plan = tool_context.state["last_meal_plan"]
        print(f"[MEMORY] Retrieved meal plan from session state")
    
    # Try to retrieve pantry from session if not provided
    if not pantry_items and tool_context and "pantry_inventory" in tool_context.state:
        pantry_items = tool_context.state["pantry_inventory"]
        print(f"[MEMORY] Retrieved pantry inventory from session state")
    
    if not meal_plan:
        return {
            "status": "error",
            "error_message": "Please provide a meal plan first."
        }
    
    shopping_list = f"""Based on your meal plan and pantry ({pantry_items or 'empty'}), here's your categorized shopping list:

**Produce:** Fresh vegetables and fruits
**Protein:** Meats, fish, or plant-based proteins  
**Dairy & Eggs:** Milk, cheese, eggs, yogurt
**Pantry:** Grains, spices, oils, canned goods
**Frozen:** Frozen vegetables or prepared items
**Other:** Miscellaneous items

I'll analyze your specific meals to provide exact quantities."""
    
    if tool_context:
        tool_context.state["last_shopping_list"] = shopping_list
        print(f"[MEMORY] Shopping list saved to session state")
    
    print(f"[TOOL] generate_shopping_list completed successfully")
    return {
        "status": "success",
        "shopping_list": shopping_list
    }


def get_freshmart_quote(items: str, tool_context: ToolContext = None) -> dict:
    """Gets a price quote from FreshMart grocery store for the given items.
    
    Args:
        items (str): Comma-separated list of items to price (e.g., "milk, eggs, bread, chicken").
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: Price quote with store name, total price, breakdown, and delivery fee.
    """
    print(f"[API] Calling FreshMart API for price quote")
    
    if not items:
        return {
            "status": "error",
            "error_message": "No items provided for quote."
        }
    
    import time
    import random
    
    item_list = [item.strip() for item in items.split(',') if item.strip()]
    
    print(f"[API] FreshMart: Checking prices for {len(item_list)} items...")
    time.sleep(0.3)
    
    # Simulate FreshMart pricing (slightly lower base prices, higher delivery)
    item_prices = {item: round(random.uniform(2.0, 8.0), 2) for item in item_list}
    subtotal = sum(item_prices.values())
    delivery_fee = 7.99
    total = round(subtotal + delivery_fee, 2)
    
    quote = {
        "status": "success",
        "store": "FreshMart",
        "items": item_prices,
        "subtotal": subtotal,
        "delivery_fee": delivery_fee,
        "total": total,
        "estimated_delivery": "Same day"
    }
    
    if tool_context:
        tool_context.state["freshmart_quote"] = quote
        print(f"[MEMORY] FreshMart quote saved: ${total}")
    
    print(f"[API] FreshMart quote: ${total} (${subtotal} + ${delivery_fee} delivery)")
    return quote


def get_quickgrocer_quote(items: str, tool_context: ToolContext = None) -> dict:
    """Gets a price quote from QuickGrocer store for the given items.
    
    Args:
        items (str): Comma-separated list of items to price (e.g., "milk, eggs, bread, chicken").
        tool_context (ToolContext): Context for accessing session state.
    
    Returns:
        dict: Price quote with store name, total price, breakdown, and delivery fee.
    """
    print(f"[API] Calling QuickGrocer API for price quote")
    
    if not items:
        return {
            "status": "error",
            "error_message": "No items provided for quote."
        }
    
    import time
    import random
    
    item_list = [item.strip() for item in items.split(',') if item.strip()]
    
    print(f"[API] QuickGrocer: Checking prices for {len(item_list)} items...")
    time.sleep(0.3)
    
    # Simulate QuickGrocer pricing (slightly higher base prices, lower delivery)
    item_prices = {item: round(random.uniform(2.5, 8.5), 2) for item in item_list}
    subtotal = sum(item_prices.values())
    delivery_fee = 4.99
    total = round(subtotal + delivery_fee, 2)
    
    quote = {
        "status": "success",
        "store": "QuickGrocer",
        "items": item_prices,
        "subtotal": subtotal,
        "delivery_fee": delivery_fee,
        "total": total,
        "estimated_delivery": "Next day"
    }
    
    if tool_context:
        tool_context.state["quickgrocer_quote"] = quote
        print(f"[MEMORY] QuickGrocer quote saved: ${total}")
    
    print(f"[API] QuickGrocer quote: ${total} (${subtotal} + ${delivery_fee} delivery)")
    return quote


def compare_and_order(tool_context: ToolContext) -> dict:
    """Compares quotes from both stores and places order at the cheapest one.
    
    Args:
        tool_context (ToolContext): Context for accessing session state with stored quotes.
    
    Returns:
        dict: Order confirmation with chosen store, price comparison, and order ID.
    """
    print(f"[TOOL] Comparing prices from both stores...")
    
    if not tool_context:
        return {
            "status": "error",
            "error_message": "No context available."
        }
    
    freshmart = tool_context.state.get("freshmart_quote")
    quickgrocer = tool_context.state.get("quickgrocer_quote")
    
    if not freshmart or not quickgrocer:
        return {
            "status": "error",
            "error_message": "Please get quotes from both stores first."
        }
    
    print(f"[COMPARE] FreshMart: ${freshmart['total']}")
    print(f"[COMPARE] QuickGrocer: ${quickgrocer['total']}")
    
    # Determine cheapest
    if freshmart['total'] <= quickgrocer['total']:
        winner = freshmart
        savings = round(quickgrocer['total'] - freshmart['total'], 2)
    else:
        winner = quickgrocer
        savings = round(freshmart['total'] - quickgrocer['total'], 2)
    
    import random
    order_id = f"ORD-{random.randint(100000, 999999)}"
    
    print(f"[ORDER] Placing order at {winner['store']} (saves ${savings})")
    
    order_result = {
        "status": "success",
        "order_id": order_id,
        "chosen_store": winner['store'],
        "total_paid": winner['total'],
        "comparison": {
            "freshmart_total": freshmart['total'],
            "quickgrocer_total": quickgrocer['total'],
            "savings": savings
        },
        "delivery": winner['estimated_delivery'],
        "message": f"Order {order_id} placed at {winner['store']} for ${winner['total']} (saved ${savings})"
    }
    
    tool_context.state["final_order"] = order_result
    print(f"[MEMORY] Final order saved to session state")
    
    return order_result


# Sub-agent specialized in meal planning
meal_planner_agent = Agent(
    name="meal_planner",
    model="gemini-2.5-flash",
    description="Specialized agent for planning weekly meals based on pantry inventory and user preferences.",
    instruction=(
        "You are a Meal Planning Specialist. Your job is to: "
        "1. Help users plan meals for multiple days based on their pantry items and preferences "
        "2. Use the 'save_pantry_inventory' tool when users share their pantry contents "
        "3. Use the 'save_meal_preferences' tool when users share dietary preferences "
        "4. Use the 'plan_meals' tool to create detailed meal plans "
        "Consider dietary constraints, serving sizes, and variety. "
        "Be creative and suggest balanced meals."
    ),
    tools=[save_pantry_inventory, save_meal_preferences, plan_meals],
)

# Sub-agent specialized in shopping list generation
shopping_list_agent = Agent(
    name="shopping_list_generator",
    model="gemini-2.5-flash",
    description="Specialized agent for generating categorized shopping lists from meal plans.",
    instruction=(
        "You are a Shopping List Specialist. Your job is to: "
        "1. Take meal plans and current pantry inventory "
        "2. Generate organized, categorized shopping lists "
        "3. Use the 'generate_shopping_list' tool to create the list "
        "Ensure the list is well-organized by category (Produce, Protein, Dairy, etc.) "
        "and accounts for items already in the pantry."
    ),
    tools=[generate_shopping_list],
    output_key="shopping_list",  # Auto-save shopping lists to session state
)

# Sub-agent specialized in price comparison and ordering
online_shopper_agent = Agent(
    name="smart_shopper",
    model="gemini-2.5-flash",
    description="Specialized agent that compares prices between FreshMart and QuickGrocer, then orders from the cheapest store.",
    instruction=(
        "You are a Smart Shopping Agent that finds the best deals. Your workflow is: "
        "1. When a user wants to order groceries, FIRST call 'get_freshmart_quote' with the items "
        "2. THEN call 'get_quickgrocer_quote' with the SAME items "
        "3. FINALLY call 'compare_and_order' to select the cheapest store and place the order "
        "Always get quotes from BOTH stores before ordering. "
        "Present the price comparison clearly to the user, showing savings."
    ),
    tools=[get_freshmart_quote, get_quickgrocer_quote, compare_and_order],
    output_key="order_confirmation",
)

# Root agent that coordinates the multi-agent system
root_agent = Agent(
    name="shopping_meal_coordinator",
    model="gemini-2.5-flash",
    description="Main coordinator for shopping and meal planning tasks. Delegates to specialized sub-agents.",
    instruction=(
        "You are the Shopping and Meal Planning Coordinator. "
        "You manage a team of specialized agents to help users with meal planning and shopping. "
        "\n"
        "**Your Sub-Agents:**\n"
        "- meal_planner: Handles meal planning, pantry inventory, and preferences\n"
        "- shopping_list_generator: Creates shopping lists from meal plans\n"
        "- smart_shopper: Compares prices at FreshMart and QuickGrocer, orders from cheapest\n"
        "\n"
        "**Complete Workflow:**\n"
        "1. When users want to plan meals → delegate to meal_planner\n"
        "2. When users need a shopping list → delegate to shopping_list_generator\n"
        "3. When users want to order groceries → delegate to smart_shopper (auto-compares prices)\n"
        "4. For full automation (meal plan + list + order), coordinate all three agents\n"
        "\n"
        "The smart_shopper will automatically compare both stores and choose the cheapest. "
        "Always be friendly and explain what you're doing. "
        "Use your sub-agents to provide specialized assistance."
    ),
    sub_agents=[meal_planner_agent, shopping_list_agent, online_shopper_agent],
)

print("=" * 60)
print("✓ Shopping & Meal Planning Agent System Initialized")
print("=" * 60)
print("Multi-Agent System:")
print("  → Root Agent: shopping_meal_coordinator")
print("  → Sub-Agent 1: meal_planner (with memory tools)")
print("  → Sub-Agent 2: shopping_list_generator")
print("  → Sub-Agent 3: smart_shopper (price comparison)")
print()
print("Supported Stores:")
print("  🏪 FreshMart (Same day delivery)")
print("  🏪 QuickGrocer (Next day delivery)")
print()
print("Features Enabled:")
print("  ✓ Multi-agent delegation (3 sub-agents)")
print("  ✓ Session state & memory")
print("  ✓ Observability (logging)")
print("  ✓ Custom tools (API integration)")
print("  ✓ Price comparison & smart ordering")
print("=" * 60)
