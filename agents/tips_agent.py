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

def tips_agent(state: dict) -> dict:
    destination = state["destination"]
    budget = state["budget"]
    style = state.get("travel_style", "general")

    prompt = f"""
You are a seasoned traveler who has visited {destination} multiple times.

Share your INSIDER knowledge for a {style} traveler on a {budget} budget:

1. 🤫 5 Secret/Hidden Gems locals love (not in typical tourist guides)

2. ❌ 5 Tourist Traps to avoid (overpriced/overhyped things)

3. 📱 Must-have apps for visiting {destination}:
   - Transport app
   - Food delivery app
   - Maps/navigation app
   - Language/translation app

4. 🗣️ Essential local phrases (10 phrases with pronunciation):
   - Hello, Thank you, Please, Excuse me, How much?, etc.

5. 🛡️ Safety & Health:
   - Tap water: safe or not?
   - Common scams targeting tourists
   - Emergency numbers
   - Health insurance tips

6. 🎁 Best souvenirs to buy and where to get them cheaply

7. ⚡ Quick tips (10 one-liners that will make the trip better)

Be SPECIFIC to {destination} — not generic travel advice.
"""
    response = llm.invoke(prompt)
    state["tips"] = response.content
    return state