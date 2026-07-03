from datetime import datetime

# In-memory store for current session
_chat_memory = []
_session_trips = []


def save_message(role: str, content: str):
    """Save a chat message to memory."""
    _chat_memory.append({
        "role": role,
        "content": content,
        "timestamp": datetime.now().isoformat()
    })


def get_chat_history():
    """Get all messages in the current session."""
    return _chat_memory


def clear_memory():
    """Clear session memory."""
    _chat_memory.clear()


def save_trip_to_memory(destination: str, budget: str, days: int, style: str):
    """Track trips planned in this session."""
    _session_trips.append({
        "destination": destination,
        "budget": budget,
        "days": days,
        "travel_style": style,
        "timestamp": datetime.now().isoformat()
    })


def get_session_trips():
    """Get all trips planned in current session."""
    return _session_trips


def get_memory_summary():
    """Return a quick summary of what's been discussed."""
    if not _session_trips:
        return "No trips planned yet in this session."
    summary = f"Planned {len(_session_trips)} trip(s) this session:\n"
    for t in _session_trips:
        summary += f"  • {t['destination']} ({t['days']} days, {t['budget']} budget)\n"
    return summary