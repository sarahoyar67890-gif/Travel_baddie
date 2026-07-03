# ✈️ AI Travel Agent

A fully agentic AI-powered travel planning app built with **LangGraph**, **Groq LLaMA 3.3**, and **Streamlit**. Enter any destination on Earth and get a complete, personalized travel plan in seconds — including weather, hotels, budget breakdown, day-by-day itinerary, and insider tips, wrapped in a soft sunset-glass UI.

---

## 🌟 Features

- 🗺️ **Travel Overview** — Top attractions, local cuisine, cultural tips, getting around
- 🌤️ **Weather & Packing Guide** — Climate info, temperature ranges, what to pack
- 🏨 **Hotel Recommendations** — Budget, mid-range, and luxury options with real prices
- 💰 **Budget Breakdown** — Daily cost tables, total trip estimate, flight costs, money tips
- 📅 **Day-by-Day Itinerary** — Morning, afternoon & evening plans with specific restaurants
- 💡 **Insider Tips** — Hidden gems, tourist traps, local phrases, safety info, apps to download
- 📚 **Trip History** — All past plans saved to SQLite, viewable and downloadable anytime
- ⬇️ **Download Plan** — Export your full trip plan as a `.txt` file
- 🎨 **Aesthetic UI** — Glassmorphic cards, animated sunset gradient background, pill tabs & badges

---

## 🏗️ Project Structure

```
ai-travel-agent/
│
├── app.py                     # Entry point (launches the Streamlit UI)
├── test.py                    # Terminal test without UI
├── requirements.txt           # Dependencies
├── .env.example                # Copy to .env and add your Groq API key
├── .gitignore
│
├── agents/                    # LangGraph agent nodes
│   ├── planner_agent.py       # Travel overview agent
│   ├── weather_agent.py       # Weather & packing agent
│   ├── hotel_agent.py         # Hotel recommendation agent
│   ├── budget_agent.py        # Budget planning agent
│   ├── itinerary_agent.py     # Day-by-day itinerary agent
│   ├── tips_agent.py          # Insider tips agent
│   └── final_agent.py         # Compiles all outputs (no LLM)
│
├── graph/
│   ├── graph_builder.py       # LangGraph pipeline definition
│   └── state.py                # TravelState TypedDict
│
├── database/
│   └── database.py            # SQLite CRUD operations (travel.db created at project root)
│
├── memory/
│   └── memory.py               # Session memory tracking
│
├── tools/
│   ├── weather_tool.py         # Weather utility helpers
│   └── budget_tool.py          # Budget calculation helpers
│
├── utils/
│   └── helpers.py               # Validation, formatting utilities
│
└── ui/
    └── streamlit_ui.py          # Full Streamlit web interface
```

---

## 🤖 Agent Pipeline

The app uses **LangGraph** to run 7 agents sequentially:

```
planner → weather → hotel → budget → itinerary → tips → final
```

Each agent receives the shared `TravelState`, adds its output, and passes it to the next. The `final_agent` compiles everything into one formatted document.

---

## 🚀 Getting Started

### 1. Clone or download the project

```
git clone <your-repo-url>
cd ai-travel-agent
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Get a free Groq API key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up (free, no credit card needed)
3. Go to **API Keys** → **Create Key**
4. Copy your key

### 4. Set up your `.env` file

Copy `.env.example` to `.env` and paste in your key:

```
GROQ_API_KEY=gsk_your_key_here
```

> ⚠️ No spaces, no quotes around the key.

### 5. Run the app

```
python -m streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 🧪 Test Without UI

Run the full agent pipeline in your terminal:

```
python test.py
```

---

## 🛠️ Tech Stack

| Component       | Technology                            |
| --------------- | ------------------------------------- |
| LLM             | Groq — LLaMA 3.3 70B Versatile (free) |
| Agent Framework | LangGraph                             |
| LLM Interface   | LangChain + langchain-groq            |
| Web UI          | Streamlit                             |
| Database        | SQLite (via Python `sqlite3`)         |
| Environment     | python-dotenv                         |

---

## ⚙️ Configuration

You can customize the following in each agent file (`agents/*.py`):

| Setting       | Default                   | Description                            |
| ------------- | -------------------------- | --------------------------------------- |
| `model`       | `llama-3.3-70b-versatile`  | Groq model to use                      |
| `temperature` | `0.7`                      | Creativity (0 = precise, 1 = creative) |
| `days`        | `3`                        | Default trip duration                  |

### Alternative free models on Groq

```
# Faster, lighter:
model="llama-3.1-8b-instant"

# Most capable:
model="llama-3.3-70b-versatile"
```

---

## 🗄️ Database

Trip plans are saved automatically to `travel.db` at the project root. If you ever get a database error, reset it with:

```
python -c "
import sqlite3
conn = sqlite3.connect('travel.db')
cursor = conn.cursor()
cursor.execute('DROP TABLE IF EXISTS trips')
cursor.execute('''
    CREATE TABLE trips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        destination TEXT NOT NULL,
        budget TEXT NOT NULL,
        days INTEGER DEFAULT 3,
        travel_style TEXT DEFAULT \"general\",
        final_response TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()
conn.close()
print('Done!')
"
```

---

## 🐛 Common Errors & Fixes

| Error                                  | Fix                                                                   |
| --------------------------------------- | ----------------------------------------------------------------------- |
| `GROQ_API_KEY not set`                  | Check your `.env` file is in the root folder with no spaces or quotes |
| `table trips has no column named days`  | Reset the database using the command above                            |
| `streamlit not recognized`              | Use `python -m streamlit run app.py` instead of just `streamlit run`  |
| `ModuleNotFoundError: No module named X`| Run `pip install -r requirements.txt` again inside your virtual env   |

---

## 📌 Notes

- Trip plans are AI-generated and should be verified against official sources for visa, entry requirements, and current prices.
- The app runs fully locally — your data stays on your machine.
- The `travel.db` file is auto-created on first run.

---

## 🙌 Built With

- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent orchestration
- [Groq](https://console.groq.com) — Free LLM inference
- [Streamlit](https://streamlit.io) — Web UI
- [LangChain](https://langchain.com) — LLM interface layer
