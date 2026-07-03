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

def weather_agent(state: dict) -> dict:
    destination = state["destination"]
    days = state.get("days", 3)

    prompt = f"""
You are a travel weather expert.

Provide detailed weather and climate information for: {destination}

Include:
1. 🌡️ Current season climate overview (temperature range, humidity)
2. 🌧️ Rainfall patterns and best/worst months to visit
3. ☀️ Average sunshine hours per day
4. 🧥 What clothes to pack (specific recommendations)
5. ⚠️ Weather warnings or extreme conditions to be aware of
6. 📅 Month-by-month quick climate guide (Jan-Dec, 1 line each)

Be specific with temperature numbers (Celsius and Fahrenheit).
Give practical packing advice for a {days}-day trip.
"""
    response = llm.invoke(prompt)
    state["weather"] = response.content
    return state