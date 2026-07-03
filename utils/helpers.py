import re
from datetime import datetime


def clean_text(text: str) -> str:
    """Remove excessive whitespace and clean up LLM output."""
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def truncate_text(text: str, max_chars: int = 500) -> str:
    """Truncate text for preview display."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(' ', 1)[0] + "..."


def validate_destination(destination: str) -> tuple[bool, str]:
    """Basic validation for destination input."""
    if not destination or len(destination.strip()) < 2:
        return False, "Please enter a valid destination (at least 2 characters)."
    if len(destination) > 100:
        return False, "Destination name is too long. Please be more specific."
    if re.search(r'[<>{}|\\^`]', destination):
        return False, "Destination contains invalid characters."
    return True, ""


def validate_days(days: int) -> tuple[bool, str]:
    """Validate number of travel days."""
    if days < 1:
        return False, "Trip must be at least 1 day."
    if days > 30:
        return False, "Please plan trips of 30 days or fewer for best results."
    return True, ""


def format_timestamp(iso_string: str) -> str:
    """Convert ISO timestamp to readable format."""
    try:
        dt = datetime.fromisoformat(iso_string)
        return dt.strftime("%B %d, %Y at %I:%M %p")
    except Exception:
        return iso_string


def get_trip_emoji(destination: str) -> str:
    """Return a contextual emoji based on destination keywords."""
    dest = destination.lower()
    if any(w in dest for w in ["beach", "island", "maldives", "bali", "hawaii", "caribbean"]):
        return "🏖️"
    if any(w in dest for w in ["mountain", "alps", "himalayas", "everest", "swiss"]):
        return "🏔️"
    if any(w in dest for w in ["paris", "rome", "venice", "prague", "europe"]):
        return "🏛️"
    if any(w in dest for w in ["safari", "africa", "kenya", "tanzania"]):
        return "🦁"
    if any(w in dest for w in ["japan", "tokyo", "kyoto", "osaka"]):
        return "⛩️"
    if any(w in dest for w in ["dubai", "abu dhabi", "qatar", "riyadh"]):
        return "🌆"
    return "✈️"


def word_count(text: str) -> int:
    """Count words in a string."""
    return len(text.split())