from dataclasses import dataclass, field
from datetime import datetime
from abc import ABC, abstractmethod

import requests
import feedparser


@dataclass
class Article:
    title: str
    url: str
    summary: str
    published: datetime
    source_name: str
    source_priority: int
    keywords: list[str] = field(default_factory=list)
    relevance_score: float = 0.0


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def fetch_rss(url: str, timeout: int = 15) -> feedparser.FeedParserDict:
    """Fetch RSS via requests first to avoid feedparser SSL issues."""
    resp = requests.get(url, timeout=timeout, headers=HEADERS)
    resp.raise_for_status()
    return feedparser.parse(resp.text)


class NewsSource(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @property
    def enabled(self) -> bool:
        return True

    @abstractmethod
    def fetch(self) -> list[Article]:
        ...
