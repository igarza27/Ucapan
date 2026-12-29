import json
from pathlib import Path
from urllib.parse import urlencode

import streamlit as st

st.set_page_config(page_title="Ucapan Tahun Baru 2027", page_icon="🎉")

data = urlencode(dict(st.query_params))

html = Path(__file).with_name("kalender.html").read_text(encoding="utf-8")
html = html.replace(
    "new URLSearchParams(location.search)",
    f"new URLSearchParams({json.dumps(data)})",
)

st.iframe(html, height=750)
