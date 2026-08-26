# 📝 AI Text Summarizer

A web app that condenses long articles into concise summaries using Google's Gemini LLM. Supports both pasted text and direct article URLs.

🔗 **Live app:** [njhxuzw6fzarq5rzzupcam.streamlit.app](https://njhxuzw6fzarq5rzzupcam.streamlit.app)

## Features
- Summarize pasted text or auto-extract and summarize from an article URL
- Adjustable summary length (short / medium / long)
- Built with prompt engineering to preserve key facts, names, and numbers

## Tech Stack
- Python
- Streamlit (UI)
- Google Gemini API (`gemini-2.5-flash`)
- newspaper3k (article extraction)

## Run Locally
```bash
git clone https://github.com/moniesh95/text-summarizer.git
cd text-summarizer
pip install -r requirements.txt
# Add your GOOGLE_API_KEY to a .env file
streamlit run app.py
```

## What I Learned
Building this project involved integrating an LLM API into a real application, handling prompt design for consistent output length, and deploying a Python app to production with secure secret management.
