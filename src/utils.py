import re
from typing import List

_ws = re.compile(r"\s+")

def clean_text(s: str) -> str:
    s = (s or "").strip()
    s = _ws.sub(" ", s)
    return s

def chunk_text(text: str, chunk_chars: int = 2500) -> List[str]:
    text = clean_text(text)
    if len(text) <= chunk_chars:
        return [text]
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_chars)
        # try to end on a sentence boundary if possible
        cut = text.rfind(". ", start, end)
        if cut == -1 or cut <= start:
            cut = end
        else:
            cut += 1  # include the period
        chunks.append(text[start:cut].strip())
        start = cut
    return [c for c in chunks if c]
