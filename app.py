import streamlit as st 
import os

st.set_page_config(page_title="Personal AI Agent",page_icon="🤖")
st.title("My personal AI Agent")
st.success("Docker environment is running")
st.write("Welcome to gemini powered Personal AI Agent")

if os.getenv("GOOGLE_API_KEY"):
    st.write("Gemini API key detected")
else:
    st.warning("Gemini API key not configured")
