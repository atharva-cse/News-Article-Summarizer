import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

# OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Page Settings
st.set_page_config(page_title="News Article Summarizer")

st.title("📰 AI-Powered News Article Summarizer")
st.write("Paste any news article below and get a concise AI-generated summary.")

# Text Area
article = st.text_area("Paste your news article here", height=300)

# Button
if st.button("Generate Summary"):

    if article.strip():

        try:
            with st.spinner("Generating summary..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b:free",
                    messages=[
                        {
                            "role": "user",
                            "content": f"Summarize this news article in 5 bullet points:\n\n{article}"
                        }
                    ]
                )

            summary = response.choices[0].message.content

            st.subheader("📌 Summary")
            st.write(summary)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a news article.")