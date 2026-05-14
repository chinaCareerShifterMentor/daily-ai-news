from datetime import datetime
import re

from .base import NewsSource, Article, fetch_rss


class ArxivSource(NewsSource):
    name = "ArXiv"

    def __init__(self, settings):
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_ARXIV

    def fetch(self) -> list[Article]:
        feed = fetch_rss("https://rss.arxiv.org/rss/cs.AI")
        articles = []
        for entry in feed.entries:
            ann_type = entry.get("arxiv_announce_type", "")
            if ann_type != "new":
                continue

            summary = entry.summary
            abstract = summary
            if "Abstract:" in summary:
                abstract = summary.split("Abstract:", 1)[-1].strip()

            title = entry.title
            if title.startswith(":"):
                title = title[1:].strip()

            pub_date = datetime.now()
            if hasattr(entry, "published") and entry.published:
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                except Exception:
                    pass

            articles.append(Article(
                title=title,
                url=entry.link,
                summary=abstract[:300],
                published=pub_date,
                source_name="ArXiv",
                source_priority=2,
            ))

        articles.sort(key=lambda a: a.published, reverse=True)
        return articles[:self.settings.MAX_ARXIV_PAPERS]
