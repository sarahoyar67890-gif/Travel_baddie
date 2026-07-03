"""
Utility tool for budget calculations.
The main budget intelligence is handled by budget_agent via Gemini LLM.
This module provides supplementary calculation utilities.
"""

# Budget tier multipliers
BUDGET_MULTIPLIERS = {
    "low": 1.0,
    "medium": 2.2,
    "high": 5.0,
    "luxury": 10.0,
}

# Base daily costs in USD (very rough baseline for calculation only)
BASE_DAILY_COSTS = {
    "accommodation": 15,
    "food": 20,
    "transport": 10,
    "activities": 15,
    "misc": 10,
}


def estimate_total_budget(budget_level: str, days: int) -> dict:
    """
    Rough estimate of total trip budget.
    Real estimates come from the LLM budget_agent.
    """
    multiplier = BUDGET_MULTIPLIERS.get(budget_level.lower(), 1.0)
    daily = {k: round(v * multiplier) for k, v in BASE_DAILY_COSTS.items()}
    daily_total = sum(daily.values())

    return {
        "budget_level": budget_level,
        "days": days,
        "estimated_daily_usd": daily_total,
        "estimated_total_usd": daily_total * days,
        "breakdown": daily,
    }


def format_currency(amount: float, currency_symbol: str = "$") -> str:
    """Format a number as currency string."""
    return f"{currency_symbol}{amount:,.0f}"


def split_costs(total: float, people: int) -> float:
    """Split total cost among travelers."""
    if people <= 0:
        return total
    return round(total / people, 2)


def budget_label_to_tier(label: str) -> str:
    """Normalize budget label."""
    label = label.lower().strip()
    mapping = {
        "low": "low", "budget": "low", "cheap": "low", "backpacker": "low",
        "medium": "medium", "mid": "medium", "moderate": "medium", "standard": "medium",
        "high": "high", "premium": "high",
        "luxury": "luxury", "ultra": "luxury", "splurge": "luxury",
    }
    return mapping.get(label, "medium")