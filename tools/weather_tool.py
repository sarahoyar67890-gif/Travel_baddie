"""
Utility tool for weather-related helpers.
The main weather intelligence is handled by weather_agent via Gemini LLM.
This module provides supplementary utilities.
"""

# Season mapping by hemisphere
NORTHERN_HEMISPHERE_SEASONS = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Autumn", 10: "Autumn", 11: "Autumn",
}

SOUTHERN_HEMISPHERE_SEASONS = {
    12: "Summer", 1: "Summer", 2: "Summer",
    3: "Autumn", 4: "Autumn", 5: "Autumn",
    6: "Winter", 7: "Winter", 8: "Winter",
    9: "Spring", 10: "Spring", 11: "Spring",
}

# Countries in southern hemisphere (partial list)
SOUTHERN_COUNTRIES = [
    "australia", "new zealand", "argentina", "brazil", "chile",
    "south africa", "peru", "bolivia", "indonesia", "madagascar"
]


def get_current_season(destination: str, month: int) -> str:
    """Get the current season for a destination."""
    dest_lower = destination.lower()
    if any(country in dest_lower for country in SOUTHERN_COUNTRIES):
        return SOUTHERN_HEMISPHERE_SEASONS.get(month, "Unknown")
    return NORTHERN_HEMISPHERE_SEASONS.get(month, "Unknown")


def celsius_to_fahrenheit(c: float) -> float:
    return round((c * 9 / 5) + 32, 1)


def fahrenheit_to_celsius(f: float) -> float:
    return round((f - 32) * 5 / 9, 1)


def get_packing_essentials(climate: str) -> list:
    """Return packing essentials based on climate type."""
    packing = {
        "tropical": ["sunscreen SPF 50+", "insect repellent", "light cotton clothes",
                     "rain jacket", "sandals", "rehydration sachets"],
        "cold": ["thermal base layers", "heavy winter coat", "gloves", "woolen socks",
                 "waterproof boots", "lip balm"],
        "desert": ["high SPF sunscreen", "hat/cap", "light loose clothing",
                   "sunglasses", "reusable water bottle", "electrolyte tablets"],
        "temperate": ["layered clothing", "light jacket", "comfortable walking shoes",
                      "umbrella", "mix of warm and cool clothes"],
    }
    return packing.get(climate.lower(), packing["temperate"])