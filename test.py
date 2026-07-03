"""
test.py — run the full agent pipeline in the terminal, no Streamlit needed.
Usage: python test.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from graph.graph_builder import graph


def main():
    destination = input("Destination (e.g. Tokyo, Japan): ").strip() or "Tokyo, Japan"
    budget = input("Budget [low/medium/high/luxury] (default medium): ").strip() or "medium"
    days_raw = input("Number of days (default 3): ").strip()
    days = int(days_raw) if days_raw.isdigit() else 3
    travel_style = input(
        "Travel style [adventure/cultural/relaxation/foodie/family/romantic/business] "
        "(default cultural): "
    ).strip() or "cultural"

    print("\nGenerating your trip plan — this calls the LLM agents in sequence...\n")

    result = graph.invoke({
        "destination": destination,
        "budget": budget,
        "days": days,
        "travel_style": travel_style,
        "travel_plan": "",
        "weather": "",
        "hotel": "",
        "budget_plan": "",
        "itinerary": "",
        "tips": "",
        "final_response": "",
        "error": None,
    })

    print(result.get("final_response", "No plan was generated."))


if __name__ == "__main__":
    main()
