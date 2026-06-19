import streamlit as st
import google.generativeai as genai

# API Key
genai.configure(api_key="AQ.Ab8RN6JhlsQJGunYGhGUwORC91xSL6_dVjoAtfOF8VzC1WEoIw")

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("📚 AI Study Buddy")
st.sidebar.title("AI Study Buddy")
st.sidebar.write("Learning Made Easy")

# -------------------------
# Topic Explanation
# -------------------------
st.header("1. Explain a Topic")

topic = st.text_input("Enter a Topic")

if st.button("Explain Topic"):
    if topic:
        prompt = f"""
        Explain {topic} in very simple language for a student.

        Give:
        1. Easy Explanation
        2. Real Life Example
        """

        response = model.generate_content(prompt)
        st.write(response.text)

# -------------------------
# Notes Summarizer
# -------------------------
st.header("2. Notes Summarizer")

notes = st.text_area("Paste Your Notes Here")

if st.button("Summarize Notes"):
    if notes:
        prompt = f"""
        Summarize these notes in simple language:

        {notes}
        """

        response = model.generate_content(prompt)
        st.write(response.text)

# -------------------------
# Quiz Generator
# -------------------------
st.header("3. Quiz Generator")

quiz_topic = st.text_input("Enter Topic for Quiz")

if st.button("Generate Quiz"):
    if quiz_topic:
        prompt = f"""
        Create 5 MCQ questions on {quiz_topic}.

        Provide:
        Question
        4 Options
        Correct Answer
        """

        response = model.generate_content(prompt)
        st.write(response.text)
        # -------------------------
# Flashcard Generator
# -------------------------

st.header("4. Flashcard Generator")

flashcard_topic = st.text_input("Enter Topic for Flashcards")

if st.button("Generate Flashcards"):

    if flashcard_topic:

        prompt = f"""
        Create 5 flashcards for {flashcard_topic}.

        Format:
        Q: Question
        A: Answer

        Keep answers short and easy.
        """

        response = model.generate_content(prompt)

        st.write(response.text)