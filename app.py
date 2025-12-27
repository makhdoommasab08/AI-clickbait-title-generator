import streamlit as st
from gpt_utils import generate_clickbait

# Page config
st.set_page_config(
    page_title="AI Clickbait Generator",
    page_icon="🔥",
    layout="centered"
)

# Load CSS
with open("assets/bg.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🔥 AI Clickbait Title Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Powered by GPT-4 AI 🤖</p>", unsafe_allow_html=True)

category = st.selectbox(
    "Select Category",
    ["Gaming 🎮", "Tech 💻", "Finance 💰", "Motivation 🚀", "Vlogs 📹"]
)

prompt = st.text_input(
    "Enter your video idea",
    "I tried this for 30 days"
)

if st.button("Generate Viral Title 🚀"):
    with st.spinner("Generating viral magic..."):
        title = generate_clickbait(prompt, category)
        st.success(title)
