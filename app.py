import streamlit as st
from pathlib import Path
import streamlit.components.v1 as components

st.set_page_config(page_title="Climate Portal", layout="wide")

st.title("Climate Portal (HTML Viewer)")
st.caption("This app just displays your self-contained HTML (index.html).")

# --- Settings ---
default_path = st.sidebar.text_input("HTML file name", value="index.html")
height = st.sidebar.slider("Viewer height (px)", 600, 2000, 900, 50)

# --- Load local file from repo ---
html_path = Path(default_path)

# Fallback: allow upload at runtime (optional)
uploaded = st.file_uploader("Or upload an HTML file (optional)", type=["html", "htm"])

if uploaded is not None:
    html_bytes = uploaded.read()
    components.html(html_bytes.decode("utf-8"), height=height, scrolling=True)
elif html_path.exists():
    components.html(html_path.read_text(encoding="utf-8"), height=height, scrolling=True)
else:
    st.error(f"File not found: {html_path.resolve()}")
    st.info("Place your self-contained HTML in the repo as 'index.html' or use the uploader above.")
