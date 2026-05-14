from datetime import datetime

from .base import NewsSource, Article, fetch_rss

VIDEO_KEYWORDS = {
    "video generation", "text-to-video", "t2v", "video diffusion",
    "sora", "runway", "veo", "kling", "pika",
    "video synthesis", "video editing", "video understanding",
    "video model", "video transformer", "video token",
    "video representation", "video prediction", "video segmentation",
    "temporal modeling", "3d video", "neural rendering",
    "latent video", "video generation", "video inpainting",
    "video object", "video tracking", "video caption",
    "video summarization", "video question answering",
    "action recognition", "motion generation", "human motion",
    "image animation", "novel view synthesis", "nerf",
    "4d reconstruction", "dynamic scene", "video diffusion model",
    "video foundation model", "video generation model",
    "video-to-video", "video enhancement", "video super resolution",
    "video frame interpolation", "video compression",
}


class ArxivCVSource(NewsSource):
    name = "ArXiv CV"

    def __init__(self, settings):
        self.settings = settings

    @property
    def enabled(self) -> bool:
        return self.settings.ENABLE_ARXIV_CV

    def fetch(self) -> list[Article]:
        feed = fetch_rss("https://rss.arxiv.org/rss/cs.CV")
        articles = []
        for entry in feed.entries:
            ann_type = entry.get("arxiv_announce_type", "")
            if ann_type != "new":
                continue

            text = f"{entry.title} {entry.summary}".lower()

            matches = [kw for kw in VIDEO_KEYWORDS if kw in text]
            if not matches:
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

            score = min(len(matches) * 0.15, 1.0)

            articles.append(Article(
                title=title,
                url=entry.link,
                summary=abstract[:300],
                published=pub_date,
                source_name="ArXiv CV",
                source_priority=2,
                keywords=matches,
                relevance_score=score,
            ))

        articles.sort(key=lambda a: a.relevance_score, reverse=True)
        return articles[:self.settings.MAX_VIDEO_PAPERS]
