# app/app.py

import sys
import os

# Add project root to Python path so imports from src work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from src.summarize import summarize_text
from src.retrieve import retrieve_image

# Streamlit app
st.set_page_config(page_title="CrossModal NewsVision", layout="wide")
st.title("📰 CrossModal NewsVision")

# Input text
text_input = st.text_area("Enter text to summarize:")

if st.button("Summarize"):
    if text_input.strip() != "":
        summary = summarize_text(text_input)
        st.subheader("Summary:")
        st.write(summary)
    else:
        st.warning("Please enter some text!")

# Example image retrieval
query = st.text_input("Enter query for image retrieval:")
image_folder = st.text_input("Enter folder path with images:")

if st.button("Retrieve Image"):
    if query.strip() != "" and os.path.exists(image_folder):
        image_path = retrieve_image(query, image_folder)
        if image_path:
            st.image(image_path, caption="Retrieved Image")
        else:
            st.warning("No matching image found.")
    else:
        st.warning("Please enter query and valid image folder path.")
