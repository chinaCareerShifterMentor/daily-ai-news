from datetime import datetime

from .base import NewsSource, Article, fetch_rss


class QbitAISource(NewsSource):
    name = "量子位"

    def __init__(self, settings):
        self.settings = settings
        self._last_fetch = None
        self._cached = []

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_RSSHUB

    def fetch(self) -> list[Article]:
        try:
            feed = fetch_rss("https://www.qbitai.com/feed", timeout=15)
            articles = []
            for entry in feed.entries:
                pub_date = datetime.now()
                if hasattr(entry, "published") and entry.published:
                    try:
                        pub_date = datetime(*entry.published_parsed[:6])
                    except Exception:
                        pass

                articles.append(Article(
                    title=entry.get("title", ""),
                    url=entry.get("link", ""),
                    summary=entry.get("summary", "")[:300] or "",
                    published=pub_date,
                    source_name="量子位",
                    source_priority=1,
                    relevance_score=1.0,
                ))

            if articles:
                articles.sort(key=lambda a: a.published, reverse=True)
                return articles[:self.settings.MAX_PER_SOURCE]
        except Exception as e:
            print(f"  量子位 direct fetch failed: {e}")

        return []
