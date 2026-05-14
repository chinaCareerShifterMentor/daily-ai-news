from datetime import datetime

from .base import NewsSource, Article, fetch_rss


class MITTechReviewSource(NewsSource):
    name = "MIT Tech Review"

    def __init__(self, settings):
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_MIT_TECH_REVIEW

    def fetch(self) -> list[Article]:
        feed = fetch_rss(
            "https://www.technologyreview.com/topic/artificial-intelligence/feed/"
        )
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
                source_name="MIT Tech Review",
                source_priority=1,
            ))

        articles.sort(key=lambda a: a.published, reverse=True)
        return articles[:self.settings.MAX_PER_SOURCE]
