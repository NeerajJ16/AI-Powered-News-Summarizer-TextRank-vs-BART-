import requests
import feedparser
from bs4 import BeautifulSoup
from readability import Document
from typing import List, Dict, Optional
from .utils import clean_text

def fetch_rss_items(feed_urls: List[str], limit: int = 5) -> List[Dict]:
    items = []
    for url in feed_urls:
        parsed = feedparser.parse(url)
        for entry in parsed.entries[:limit]:
            items.append({
                "title": entry.get("title"),
                "link": entry.get("link"),
                "published": entry.get("published", ""),
                "source": url
            })
    return items

def fetch_article_text(url: str, timeout: int = 15) -> Optional[str]:
    try:
        res = requests.get(url, timeout=timeout, headers={"User-Agent":"Mozilla/5.0"})
        res.raise_for_status()
        doc = Document(res.text)
        html = doc.summary(html_partial=True)
        soup = BeautifulSoup(html, "html.parser")
        # Remove script/style
        for tag in soup(["script","style","noscript"]):
            tag.decompose()
        text = clean_text(soup.get_text(separator=" "))
        return text
    except Exception:
        return None
