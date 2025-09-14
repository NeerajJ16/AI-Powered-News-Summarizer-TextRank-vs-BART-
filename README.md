# AI-Powered News Summarizer

A clean, resume-ready project that fetches the latest articles from RSS feeds, extracts the main content, and produces:

- **Extractive summaries** using TextRank (via `sumy`)
- **Generative summaries** using the open-source `facebook/bart-large-cnn` model (no paid API required)
- **Streamlit UI** for side-by-side comparison

https://user-images.githubusercontent.com/ (add a short screen-recording GIF of the app if you like)

## Features
- 🔎 Fetches articles from RSS feeds (BBC, Reuters, etc.)
- 🧹 Auto-extracts readable text from messy HTML (Readability + BS4)
- ✂️ Extractive TextRank summary vs. 🤖 Generative BART summary
- 📦 Simple CLI + Streamlit app
- 🧪 Deterministic by default (no external API required)

## Quickstart

```bash
git clone <your-fork-url> news-summarizer
cd news-summarizer

# (Optional) create venv
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Run the Streamlit app
```bash
streamlit run app.py
```

### CLI usage
```bash
python main.py --url "https://www.reuters.com/world/..."
# or summarize the latest from default feeds:
python main.py --from-feeds --limit 1
```

## Project Structure
```
news-summarizer/
├─ app.py                  # Streamlit UI
├─ main.py                 # CLI entry point
├─ src/
│  ├─ config.py            # Env & constants
│  ├─ fetch.py             # RSS + article fetching & parsing
│  ├─ extractive.py        # TextRank summary
│  ├─ generative.py        # BART summary + chunking
│  ├─ utils.py             # Helpers (cleaning, splitting, etc.)
├─ requirements.txt
├─ .gitignore
├─ .env.example
└─ LICENSE
```

## Notes
- The generative model `facebook/bart-large-cnn` runs locally via `transformers`. First run will download weights (cached).
- If you prefer an API (e.g., OpenAI), swap the logic in `src/generative.py` and export `OPENAI_API_KEY`.
- This project is built to be pasted into GitHub and linked on your resume.

## Attribution
- BART: Lewis et al., 2019; HuggingFace `transformers`
- TextRank: Mihalcea & Tarau, 2004 (via `sumy` implementation)
- Readability: Mozilla Readability port (`readability-lxml`)
```
