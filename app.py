import streamlit as st
from PIL import Image
import google.generativeai as genai
import os
from dotenv import load_dotenv
from utils.prompts import get_prompt

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash-latest")

st.set_page_config(page_title="Skin Disease Detector", layout="centered")

st.title("🧴 Skin Disease Detector (API Based)")

st.write("Upload a skin image to detect possible disease and get advice")

file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if file:
    image = Image.open(file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Predict"):
        with st.spinner("Analyzing image..."):

            prompt = get_prompt()

            response = model.generate_content([
                prompt,
                image
            ])

            st.success("Result")

            st.write(response.text)