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
def hotel_agent(state: dict) -> dict:
    destination = state["destination"]
    budget = state["budget"]
    days = state.get("days", 3)
    style = state.get("travel_style", "general")

    prompt = f"""
You are a hotel and accommodation expert.

Recommend accommodations in {destination} for:
- Budget level: {budget}
- Duration: {days} nights
- Travel style: {style}

Provide:
1. 🏨 3 specific hotel/accommodation recommendations per budget tier:
   - Budget option (hostel/guesthouse) with estimated price/night in USD
   - Mid-range hotel with estimated price/night in USD
   - Luxury option with estimated price/night in USD

For each recommendation include:
   - Name and neighborhood/area
   - Why it's great for this traveler
   - Key amenities
   - Estimated price range per night

2. 📍 Best neighborhoods/areas to stay and why
3. 💡 Booking tips (best platforms, how far in advance to book)
4. ⚠️ Areas to avoid and why

Make recommendations specific to {destination} — use real hotel names or well-known property types in that city.
"""
    response = llm.invoke(prompt)
    state["hotel"] = response.content
    return state