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

def budget_agent(state: dict) -> dict:
    destination = state["destination"]
    budget = state["budget"]
    days = state.get("days", 3)
    style = state.get("travel_style", "general")

    prompt = f"""
You are a travel budget planning expert.

Create a detailed budget breakdown for:
- Destination: {destination}
- Budget level: {budget}
- Duration: {days} days
- Travel style: {style}

Provide a COMPLETE budget plan with:

1. 💰 Daily Cost Breakdown (in USD):
   | Category | Budget Traveler | Mid-range | Luxury |
   |----------|----------------|-----------|--------|
   | Accommodation | $X/night | $X/night | $X/night |
   | Food | $X/day | $X/day | $X/day |
   | Transport | $X/day | $X/day | $X/day |
   | Activities | $X/day | $X/day | $X/day |
   | Miscellaneous | $X/day | $X/day | $X/day |
   | TOTAL/day | $X | $X | $X |

2. 📊 Total Trip Cost for {days} days:
   - Budget traveler: $X - $X
   - Mid-range: $X - $X
   - Luxury: $X - $X

3. ✈️ Estimated Flight Costs from major hubs (USD):
   - From USA: $X - $X
   - From Europe: $X - $X
   - From Asia: $X - $X

4. 💳 Money-saving tips specific to {destination} (5 tips)

5. 💱 Currency info: local currency, exchange rate vs USD, best way to pay

6. 🚨 Hidden costs travelers often forget

Use real, current price estimates. Be specific and practical.
"""
    response = llm.invoke(prompt)
    state["budget_plan"] = response.content
    return state