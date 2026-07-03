import sqlite3
import json
import os
from datetime import datetime

# Always store the database at the project root, regardless of where
# the app is launched from.
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(_PROJECT_ROOT, "travel.db")

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

# Create table with all columns
cursor.execute('''
    CREATE TABLE IF NOT EXISTS trips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        destination TEXT NOT NULL,
        budget TEXT NOT NULL,
        days INTEGER DEFAULT 3,
        travel_style TEXT DEFAULT 'general',
        final_response TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()


def save_trip(destination: str, budget: str, days: int, travel_style: str, final_response: str = ""):
    """Save a completed trip plan to the database."""
    cursor.execute('''
        INSERT INTO trips (destination, budget, days, travel_style, final_response, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (destination, budget, days, travel_style, final_response, datetime.now().isoformat()))
    conn.commit()


def get_all_trips():
    """Retrieve all past trip plans."""
    cursor.execute('SELECT id, destination, budget, days, travel_style, created_at FROM trips ORDER BY created_at DESC')
    rows = cursor.fetchall()
    return [
        {
            "id": r[0],
            "destination": r[1],
            "budget": r[2],
            "days": r[3],
            "travel_style": r[4],
            "created_at": r[5],
        }
        for r in rows
    ]


def get_trip_by_id(trip_id: int):
    """Get full trip details by ID."""
    cursor.execute('SELECT * FROM trips WHERE id = ?', (trip_id,))
    row = cursor.fetchone()
    if row:
        return {
            "id": row[0],
            "destination": row[1],
            "budget": row[2],
            "days": row[3],
            "travel_style": row[4],
            "final_response": row[5],
            "created_at": row[6],
        }
    return None


def delete_trip(trip_id: int):
    """Delete a trip by ID."""
    cursor.execute('DELETE FROM trips WHERE id = ?', (trip_id,))
    conn.commit()