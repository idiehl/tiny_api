#!/usr/bin/env python3
"""
Tiny Text API – a small FastAPI service that exposes some text utilities.

Endpoints:
- GET  /health      → simple health check
- POST /slugify     → turn text into a URL-friendly slug
- POST /stats       → basic text statistics
- POST /keywords    → simple keyword frequency (with stopword filtering)

Run with:
    python tinyapi.py
or:
    uvicorn tinyapi:app --reload
"""

from typing import Dict, List, Tuple
import re

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn


app = FastAPI(
    title="Tiny Text API",
    description="Small FastAPI service providing text utilities for strings.",
    version="0.1.0",
)


# ---------------------------
# Models
# ---------------------------

class TextPayload(BaseModel):
    text: str


class SlugResponse(BaseModel):
    slug: str


class StatsResponse(BaseModel):
    text: str
    word_count: int
    char_count: int
    line_count: int
    avg_word_length: float


class KeywordsResponse(BaseModel):
    keywords: Dict[str, int]


# ---------------------------
# Helpers
# ---------------------------

STOPWORDS: set = {
    "the", "a", "an", "and", "or", "but", "if", "in", "on", "for", "of", "to",
    "is", "are", "was", "were", "be", "being", "been", "with", "at", "by",
    "this", "that", "it", "as", "from", "about", "into", "over", "after",
    "up", "down", "out", "so", "than", "too", "very",
}


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip("-")
    return text or "n-a"


def compute_stats(text: str) -> Tuple[int, int, int, float]:
    """Return (word_count, char_count, line_count, avg_word_length)."""
    char_count = len(text)
    lines = text.splitlines() or [""]
    line_count = len(lines)

    words = re.findall(r"\b\w+\b", text)
    word_count = len(words)
    avg_word_length = (
        round(sum(len(w) for w in words) / word_count, 2) if word_count else 0.0
    )
    return word_count, char_count, line_count, avg_word_length


def extract_keywords(text: str, limit: int = 10) -> Dict[str, int]:
    """Return top keywords with frequency, excluding simple stopwords."""
    words = re.findall(r"\b\w+\b", text.lower())
    freq: Dict[str, int] = {}
    for w in words:
        if w in STOPWORDS:
            continue
        freq[w] = freq.get(w, 0) + 1

    # sort by frequency desc, then alphabetically
    sorted_items: List[Tuple[str, int]] = sorted(
        freq.items(), key=lambda x: (-x[1], x[0])
    )
    top_items = sorted_items[:limit]
    return {word: count for word, count in top_items}


# ---------------------------
# Routes
# ---------------------------

@app.get("/health")
def health():
    """Simple health check."""
    return {"status": "ok"}


@app.post("/slugify", response_model=SlugResponse)
def slugify_endpoint(payload: TextPayload):
    """Convert a string into a URL-friendly slug."""
    return {"slug": slugify(payload.text)}


@app.post("/stats", response_model=StatsResponse)
def stats_endpoint(payload: TextPayload):
    """Return basic text statistics."""
    word_count, char_count, line_count, avg_word_length = compute_stats(payload.text)
    return {
        "text": payload.text,
        "word_count": word_count,
        "char_count": char_count,
        "line_count": line_count,
        "avg_word_length": avg_word_length,
    }


@app.post("/keywords", response_model=KeywordsResponse)
def keywords_endpoint(payload: TextPayload, limit: int = 10):
    """
    Extract simple keywords with frequency.

    Query param:
    - limit: max number of keywords to return (default 10)
    """
    keywords = extract_keywords(payload.text, limit=limit)
    return {"keywords": keywords}


# ---------------------------
# Entrypoint
# ---------------------------

if __name__ == "__main__":
    # Run with: python tinyapi.py
    uvicorn.run("tinyapi:app", host="127.0.0.1", port=8000, reload=True)
