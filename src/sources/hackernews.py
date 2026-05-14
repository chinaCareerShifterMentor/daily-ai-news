from datetime import datetime

from .base import NewsSource, Article, fetch_rss


AI_KEYWORDS = {
    "ai", "artificial intelligence", "machine learning", "deep learning",
    "neural network", "gpt", "llm", "large language model", "transformer",
    "diffusion", "chatgpt", "claude", "gemini", "openai", "anthropic",
    "deepseek", "qwen", "llama", "mistral", "rag", "agents",
    "computer vision", "nlp", "natural language", "fine tuning",
    "fine-tuning", "embedding", "token", "multimodal", "gen ai",
    "generative", "copilot", "reasoning model", "foundation model",
    "sora", "whisper", "dall-e", "stable diffusion",
}


class HackerNewsSource(NewsSource):
    name = "Hacker News"

    def __init__(self, settings):
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_HACKERNEWS

    def fetch(self) -> list[Article]:
        feed = fetch_rss("https://hnrss.org/frontpage")
        articles = []
        for entry in feed.entries:
            text = f"{entry.title} {entry.get('summary', '')}".lower()
            matches = [kw for kw in AI_KEYWORDS if kw in text]
            score = min(len(matches) * 0.25, 1.0)
            if score < 0.25:
                continue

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
                source_name="Hacker News",
                source_priority=3,
                keywords=matches,
                relevance_score=score,
            ))

        articles.sort(key=lambda a: a.relevance_score, reverse=True)
        return articles[:self.settings.MAX_PER_SOURCE]
