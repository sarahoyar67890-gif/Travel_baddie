import streamlit as st
import sys
import os
from collections import Counter

# Make sure the project root is on the path so the package imports below work
# no matter where this file is launched from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graph.graph_builder import graph
from database.database import save_trip, get_all_trips, get_trip_by_id, delete_trip
from memory.memory import save_trip_to_memory, get_memory_summary
from utils.helpers import validate_destination, validate_days, get_trip_emoji, format_timestamp


# ── Page config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Travel Agent",
    page_icon="🪐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Agent color system ──────────────────────────────────────────────────
# Every AI agent in the pipeline gets its own signature color, used
# consistently across progress steps, tabs, and badges.
AGENT_COLORS = [
    {"key": "planner",   "label": "Overview",   "icon": "🗺️", "color": "#8b7cf6", "glow": "rgba(139,124,246,0.45)"},
    {"key": "weather",   "label": "Weather",    "icon": "🌤️", "color": "#38bdf8", "glow": "rgba(56,189,248,0.45)"},
    {"key": "hotel",     "label": "Hotels",     "icon": "🏨", "color": "#fbbf24", "glow": "rgba(251,191,36,0.45)"},
    {"key": "budget",    "label": "Budget",     "icon": "💰", "color": "#34d399", "glow": "rgba(52,211,153,0.45)"},
    {"key": "itinerary", "label": "Itinerary",  "icon": "📅", "color": "#fb7185", "glow": "rgba(251,113,133,0.45)"},
    {"key": "tips",      "label": "Insider Tips","icon": "💡", "color": "#2dd4bf", "glow": "rgba(45,212,191,0.45)"},
    {"key": "final",     "label": "Full Plan",  "icon": "✨", "color": "#f59e0b", "glow": "rgba(245,158,11,0.45)"},
]

TRAVEL_VIBES = {
    "adventure":  {"icon": "🧗", "color": "#34d399", "label": "Adventure & Outdoors"},
    "cultural":   {"icon": "🏛️", "color": "#8b7cf6", "label": "Culture & History"},
    "relaxation": {"icon": "🧘", "color": "#38bdf8", "label": "Relaxation & Wellness"},
    "foodie":     {"icon": "🍜", "color": "#fbbf24", "label": "Food & Cuisine"},
    "family":     {"icon": "👨‍👩‍👧", "color": "#fb7185", "label": "Family Friendly"},
    "romantic":   {"icon": "💑", "color": "#f472b6", "label": "Romantic Getaway"},
    "business":   {"icon": "💼", "color": "#94a3b8", "label": "Business Travel"},
}

BUDGET_META = {
    "low":    {"color": "#34d399", "glow": "rgba(52,211,153,0.4)",  "label": "Low / Backpacker"},
    "medium": {"color": "#fbbf24", "glow": "rgba(251,191,36,0.4)",  "label": "Medium / Comfortable"},
    "high":   {"color": "#38bdf8", "glow": "rgba(56,189,248,0.4)",  "label": "High / Premium"},
    "luxury": {"color": "#f472b6", "glow": "rgba(244,114,182,0.4)", "label": "Luxury / Ultra"},
}


# ── Custom CSS — cosmic aurora glass theme ──────────────────────────────
agent_css_vars = "\n".join(
    [f"    --agent-{i}: {a['color']}; --agent-{i}-glow: {a['glow']};" for i, a in enumerate(AGENT_COLORS)]
)

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Sora:wght@400;500;600;700;800&display=swap');

:root {{
    --bg-deep: #0b0e1a;
    --bg-mid: #12172b;
    --glass-bg: rgba(255, 255, 255, 0.05);
    --glass-bg-strong: rgba(255, 255, 255, 0.08);
    --glass-border: rgba(255, 255, 255, 0.12);
    --text-primary: #f1f0fb;
    --text-muted: #9aa0b4;
    --accent-1: #8b7cf6;
    --accent-2: #38bdf8;
    --accent-3: #fb7185;
{agent_css_vars}
}}

html, body, [class*="css"] {{
    font-family: 'Sora', sans-serif;
    color: var(--text-primary);
}}

h1, h2, h3 {{
    font-family: 'Space Grotesk', sans-serif;
}}

/* ── Cosmic animated background ──────────────────────────────────────── */
.stApp {{
    background:
        radial-gradient(circle at 15% 20%, rgba(139,124,246,0.18) 0%, transparent 45%),
        radial-gradient(circle at 85% 15%, rgba(56,189,248,0.16) 0%, transparent 42%),
        radial-gradient(circle at 50% 85%, rgba(251,113,133,0.14) 0%, transparent 50%),
        linear-gradient(160deg, var(--bg-deep) 0%, var(--bg-mid) 55%, #161225 100%);
    background-attachment: fixed;
    animation: drift 30s ease infinite alternate;
}}

@keyframes drift {{
    0%   {{ background-position: 0% 0%, 100% 0%, 50% 100%, 0% 0%; }}
    100% {{ background-position: 8% 6%, 92% 8%, 46% 94%, 0% 0%; }}
}}

#MainMenu, footer {{ visibility: hidden; }}
[data-testid="stHeader"] {{ background: transparent; }}

/* ── Hero ───────────────────────────────────────────────────────────── */
.hero-wrap {{ text-align: center; padding: 1.4rem 0 0.6rem 0; }}

.hero-badge {{
    display: inline-block;
    padding: 0.3rem 0.9rem;
    border-radius: 999px;
    background: var(--glass-bg-strong);
    border: 1px solid var(--glass-border);
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--accent-2);
    margin-bottom: 0.9rem;
}}

.hero-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 3.6rem;
    font-weight: 700;
    background: linear-gradient(100deg, var(--accent-1), var(--accent-2) 45%, var(--accent-3) 85%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.3rem;
    letter-spacing: -1px;
}}

.hero-sub {{ color: var(--text-muted); font-size: 1.08rem; font-weight: 500; margin-bottom: 1.2rem; }}

.hero-chips {{ display: flex; justify-content: center; gap: 0.6rem; flex-wrap: wrap; margin-bottom: 1.8rem; }}

.hero-chip {{
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    backdrop-filter: blur(10px);
    padding: 0.4rem 1rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-primary);
}}

/* ── Stat tiles ─────────────────────────────────────────────────────── */
.stat-row {{ display: flex; gap: 0.9rem; flex-wrap: wrap; margin-bottom: 1.4rem; }}
.stat-tile {{
    flex: 1 1 160px;
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    backdrop-filter: blur(12px);
    border-radius: 18px;
    padding: 1rem 1.2rem;
}}
.stat-tile .stat-num {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: var(--text-primary);
}}
.stat-tile .stat-lbl {{ color: var(--text-muted); font-size: 0.82rem; font-weight: 600; margin-top: 0.1rem; }}

/* ── Glass panels / form container ─────────────────────────────────────── */
div[data-testid="stForm"] {{
    background: var(--glass-bg);
    backdrop-filter: blur(18px);
    border-radius: 26px;
    padding: 2rem 2.2rem 1.2rem 2.2rem;
    border: 1px solid var(--glass-border);
    box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}}

.card {{
    background: var(--glass-bg);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    border: 1px solid var(--glass-border);
}}

.result-section {{
    background: var(--glass-bg-strong);
    border-radius: 16px;
    padding: 1.3rem 1.6rem;
    margin: 0.8rem 0;
    border: 1px solid var(--glass-border);
    color: var(--text-primary);
}}

/* ── Inputs ─────────────────────────────────────────────────────────── */
.stTextInput input, .stNumberInput input, div[data-baseweb="select"] > div, .stTextInput textarea {{
    border-radius: 14px !important;
    border: 1.5px solid var(--glass-border) !important;
    background: rgba(255, 255, 255, 0.06) !important;
    color: var(--text-primary) !important;
}}

.stTextInput input:focus, .stNumberInput input:focus {{
    border-color: var(--accent-2) !important;
    box-shadow: 0 0 0 3px rgba(56,189,248,0.18) !important;
}}

label, .stMarkdown p {{ color: var(--text-primary) !important; }}

/* ── Buttons ────────────────────────────────────────────────────────── */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {{
    background: linear-gradient(100deg, var(--accent-1), var(--accent-2));
    color: white !important;
    border: none;
    border-radius: 999px;
    font-weight: 700;
    padding: 0.7rem 1.4rem;
    box-shadow: 0 10px 26px rgba(139,124,246,0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}}

.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {{
    transform: translateY(-2px);
    box-shadow: 0 14px 32px rgba(139,124,246,0.5);
    color: white !important;
}}

/* ── Badges ─────────────────────────────────────────────────────────── */
.badge {{
    display: inline-block;
    padding: 0.32rem 0.9rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    margin: 0.2rem;
    border: 1px solid transparent;
}}
.badge-low    {{ background: rgba(52,211,153,0.15);  color: #6ee7b7; border-color: rgba(52,211,153,0.4); }}
.badge-medium {{ background: rgba(251,191,36,0.15);  color: #fcd34d; border-color: rgba(251,191,36,0.4); }}
.badge-high   {{ background: rgba(56,189,248,0.15);  color: #7dd3fc; border-color: rgba(56,189,248,0.4); }}
.badge-luxury {{ background: rgba(244,114,182,0.15); color: #f9a8d4; border-color: rgba(244,114,182,0.4); }}

.vibe-badge {{
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.28rem 0.8rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    margin: 0.15rem;
}}

/* ── Trip history cards ─────────────────────────────────────────────── */
.trip-card {{
    background: var(--glass-bg);
    backdrop-filter: blur(12px);
    border-radius: 16px;
    padding: 1rem 1.2rem;
    margin: 0.5rem 0;
    border: 1px solid var(--glass-border);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}}
.trip-card:hover {{ transform: translateY(-3px); box-shadow: 0 14px 34px rgba(0,0,0,0.35); }}

/* ── Progress steps — each agent glows its own color ───────────────── */
.progress-step {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.6rem 1rem;
    border-radius: 12px;
    margin: 0.3rem 0;
    font-size: 0.92rem;
    font-weight: 600;
    border: 1px solid transparent;
}}
.step-done   {{ background: rgba(255,255,255,0.05); border-color: var(--step-color); color: var(--step-color); }}
.step-active {{
    background: color-mix(in srgb, var(--step-color) 18%, transparent);
    border-color: var(--step-color);
    color: var(--text-primary);
    box-shadow: 0 0 18px var(--step-glow);
    animation: pulseStep 1.3s ease-in-out infinite;
}}
.step-pending {{ background: rgba(255,255,255,0.02); color: var(--text-muted); border-color: var(--glass-border); }}

@keyframes pulseStep {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0.55; }}
}}

/* ── Tabs — pill style, colored per agent by position ─────────────── */
.stTabs [data-baseweb="tab-list"] {{
    gap: 6px;
    background: var(--glass-bg);
    padding: 6px;
    border-radius: 999px;
    border: 1px solid var(--glass-border);
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 999px !important;
    font-weight: 600;
    padding: 0.4rem 1rem;
    color: var(--text-muted);
}}
.stTabs [data-baseweb="tab-list"] button:nth-child(1)[aria-selected="true"] {{ background: var(--agent-0) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(2)[aria-selected="true"] {{ background: var(--agent-1) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(3)[aria-selected="true"] {{ background: var(--agent-2) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(4)[aria-selected="true"] {{ background: var(--agent-3) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(5)[aria-selected="true"] {{ background: var(--agent-4) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(6)[aria-selected="true"] {{ background: var(--agent-5) !important; color: #0b0e1a !important; }}
.stTabs [data-baseweb="tab-list"] button:nth-child(7)[aria-selected="true"] {{ background: var(--agent-6) !important; color: #0b0e1a !important; }}

/* ── Sidebar ───────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #0f1224 0%, #171029 100%);
    border-right: 1px solid var(--glass-border);
}}
section[data-testid="stSidebar"] * {{ color: var(--text-primary); }}

/* Footer signature */
.footer-note {{ text-align: center; color: var(--text-muted); font-size: 0.85rem; margin-top: 2rem; padding-bottom: 1rem; }}

hr {{ border-color: var(--glass-border) !important; }}
</style>
""", unsafe_allow_html=True)


def render_agent_badge(agent):
    return (
        f'<span class="vibe-badge" style="background: color-mix(in srgb, {agent["color"]} 18%, transparent); '
        f'color:{agent["color"]}; border:1px solid color-mix(in srgb, {agent["color"]} 45%, transparent);">'
        f'{agent["icon"]} {agent["label"]}</span>'
    )


def render_vibe_badge(style_key):
    v = TRAVEL_VIBES.get(style_key)
    if not v:
        return ""
    return (
        f'<span class="vibe-badge" style="background: color-mix(in srgb, {v["color"]} 18%, transparent); '
        f'color:{v["color"]}; border:1px solid color-mix(in srgb, {v["color"]} 45%, transparent);">'
        f'{v["icon"]} {v["label"]}</span>'
    )


# ── Sidebar ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🪐 AI Travel Agent")
    st.caption("Your cosmic AI trip planner ✨")
    st.markdown("---")

    page = st.radio(
        "Navigate",
        ["🗺️ Plan a Trip", "📚 Trip History"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("### 📊 Session Summary")
    st.info(get_memory_summary())

    st.markdown("---")
    st.markdown("### 🤖 Meet Your Agent Crew")
    for a in AGENT_COLORS:
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:0.5rem;margin:0.25rem 0;">'
            f'<span style="width:10px;height:10px;border-radius:50%;background:{a["color"]};'
            f'box-shadow:0 0 8px {a["glow"]};display:inline-block;"></span>'
            f'<span style="font-size:0.85rem;">{a["icon"]} {a["label"]}</span></div>',
            unsafe_allow_html=True
        )

    st.markdown("---")
    st.markdown("""
    **Powered by:**
    - 🤖 Groq LLaMA 3.3 70B
    - 🔗 LangGraph Agents
    - 🗄️ SQLite Database
    """)


# ══════════════════════════════════════════════════════════════════════════
# PAGE 1: PLAN A TRIP
# ══════════════════════════════════════════════════════════════════════════
if "🗺️ Plan a Trip" in page:

    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-badge">7 AI agents · one seamless plan</div>
        <div class="hero-title">✈️ AI Travel Agent</div>
        <div class="hero-sub">Your intelligent travel companion — real AI planning for any destination on Earth</div>
        <div class="hero-chips">
            <span class="hero-chip">🌍 Any destination</span>
            <span class="hero-chip">🤖 7 AI agents</span>
            <span class="hero-chip">⚡ Ready in seconds</span>
            <span class="hero-chip">💾 Saved trip history</span>
            <span class="hero-chip">🎨 Vibe-matched styling</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Input Form ───────────────────────────────────────────────────────
    with st.form("trip_form"):
        col1, col2 = st.columns([2, 1])

        with col1:
            destination = st.text_input(
                "🌍 Where do you want to go?",
                placeholder="e.g. Tokyo, Japan  |  Santorini, Greece  |  New York City",
                help="Enter any city, country, or region in the world"
            )

        with col2:
            days = st.number_input(
                "📅 How many days?",
                min_value=1,
                max_value=30,
                value=3,
                step=1,
                help="Trip duration in days"
            )

        col3, col4 = st.columns(2)

        with col3:
            budget = st.selectbox(
                "💰 Budget Level",
                options=["low", "medium", "high", "luxury"],
                format_func=lambda x: {
                    "low": "🟢 Low / Backpacker",
                    "medium": "🟡 Medium / Comfortable",
                    "high": "🔵 High / Premium",
                    "luxury": "🩷 Luxury / Ultra"
                }[x]
            )

        with col4:
            travel_style = st.selectbox(
                "🎯 Travel Style",
                options=["adventure", "cultural", "relaxation", "foodie", "family", "romantic", "business"],
                format_func=lambda x: {
                    "adventure": "🧗 Adventure & Outdoors",
                    "cultural": "🏛️ Culture & History",
                    "relaxation": "🧘 Relaxation & Wellness",
                    "foodie": "🍜 Food & Cuisine",
                    "family": "👨‍👩‍👧 Family Friendly",
                    "romantic": "💑 Romantic Getaway",
                    "business": "💼 Business Travel"
                }[x]
            )

        # Live preview of the selected vibe + budget, before generating
        preview_col1, preview_col2 = st.columns(2)
        with preview_col1:
            st.markdown(render_vibe_badge(travel_style), unsafe_allow_html=True)
        with preview_col2:
            bm = BUDGET_META[budget]
            st.markdown(
                f'<span class="badge badge-{budget}">{bm["label"]}</span>',
                unsafe_allow_html=True
            )

        submitted = st.form_submit_button(
            "🚀 Generate My AI Travel Plan",
            use_container_width=True,
            type="primary"
        )

    # ── Processing ───────────────────────────────────────────────────────
    if submitted:
        # Validate inputs
        dest_ok, dest_err = validate_destination(destination)
        days_ok, days_err = validate_days(days)

        if not dest_ok:
            st.error(f"❌ {dest_err}")
        elif not days_ok:
            st.error(f"❌ {days_err}")
        else:
            emoji = get_trip_emoji(destination)
            st.markdown(f"### {emoji} Planning your trip to **{destination}**...")

            progress_placeholder = st.empty()

            with st.spinner("🤖 AI agents are working on your plan..."):
                # Show animated, per-agent-colored progress
                for i, agent in enumerate(AGENT_COLORS):
                    with progress_placeholder.container():
                        for j, a in enumerate(AGENT_COLORS):
                            if j < i:
                                st.markdown(
                                    f'<div class="progress-step step-done" style="--step-color:{a["color"]};--step-glow:{a["glow"]};">'
                                    f'✅ {a["icon"]} {a["label"]} — Done</div>',
                                    unsafe_allow_html=True
                                )
                            elif j == i:
                                st.markdown(
                                    f'<div class="progress-step step-active" style="--step-color:{a["color"]};--step-glow:{a["glow"]};">'
                                    f'⏳ {a["icon"]} {a["label"]} — Running...</div>',
                                    unsafe_allow_html=True
                                )
                            else:
                                st.markdown(
                                    f'<div class="progress-step step-pending">⬜ {a["icon"]} {a["label"]}</div>',
                                    unsafe_allow_html=True
                                )

                try:
                    result = graph.invoke({
                        "destination": destination,
                        "budget": budget,
                        "days": int(days),
                        "travel_style": travel_style,
                        "travel_plan": "",
                        "weather": "",
                        "hotel": "",
                        "budget_plan": "",
                        "itinerary": "",
                        "tips": "",
                        "final_response": "",
                        "error": None,
                    })

                    # All done
                    progress_placeholder.empty()

                    # Save to DB and memory
                    save_trip(
                        destination=destination,
                        budget=budget,
                        days=int(days),
                        travel_style=travel_style,
                        final_response=result.get("final_response", "")
                    )
                    save_trip_to_memory(destination, budget, int(days), travel_style)

                    st.success(f"✅ Your {days}-day trip to **{destination}** is ready!")
                    st.balloons()

                    # ── Quick summary strip ─────────────────────────────
                    st.markdown(
                        f'<div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin:0.6rem 0 1rem 0;">'
                        f'<span class="badge badge-{budget}">{BUDGET_META[budget]["label"]}</span>'
                        f'{render_vibe_badge(travel_style)}'
                        f'<span class="hero-chip">📅 {int(days)} days</span>'
                        f'<span class="hero-chip">{emoji} {destination}</span>'
                        f'</div>',
                        unsafe_allow_html=True
                    )

                    # ── Display Results ────────────────────────────────
                    tabs = st.tabs([f'{a["icon"]} {a["label"]}' for a in AGENT_COLORS])

                    content_map = [
                        result.get("travel_plan", ""),
                        result.get("weather", ""),
                        result.get("hotel", ""),
                        result.get("budget_plan", ""),
                        result.get("itinerary", ""),
                        result.get("tips", ""),
                        result.get("final_response", ""),
                    ]

                    for tab, content, agent in zip(tabs, content_map, AGENT_COLORS):
                        with tab:
                            st.markdown(
                                f'<div class="result-section" style="border-left:3px solid {agent["color"]};">',
                                unsafe_allow_html=True
                            )
                            st.markdown(content)
                            st.markdown('</div>', unsafe_allow_html=True)

                    # Download button
                    st.download_button(
                        label="⬇️ Download Full Trip Plan (.txt)",
                        data=result.get("final_response", ""),
                        file_name=f"trip_{destination.replace(' ', '_')}_{days}days.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                except Exception as e:
                    progress_placeholder.empty()
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.info("💡 Check that your GROQ_API_KEY is set in the .env file.")

    st.markdown('<div class="footer-note">🌸 Made with care for wanderers everywhere 🌸</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════
# PAGE 2: TRIP HISTORY
# ══════════════════════════════════════════════════════════════════════════
elif "📚 Trip History" in page:

    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-title" style="font-size:2.4rem;">📚 Your Trip History</div>
        <div class="hero-sub">All trips you've planned with the AI Travel Agent</div>
    </div>
    """, unsafe_allow_html=True)

    trips = get_all_trips()

    if not trips:
        st.info("🌍 No trips planned yet. Go to **Plan a Trip** to get started!")
    else:
        # ── Stats dashboard ─────────────────────────────────────────────
        total_trips = len(trips)
        total_days = sum(t.get("days", 0) for t in trips)
        avg_days = round(total_days / total_trips, 1) if total_trips else 0
        budget_counts = Counter(t.get("budget", "medium") for t in trips)
        top_budget = budget_counts.most_common(1)[0][0] if budget_counts else "medium"
        dest_counts = Counter(t.get("destination", "") for t in trips)
        top_dest = dest_counts.most_common(1)[0][0] if dest_counts else "—"

        st.markdown(f"""
        <div class="stat-row">
            <div class="stat-tile"><div class="stat-num">{total_trips}</div><div class="stat-lbl">🗺️ Trips Planned</div></div>
            <div class="stat-tile"><div class="stat-num">{total_days}</div><div class="stat-lbl">📅 Total Days</div></div>
            <div class="stat-tile"><div class="stat-num">{avg_days}</div><div class="stat-lbl">⏱️ Avg Trip Length</div></div>
            <div class="stat-tile"><div class="stat-num">{get_trip_emoji(top_dest) if top_dest != '—' else '🌍'}</div><div class="stat-lbl">Top: {top_dest}</div></div>
            <div class="stat-tile"><div class="stat-num" style="text-transform:capitalize;">{top_budget}</div><div class="stat-lbl">💰 Most Common Budget</div></div>
        </div>
        """, unsafe_allow_html=True)

        # ── Search + sort controls ──────────────────────────────────────
        fcol1, fcol2, fcol3 = st.columns([2, 1, 1])
        with fcol1:
            search_term = st.text_input("🔎 Search by destination", placeholder="e.g. Tokyo")
        with fcol2:
            sort_by = st.selectbox("Sort by", ["Newest first", "Oldest first", "Longest trip", "Shortest trip"])
        with fcol3:
            budget_filter = st.selectbox("Filter budget", ["All", "low", "medium", "high", "luxury"])

        filtered = trips
        if search_term:
            filtered = [t for t in filtered if search_term.lower() in t.get("destination", "").lower()]
        if budget_filter != "All":
            filtered = [t for t in filtered if t.get("budget") == budget_filter]

        if sort_by == "Newest first":
            filtered = sorted(filtered, key=lambda t: t.get("created_at", ""), reverse=True)
        elif sort_by == "Oldest first":
            filtered = sorted(filtered, key=lambda t: t.get("created_at", ""))
        elif sort_by == "Longest trip":
            filtered = sorted(filtered, key=lambda t: t.get("days", 0), reverse=True)
        elif sort_by == "Shortest trip":
            filtered = sorted(filtered, key=lambda t: t.get("days", 0))

        st.markdown(f"**{len(filtered)} of {total_trips} trips shown** — click one to view the full plan.")

        for trip in filtered:
            emoji = get_trip_emoji(trip["destination"])
            budget_key = trip['budget'] if trip.get('budget') in BUDGET_META else "medium"
            style_key = trip.get("travel_style")

            col1, col2 = st.columns([4, 1])

            with col1:
                with st.expander(f"{emoji} **{trip['destination']}** — {trip['days']} days | {format_timestamp(trip['created_at'])}"):
                    badges_html = f'<span class="badge badge-{budget_key}">{BUDGET_META[budget_key]["label"]}</span>'
                    if style_key:
                        badges_html += render_vibe_badge(style_key)
                    st.markdown(badges_html, unsafe_allow_html=True)

                    full = get_trip_by_id(trip["id"])
                    if full and full.get("final_response"):
                        st.markdown('<div class="result-section">', unsafe_allow_html=True)
                        st.text(full["final_response"])
                        st.markdown('</div>', unsafe_allow_html=True)
                        st.download_button(
                            "⬇️ Download",
                            data=full["final_response"],
                            file_name=f"trip_{trip['destination'].replace(' ','_')}.txt",
                            mime="text/plain",
                            key=f"dl_{trip['id']}"
                        )
                    else:
                        st.info("No full plan stored for this trip.")

            with col2:
                if st.button("🗑️ Delete", key=f"del_{trip['id']}"):
                    delete_trip(trip["id"])
                    st.rerun()

    st.markdown('<div class="footer-note">🌸 Made with care for wanderers everywhere 🌸</div>', unsafe_allow_html=True)