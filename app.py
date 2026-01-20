import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

st.set_page_config(page_title="Career Guidance Chatbot", layout="centered")

st.title("💼 Career Guidance Chatbot")
st.write("Get AI-powered guidance on careers, skills, and learning paths.")

# Load optional career data
career_data = ""
skills_data = ""

if os.path.exists("sample_data/career_paths.txt"):
    with open("sample_data/career_paths.txt", "r", encoding="utf-8") as f:
        career_data = f.read()

if os.path.exists("sample_data/skills_list.txt"):
    with open("sample_data/skills_list.txt", "r", encoding="utf-8") as f:
        skills_data = f.read()

user_question = st.text_area("Ask your career-related question:")

if st.button("Get Guidance"):
    if user_question:
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        system_prompt = f"""
You are a professional career guidance counselor for students.
Use the following reference information if useful:

Career Paths:
{career_data}

Skills Information:
{skills_data}
"""

        payload = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question}
            ]
        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload
        )

        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            st.success(answer)
        else:
            st.error("Failed to get response from OpenRouter API.")
    else:
        st.warning("Please enter a question.")
