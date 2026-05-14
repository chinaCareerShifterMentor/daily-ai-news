def merge(source_articles: dict[str, list]) -> list:
    """Flatten articles from all sources into a single list."""
    result = []
    for articles in source_articles.values():
        result.extend(articles)
    return result
