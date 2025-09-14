import streamlit as st
from src.config import SETTINGS
from src.fetch import fetch_rss_items, fetch_article_text
from src.extractive import textrank_summary
from src.generative import bart_summary
from src.utils import clean_text

st.set_page_config(page_title="AI-Powered News Summarizer", layout="wide")

st.title("📰 AI-Powered News Summarizer")
st.caption("Compare extractive TextRank vs. generative BART summaries, side by side.")

tab1, tab2 = st.tabs(["Summarize a URL", "Browse Feeds"])

with tab1:
    url = st.text_input("Paste article URL")
    go = st.button("Summarize")
    if go and url:
        with st.spinner("Fetching & summarizing..."):
            text = fetch_article_text(url)
            if not text or len(text) < SETTINGS.min_article_chars:
                st.error("Could not extract enough article text. Try another URL.")
            else:
                ext = textrank_summary(text, sentences=SETTINGS.extractive_sentences)
                gen = bart_summary(text, max_tokens=SETTINGS.max_gen_summary_tokens, chunk_chars=SETTINGS.chunk_chars)

                st.subheader("Original (truncated)")
                st.write(clean_text(text)[:1500] + ("..." if len(text) > 1500 else ""))

                c1, c2 = st.columns(2)
                with c1:
                    st.subheader("🧩 Extractive (TextRank)")
                    st.write(ext)
                with c2:
                    st.subheader("🤖 Generative (BART)")
                    st.write(gen)

with tab2:
    st.write("Quickly test from default RSS feeds.")
    limit = st.slider("Items per feed", 1, 5, 1)
    if st.button("Load items"):
        items = fetch_rss_items(SETTINGS.feeds, limit=limit)
        for i, it in enumerate(items, 1):
            with st.expander(f"{i}. {it['title']}"):
                st.write(f"Link: {it['link']}  \nSource: {it['source']}  \nPublished: {it.get('published','')}")
                if st.button("Summarize this", key=f"sum_{i}"):
                    with st.spinner("Fetching & summarizing..."):
                        text = fetch_article_text(it["link"])
                        if not text or len(text) < SETTINGS.min_article_chars:
                            st.error("Could not extract enough article text for this item.")
                        else:
                            ext = textrank_summary(text, sentences=SETTINGS.extractive_sentences)
                            gen = bart_summary(text, max_tokens=SETTINGS.max_gen_summary_tokens, chunk_chars=SETTINGS.chunk_chars)

                            st.subheader("Original (truncated)")
                            st.write(clean_text(text)[:1500] + ("..." if len(text) > 1500 else ""))

                            c1, c2 = st.columns(2)
                            with c1:
                                st.subheader("🧩 Extractive (TextRank)")
                                st.write(ext)
                            with c2:
                                st.subheader("🤖 Generative (BART)")
                                st.write(gen)
