import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = st.secrets.get(
    "GEMINI_API_KEY",
    os.getenv("GEMINI_API_KEY")
)

YOUTUBE_API_KEY = st.secrets.get(
    "YOUTUBE_API_KEY",
    os.getenv("YOUTUBE_API_KEY")
)