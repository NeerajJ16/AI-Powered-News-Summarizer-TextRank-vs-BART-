from typing import List
from transformers import pipeline
from .utils import chunk_text, clean_text

# Lazy-load to speed cold imports in CLI
_summarizer = None

def _get_summarizer():
    global _summarizer
    if _summarizer is None:
        _summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return _summarizer

def bart_summary(text: str, max_tokens: int = 220, chunk_chars: int = 2500) -> str:
    text = clean_text(text)
    chunks: List[str] = chunk_text(text, chunk_chars=chunk_chars)
    summarizer = _get_summarizer()
    outputs = []
    for ch in chunks:
        # BART expects max_length in tokens; keep a safe window
        out = summarizer(ch, max_length=max_tokens, min_length=max(60, max_tokens//3), do_sample=False)[0]["summary_text"]
        outputs.append(out.strip())
    # Optionally re-summarize the concatenation if it's long
    combined = " ".join(outputs)
    if len(combined) > 3000:
        combined = summarizer(combined, max_length=max_tokens, min_length=max(60, max_tokens//3), do_sample=False)[0]["summary_text"]
    return combined.strip()
