import os
import streamlit as st
import google.generativeai as genai
from newspaper import Article
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-3.6-flash")

def summarize_text(text, length="medium"):
    length_map = {
        "short": "in 2-3 sentences",
        "medium": "in 4-6 sentences",
        "long": "in 8-10 sentences"
    }
    prompt = f"Summarize the following article {length_map[length]}, keeping key facts, names, and numbers accurate:\n\n{text}"
    response = model.generate_content(prompt)
    return response.text

def extract_article_from_url(url):
    article = Article(url)
    article.download()
    article.parse()
    return article.title, article.text

# ---------- Streamlit UI ----------
st.set_page_config(page_title="AI Text Summarizer", page_icon="📝")
st.title("📝 AI Text Summarizer")
st.write("Paste an article's text or a URL, and get a concise summary powered by Gemini.")

input_mode = st.radio("Input type:", ["Paste text", "Paste URL"])

article_text = ""
if input_mode == "Paste text":
    article_text = st.text_area("Paste your article text here:", height=250)
else:
    url = st.text_input("Paste article URL:")
    if url:
        try:
            title, article_text = extract_article_from_url(url)
            st.subheader(title)
            with st.expander("View extracted article text"):
                st.write(article_text)
        except Exception as e:
            st.error(f"Couldn't extract article: {e}")

length = st.select_slider("Summary length:", options=["short", "medium", "long"], value="medium")

if st.button("Summarize"):
    if not article_text.strip():
        st.warning("Please paste some text or a valid URL first.")
    else:
        with st.spinner("Summarizing..."):
            try:
                summary = summarize_text(article_text, length)
                st.subheader("Summary")
                st.write(summary)
            except Exception as e:
                st.error(f"Error: {e}")