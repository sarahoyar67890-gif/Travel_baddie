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


def planner_agent(state: dict) -> dict:
    destination = state["destination"]
    budget = state["budget"]
    days = state.get("days", 3)
    style = state.get("travel_style", "general")

    prompt = f"""
You are an expert travel planner.

Create a detailed travel overview for:
- Destination: {destination}
- Budget level: {budget}
- Duration: {days} days
- Travel style: {style}

Include:
1. Best time to visit
2. Top 5 must-see attractions (with brief description)
3. Local cuisine highlights (3-5 dishes to try)
4. Cultural tips and etiquette
5. Getting around (local transport options)
6. Safety tips

Be specific, practical, and enthusiastic. Use emojis to make it engaging.
"""
    response = llm.invoke(prompt)
    state["travel_plan"] = response.content
    return state