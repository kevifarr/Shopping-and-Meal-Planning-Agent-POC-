# Shopping and Meal Planning Agent

## Problem and Solution Pitch

In daily life, meal planning and grocery shopping can be time-consuming. Keeping track of what's in the pantry, figuring out what meals to make, creating shopping lists, and finding the best prices across multiple stores all take up valuable time. To solve this, I built a specialized **Shopping and Meal Planning Agent** using Google's Agent Development Kit (ADK).

This intelligent multi-agent system automatically:
- Plans weekly meals based on pantry inventory and preferences
- Generates categorized shopping lists
- Compares prices across two grocery stores (FreshMart and QuickGrocer)
- Places orders at the cheapest store to maximize savings

By using this agent, I save time and streamline my household shopping process, making meal planning efficient and cost-effective.

## Agent Value

Implementing the Shopping and Meal Planning Agent can add significant value to a daily routine:

- **Time Savings**: Automates meal planning and shopping list creation, saving several hours each week
- **Cost Optimization**: Automatically compares prices between stores and selects the cheapest option, reducing grocery bills
- **Organization**: Provides clear, categorized shopping lists ensuring no key ingredients are forgotten
- **Memory**: Remembers pantry inventory and preferences across sessions, eliminating repetitive data entry
- **Mental Load Reduction**: Removes the stress of meal planning decisions and price comparisons

Overall, this agent has made meal planning stress-free and gives back valuable time to focus on other priorities.

## Features Demonstrated

This project demonstrates key concepts from the Google ADK course:

### 1. **Multi-Agent System** ✓
- **Root Agent** (`shopping_meal_coordinator`) - Orchestrates the entire system
- **Meal Planner Agent** - Specializes in creating meal plans based on pantry and preferences
- **Shopping List Agent** - Generates organized, categorized shopping lists
- **Smart Shopper Agent** - Compares prices and places orders at the cheapest store

### 2. **Custom Tools** ✓
- `save_pantry_inventory()` - Stores pantry items
- `save_meal_preferences()` - Stores dietary preferences
- `plan_meals()` - Creates multi-day meal plans
- `generate_shopping_list()` - Generates categorized shopping lists
- `get_freshmart_quote()` - Gets price quotes from FreshMart API
- `get_quickgrocer_quote()` - Gets price quotes from QuickGrocer API
- `compare_and_order()` - Compares prices and places order at cheapest store

### 3. **Sessions & Memory** ✓
- Session state management using `ToolContext`
- Persistent storage of pantry inventory, preferences, meal plans, and shopping lists
- Auto-retrieval of saved data across conversation turns
- `output_key` parameter for automatic state saving

### 4. **Observability** ✓
- Comprehensive logging with `[TOOL]`, `[MEMORY]`, `[API]`, `[COMPARE]`, `[ORDER]` prefixes
- Real-time tracking of agent delegation and tool execution
- Initialization banner showing system architecture
- Price comparison transparency

## Architecture

```
Root Agent (shopping_meal_coordinator)
├── Sub-Agent 1: meal_planner
│   ├── save_pantry_inventory()
│   ├── save_meal_preferences()
│   └── plan_meals()
├── Sub-Agent 2: shopping_list_generator
│   └── generate_shopping_list()
└── Sub-Agent 3: smart_shopper
    ├── get_freshmart_quote()
    ├── get_quickgrocer_quote()
    └── compare_and_order()
```

## Supported Stores

- **🏪 FreshMart** - Same day delivery, $7.99 delivery fee
- **🏪 QuickGrocer** - Next day delivery, $4.99 delivery fee

The agent automatically compares total prices (items + delivery) and orders from the cheapest store.

## Installation & Setup

1. **Install Google ADK**:
   ```powershell
   pip install google-adk
   ```

2. **Set up API Key**:
   Create a `.env` file in `shoppingAgent/` directory:
   ```
   GOOGLE_API_KEY=your_api_key_here
   GOOGLE_GENAI_USE_VERTEXAI=0
   ```

3. **Run the Agent**:
   ```powershell
   adk web --port 8000
   ```

4. **Access the UI**:
   Open browser to `http://localhost:8000`

## Usage Examples

### Example 1: Complete Workflow
```
User: I have rice, eggs, and cheese. I like pasta and chicken. 
      Plan meals for 3 days, create a shopping list, and order from the cheapest store.
```

The agent will:
1. Delegate to **meal_planner** to create a 3-day meal plan
2. Delegate to **shopping_list_generator** to create categorized list
3. Delegate to **smart_shopper** to get quotes from both stores and place order

### Example 2: Save Preferences
```
User: Save my pantry: eggs, milk, bread, butter, rice, chicken
User: I prefer vegetarian meals and quick recipes
User: Now plan meals for 5 days
```

The agent remembers your pantry and preferences across the conversation.

### Example 3: Direct Order with Price Comparison
```
User: Order milk, eggs, bread, chicken breast, and tomatoes
```

The smart_shopper agent will:
- Get quote from FreshMart
- Get quote from QuickGrocer
- Compare totals and show savings
- Place order at cheaper store

## Technical Stack

- **Framework**: Google ADK (Agent Development Kit)
- **Model**: gemini-2.5-flash via Google AI Studio
- **Language**: Python 3.14+
- **Session Management**: InMemorySessionService (via ADK)
- **State Management**: ToolContext for session state

## Project Structure

```
googleAgent001/
├── shoppingAgent/
│   ├── __init__.py
│   ├── agent.py          # Main agent implementation
│   └── .env              # API keys (not in git)
├── .venv/                # Virtual environment
└── README.md             # This file
```

## Course Requirements Met

✅ **Multi-agent system** - 3 specialized sub-agents with delegation  
✅ **Custom tools** - 7 custom tools for meal planning, shopping, and price comparison  
✅ **Sessions & Memory** - ToolContext for persistent state management  
✅ **Observability** - Comprehensive logging with categorized prefixes  

## Future Enhancements

- Generate Pantry items from photo
- Integration with real grocery store APIs (Lidl, CarreFour)
- Recipe recommendations based on trending meals
- Integration with calendar for meal scheduling
- Support for dietary restrictions and allergies
- Historical price tracking and best time to buy insights

