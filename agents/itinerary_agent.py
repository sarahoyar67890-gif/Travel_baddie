import os
from dotenv import load_dotenv

# Load .env BEFORE initializing the LLM
load_dotenv()

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    api_key=os.getenv("GROQ_API_KEY")  # explicitly pass the key
)

def itinerary_agent(state: dict) -> dict:
    destination = state["destination"]
    days = state.get("days", 3)
    budget = state["budget"]
    style = state.get("travel_style", "general")

    prompt = f"""
You are a world-class travel itinerary designer.

Create a DETAILED day-by-day itinerary for:
- Destination: {destination}
- Duration: {days} days
- Budget: {budget}
- Travel style: {style}

For EACH day provide:

**Day X: [Themed Title]**

🌅 Morning (8AM - 12PM):
- Activity/attraction with exact name and location
- Time needed: X hours
- Entry cost: $X or Free
- Pro tip: [specific insider tip]

☀️ Afternoon (12PM - 6PM):
- Lunch recommendation (specific restaurant name + dish to order)
- 1-2 afternoon activities with details
- Time and cost info

🌙 Evening (6PM onwards):
- Dinner recommendation (specific restaurant/area)
- Evening activity or nightlife option
- Estimated dinner cost

💡 Day Summary:
- Estimated daily spend: $X
- Distance covered: X km
- Best transport option for today

Make it a REAL itinerary with specific place names, not generic advice.
Tailor it to the {style} travel style.
"""
    response = llm.invoke(prompt)
    state["itinerary"] = response.content
    return state