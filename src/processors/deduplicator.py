import re
from difflib import SequenceMatcher

from ..sources.base import Article


def _normalize(title: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", title.lower()).strip()


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def deduplicate(articles: list[Article], threshold: float = 0.65) -> list[Article]:
    """Remove near-duplicates keeping the highest-relevance version."""
    seen: list[str] = []
    result = []
    sorted_arts = sorted(articles, key=lambda a: a.relevance_score, reverse=True)
    for article in sorted_arts:
        norm = _normalize(article.title)
        if any(_similarity(norm, seen_title) > threshold for seen_title in seen):
            continue
        seen.append(norm)
        result.append(article)
    return result
