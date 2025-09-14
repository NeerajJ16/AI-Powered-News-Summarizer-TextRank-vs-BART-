from dataclasses import dataclass, field
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

DEFAULT_FEEDS = [
    "http://feeds.bbci.co.uk/news/rss.xml",
    "https://feeds.reuters.com/reuters/topNews"
]

@dataclass
class Settings:
    feeds: List[str] = field(default_factory=lambda: DEFAULT_FEEDS)
    min_article_chars: int = 600
    max_gen_summary_tokens: int = 220   # for BART
    extractive_sentences: int = 5
    chunk_chars: int = 2500             # split long texts for generation

SETTINGS = Settings()
