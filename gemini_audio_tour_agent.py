import streamlit as st
import asyncio
from manager import TourManager
import json
import os
import google.generativeai as genai
from gtts import gTTS
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def tts(text):
    """Convert text to speech using gTTS instead of OpenAI TTS"""
    speech_file_path = Path(__file__).parent / "speech_tour.mp3"
    tts = gTTS(text=text, lang="en")
    tts.save(str(speech_file_path))
    return speech_file_path

def run_async(func, *args, **kwargs):
    try:
        return asyncio.run(func(*args, **kwargs))
    except RuntimeError:
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(func(*args, **kwargs))

# Streamlit UI
st.set_page_config(
    page_title="AI Audio Tour Agent (Gemini)",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Sidebar
with st.sidebar:
    st.title("🔑 Settings")
    api_key = st.text_input("Gemini API Key:", type="password")
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        genai.configure(api_key=api_key)
        st.success("API key saved!")

# Main UI
st.title("🎧 AI Audio Tour Agent (Gemini)")
st.markdown("""
    <div class='welcome-card'>
        <h3>Welcome to your personalized audio tour guide!</h3>
        <p>I'll help you explore any location with an engaging, natural-sounding tour tailored to your interests.</p>
    </div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📍 Where would you like to explore?")
    location = st.text_input("", placeholder="Enter a city, landmark, or location...")

    st.markdown("### 🎯 What interests you?")
    interests = st.multiselect(
        "",
        options=["History", "Architecture", "Culinary", "Culture"],
        default=["History", "Architecture"],
        help="Select the topics you'd like to learn about"
    )

with col2:
    st.markdown("### ⏱️ Tour Settings")
    duration = st.slider(
        "Tour Duration (minutes)",
        min_value=5,
        max_value=60,
        value=10,
        step=5,
        help="Choose how long you'd like your tour to be"
    )

    st.markdown("### 🎙️ Voice Settings")
    voice_style = st.selectbox(
        "Guide's Voice Style",
        options=["Friendly & Casual", "Professional & Detailed", "Enthusiastic & Energetic"],
        help="Select the personality of your tour guide"
    )

# Generate Tour
if st.button("🎧 Generate Tour", type="primary"):
    if not os.getenv("GEMINI_API_KEY"):
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not location:
        st.error("Please enter a location.")
    elif not interests:
        st.error("Please select at least one interest.")
    else:
        with st.spinner(f"Creating your personalized tour of {location}..."):
            # Use Gemini for text generation
            model = genai.GenerativeModel("gemini-1.5-flash")
            prompt = f"""
            You are a friendly tour guide.
            Location: {location}
            Interests: {', '.join(interests)}
            Duration: {duration} minutes
            Voice Style: {voice_style}

            Please create a personalized tour narration.
            """
            response = model.generate_content(prompt)
            final_tour = response.text

            with st.expander("📝 Tour Content", expanded=True):
                st.markdown(final_tour)

            with st.spinner("🎙️ Generating audio tour..."):
                progress_bar = st.progress(0)
                tour_audio = tts(final_tour)
                progress_bar.progress(100)

            st.markdown("### 🎧 Listen to Your Tour")
            st.audio(tour_audio, format="audio/mp3")

            with open(tour_audio, "rb") as file:
                st.download_button(
                    label="📥 Download Audio Tour",
                    data=file,
                    file_name=f"{location.lower().replace(' ', '_')}_tour.mp3",
                    mime="audio/mp3"
                )
