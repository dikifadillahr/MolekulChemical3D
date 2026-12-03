import os
import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------
# Konfigurasi halaman (disesuaikan dengan index.html)
# ---------------------------------------------------------------
st.set_page_config(
    page_title="Struktur Molekul 3D & Alat Kimia Analitik",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Sembunyikan header/footer/padding Streamlit & buat iframe memenuhi layar
st.markdown("""
<style>
    header[data-testid="stHeader"], footer, #MainMenu,
    [data-testid="stToolbar"], [data-testid="stDecoration"] {
        display: none !important;
        visibility: hidden !important;
    }
    .block-container, [data-testid="stAppViewContainer"], .main {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        z-index: 99999 !important;
    }
    html, body, .stApp {
        overflow: hidden !important;
        background-color: #070d1a !important;  /* sama dengan latar index.html */
        margin: 0 !important;
        padding: 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------
# Muat index.html (harus satu folder dengan app.py)
# ---------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "index.html")


@st.cache_data(show_spinner=False)
def load_html(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


if os.path.exists(HTML_PATH):
    components.html(load_html(HTML_PATH), height=900, scrolling=False)
else:
    st.error("File **index.html** tidak ditemukan. Letakkan index.html di folder yang sama dengan app.py.")
