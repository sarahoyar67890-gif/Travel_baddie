from typing import TypedDict, Optional

class TravelState(TypedDict):
    destination: str
    budget: str
    days: int
    travel_style: str

    travel_plan: str
    weather: str
    hotel: str
    budget_plan: str
    itinerary: str
    tips: str

    final_response: str
    error: Optional[str]