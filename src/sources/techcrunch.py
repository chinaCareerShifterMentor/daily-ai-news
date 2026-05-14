from datetime import datetime

from .base import NewsSource, Article, fetch_rss


class TechCrunchSource(NewsSource):
    name = "TechCrunch"

    def __init__(self, settings):
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_TECHCRUNCH

    def fetch(self) -> list[Article]:
        feed = fetch_rss("https://techcrunch.com/category/artificial-intelligence/feed/")
        articles = []
        for entry in feed.entries:
            pub_date = datetime.now()
            if hasattr(entry, "published") and entry.published:
                try:
                    pub_date = datetime(*entry.published_parsed[:6])
                except Exception:
                    pass

            articles.append(Article(
                title=entry.title,
                url=entry.link,
                summary=entry.get("summary", "")[:300] or "",
                published=pub_date,
                source_name="TechCrunch",
                source_priority=1,
            ))

        articles.sort(key=lambda a: a.published, reverse=True)
        return articles[:self.settings.MAX_PER_SOURCE]
