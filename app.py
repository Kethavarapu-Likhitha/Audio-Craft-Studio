import streamlit as st
import os
from generate_music import generate_audio

# ---------- Page Configuration ----------
st.set_page_config(
    page_title="🎶 AudioCraft : AI Music from Text",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------- Custom CSS Styling ----------
st.markdown("""
    <style>
    .main {
        background: linear-gradient(145deg, #f7f7fa, #e3e6f0);
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 0 10px rgba(0,0,0,0.08);
    }
    .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #2E4053;
        font-size: 2.5rem;
        text-align: center;
    }
    .stTextInput > div > div > input {
        font-size: 16px;
        border: 1px solid #ccc;
        border-radius: 8px;
        padding: 8px;
    }
    .stSelectbox > div > div {
        border-radius: 8px;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        padding: 10px 24px;
        border-radius: 10px;
        font-weight: bold;
        margin-top: 10px;
    }
    .stDownloadButton > button {
        background-color: #2E86C1;
        color: white;
        padding: 10px 24px;
        border-radius: 10px;
        font-weight: bold;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.title("🎶 MusicGen: Generate AI Music from Text 🎶")
st.markdown("##### Describe the music in your mind, and let AI compose it!")

# ---------- Predefined Prompts ----------
st.subheader("🎼 Choose a style or enter your own prompt:")
examples = [
    "a calm relaxing piano melody",
    "a baby crying with soft music background",
    "an upbeat pop song with female vocals",
    "a gentle lullaby for babies",
    "a sad cinematic piano tune",
    "a lo-fi chill beat with drums",
    "a rock song with electric guitar",
    "an acoustic guitar solo in a forest",
    "a techno beat for dancing",
    "a peaceful ambient melody"
]

col1, col2 = st.columns([1, 1])
with col1:
    selected_example = st.selectbox("🎵 Prompt Examples", examples)
with col2:
    custom_prompt = st.text_input("✏️ Or type your own prompt", selected_example)

# ---------- Generate Button ----------
if st.button("🚀 Generate Music"):
    with st.spinner("🎧 Composing your music... Please wait ⏳"):
        audio_path = generate_audio(custom_prompt)

    # ---------- Output ----------
    if os.path.exists(audio_path):
        st.success("✅ Music generated successfully!")
        st.audio(audio_path)
        st.download_button("⬇️ Download Your Track", data=open(audio_path, "rb"), file_name=os.path.basename(audio_path))
    else:
        st.error("❌ Error: Could not generate music.")
