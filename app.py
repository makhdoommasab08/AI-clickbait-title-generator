import streamlit as st
from gpt_utils import generate_clickbait
from datetime import datetime
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Clickbait Generator",
    page_icon="📝",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- LOGIN FUNCTION ----------------
def login(username, password):
    if username == "admin" and password == "mak123":
        st.session_state.logged_in = True
    else:
        st.error("❌ Invalid username or password")

# ---------------- LOGOUT ----------------
def logout():
    st.session_state.logged_in = False

# ================= LOGIN SCREEN =================
if not st.session_state.logged_in:
    st.markdown("""
    <div class="login-card">
        <h2>🔐 Login to Makhdoom's Clickbait system</h2>
    </div>
    """, unsafe_allow_html=True)

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        login(user, pwd)

    st.stop()

# ================= MAIN APP =================
st.sidebar.button("Logout", on_click=logout)

# ---- LOAD CSS ----
css_file = "light.css"
if os.path.exists(css_file):
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---- SIDEBAR ----
st.sidebar.markdown("## Categories")
category = st.sidebar.radio(
    "",
    ["Gaming 🎮", "Tech 💻", "Finance 💰", "Motivation 🚀", "Vlogs 📹"]
)

# ---- HEADER ----
st.markdown("""
<div class="neon-header">
    <h1>📝 AI Clickbait Generator</h1>
            <h2>Next-Gen Viral title Engine</h2>
    <p>Powered by Makhdoom AI</p>
</div>
""", unsafe_allow_html=True)

# ---- LAYOUT ----
left, right = st.columns([2, 1])

# ================= LEFT =================
with left:
    st.markdown('<div class="generator-card">', unsafe_allow_html=True)
    st.markdown("<h2>Generate Viral Titles</h2>", unsafe_allow_html=True)

    prompt = st.text_input("Enter your video idea", "I tried this for 30 days")
    count = st.slider("How many titles?", 1, 2, 3)

    if st.button("Generate Titles"):
        with st.spinner("Generating viral magic..."):
            for _ in range(count):
                title = generate_clickbait(prompt, category)

                st.session_state.history.append({
                    "title": title,
                    "category": category,
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })

                st.markdown(f"""
                <div class="wave-container">
                    <span class="wave">{title}</span>
                    <span class="copy-icon"
                    onclick="navigator.clipboard.writeText('{title}')">📋</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ================= RIGHT =================
with right:
    st.markdown('<div class="history-card">', unsafe_allow_html=True)
    st.markdown("<h3>🕒 History</h3>", unsafe_allow_html=True)

    if st.session_state.history:
        for item in reversed(st.session_state.history[-10:]):
            st.markdown(f"""
            <div class="history-item">
                <b>{item['category']}</b><br>
                {item['title']}
                <span class="copy-icon"
                onclick="navigator.clipboard.writeText('{item['title']}')">📋</span>
                <div class="time">{item['time']}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No history yet")

    st.markdown('</div>', unsafe_allow_html=True)

# ---- FOOTER ----
st.markdown("""
<div class="footer">
© 2026 Makhdoom AI — Secure Clickbait Generator
</div>
""", unsafe_allow_html=True)