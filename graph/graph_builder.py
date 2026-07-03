from langgraph.graph import StateGraph, END
from graph.state import TravelState
from agents.planner_agent import planner_agent
from agents.weather_agent import weather_agent
from agents.hotel_agent import hotel_agent
from agents.budget_agent import budget_agent
from agents.itinerary_agent import itinerary_agent
from agents.tips_agent import tips_agent
from agents.final_agent import final_agent


def build_graph():
    builder = StateGraph(TravelState)

    builder.add_node("planner", planner_agent)
    builder.add_node("weather", weather_agent)
    builder.add_node("hotel", hotel_agent)
    builder.add_node("budget", budget_agent)
    builder.add_node("itinerary", itinerary_agent)
    builder.add_node("tips", tips_agent)
    builder.add_node("final", final_agent)

    builder.set_entry_point("planner")

    builder.add_edge("planner", "weather")
    builder.add_edge("weather", "hotel")
    builder.add_edge("hotel", "budget")
    builder.add_edge("budget", "itinerary")
    builder.add_edge("itinerary", "tips")
    builder.add_edge("tips", "final")
    builder.add_edge("final", END)

    return builder.compile()


graph = build_graph()