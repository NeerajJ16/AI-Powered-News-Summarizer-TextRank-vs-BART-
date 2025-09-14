import argparse
from src.config import SETTINGS
from src.fetch import fetch_rss_items, fetch_article_text
from src.extractive import textrank_summary
from src.generative import bart_summary
from src.utils import clean_text

def summarize_text(text: str) -> dict:
    text = clean_text(text)
    if not text or len(text) < SETTINGS.min_article_chars:
        return {"error":"Article too short to summarize"}
    ext = textrank_summary(text, sentences=SETTINGS.extractive_sentences)
    gen = bart_summary(text, max_tokens=SETTINGS.max_gen_summary_tokens, chunk_chars=SETTINGS.chunk_chars)
    return {"extractive": ext, "generative": gen}

def main():
    ap = argparse.ArgumentParser(description="AI-Powered News Summarizer")
    ap.add_argument("--url", type=str, help="Article URL to summarize")
    ap.add_argument("--from-feeds", action="store_true", help="Summarize latest articles from default feeds")
    ap.add_argument("--limit", type=int, default=1, help="How many items per feed")
    args = ap.parse_args()

    if args.url:
        text = fetch_article_text(args.url)
        if not text:
            print("Could not fetch article text.")
            return
        out = summarize_text(text)
        print("\\n[Extractive]\\n", out.get("extractive",""))
        print("\\n[Generative]\\n", out.get("generative",""))
        return

    if args.from_feeds:
        items = fetch_rss_items(SETTINGS.feeds, limit=args.limit)
        for it in items:
            print(f"\n=== {it['title']} ===\n{it['link']}")
            text = fetch_article_text(it["link"])
            if not text:
                print("Could not fetch article text.")
                continue
            out = summarize_text(text)
            if "error" in out:
                print(out["error"]); continue
            print("\n[Extractive]\n", out["extractive"])
            print("\n[Generative]\n", out["generative"])
        return

    ap.print_help()

if __name__ == "__main__":
    main()
