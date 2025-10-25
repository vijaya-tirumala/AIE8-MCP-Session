from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
import os
import random
from dice_roller import DiceRoller

load_dotenv()

mcp = FastMCP("mcp-server")
client = TavilyClient(os.getenv("TAVILY_API_KEY"))

@mcp.tool()
def web_search(query: str) -> str:
    """Search the web for information about the given query"""
    search_results = client.get_search_context(query=query)
    return search_results

@mcp.tool()
def roll_dice(notation: str, num_rolls: int = 1) -> str:
    """Roll the dice with the given notation"""
    roller = DiceRoller(notation, num_rolls)
    return str(roller)

# 🎉 New Tool: Random Fact Generator
@mcp.tool()
def random_fact(category: str = "") -> str:
    """Return a random fun fact, optionally filtered by category."""
    all_facts = {
        "science": [
            "Octopuses have three hearts and blue blood.",
            "An astronaut’s height can increase by up to 2 inches in space."
        ],
        "history": [
            "The first computer bug was an actual moth found in a Harvard Mark II computer.",
            "The inventor of the Pringles can is buried in one."
        ],
        "general": [
            "Python was named after Monty Python, not the snake.",
            "Bananas are berries, but strawberries are not.",
            "A group of flamingos is called a 'flamboyance'.",
            "Honey never spoils — archaeologists have found 3,000-year-old honey that’s still edible.",
            "There are more possible iterations of a game of chess than atoms in the known universe.",
            "The Eiffel Tower can be 15 cm taller during the summer."
        ]
    }

    facts_list = all_facts.get(category.lower(), sum(all_facts.values(), []))
    return f"🤓 {random.choice(facts_list)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")