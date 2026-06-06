import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("API_KEY")

# Create client
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# App title
st.title("📚 AI Study Buddy")

# Topic input
topic = st.text_input(
    "Enter a topic:",
    placeholder="Machine Learning"
)

# Select feature
option = st.selectbox(
    "Choose Action",
    [
        "Explain Topic",
        "Generate Quiz",
        "Create Flashcards"
    ]
)

# Button
if st.button("Generate"):

    if topic == "":
        st.warning("Please enter a topic")
    else:

        if option == "Explain Topic":

            prompt = f"""
            Explain {topic}
            in simple language for beginners.
            Give examples.
            """

        elif option == "Generate Quiz":

            prompt = f"""
            Create 5 MCQ questions
            on {topic}.
            Give answers at the end.
            """

        else:

            prompt = f"""
            Create 5 flashcards on {topic}.

            Format:
            Question:
            Answer:
            """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        result = response.choices[0].message.content

        st.write(result)