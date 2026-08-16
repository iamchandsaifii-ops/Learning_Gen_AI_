from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI


# -----------------------------
# Model
# -----------------------------

model = ChatMistralAI(
    model="mistral-small-2506"
)


# -----------------------------
# Prompt
# -----------------------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an Information Extraction AI.

Your job is to analyze the provided text and extract only the most useful,
relevant, and actionable information.

Identify important information from the input and organize it into a
clear structured format.
"""
    ),
    ("human", "{text}")
])


# -----------------------------
# Streamlit UI
# -----------------------------

st.set_page_config(
    page_title="Information Extractor",
    page_icon="🔎",
    layout="centered"
)


st.title("🔎 Information Extractor")
st.write("Enter a paragraph and extract the most useful information.")


# Input
para = st.text_area(
    "Enter your paragraph",
    height=250,
    placeholder="Paste your paragraph here..."
)


# Extract button
if st.button("Extract Information"):

    if not para.strip():
        st.warning("Please enter a paragraph.")
    else:

        with st.spinner("Extracting information..."):

            final_prompt = prompt.invoke(
                {"text": para}
            )

            response = model.invoke(
                final_prompt
            )

        st.subheader("Extracted Information")

        st.write(response.content)