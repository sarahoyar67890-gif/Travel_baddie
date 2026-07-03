# app.py — entry point
# Run with: python -m streamlit run app.py

import sys
import os

_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ROOT)

# IMPORTANT: we use exec() here instead of a normal import.
# Streamlit re-runs this script top-to-bottom on every interaction
# (button click, form submit, etc). A regular "import ui.streamlit_ui"
# would only execute that module ONCE and then be cached by Python,
# so the UI would never update after the first load. exec() forces
# the UI code to run fresh every single time.
_ui_path = os.path.join(_ROOT, "ui", "streamlit_ui.py")
with open(_ui_path, encoding="utf-8") as _f:
    exec(compile(_f.read(), _ui_path, "exec"))