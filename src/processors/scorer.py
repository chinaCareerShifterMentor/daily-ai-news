from ..sources.base import Article


def score(articles: list[Article]) -> list[Article]:
    """Assign relevance scores to articles without one."""
    for article in articles:
        if article.relevance_score == 0.0:
            article.relevance_score = 1.0
    return articles
