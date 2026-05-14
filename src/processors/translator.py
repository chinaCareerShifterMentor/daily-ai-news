import translators as ts


def _translate(text: str, target_lang: str = "zh") -> str:
    """Translate a single text string via Youdao. Returns empty string on failure."""
    if not text or not text.strip():
        return ""
    try:
        result = ts.translate_text(
            text,
            translator="youdao",
            from_language="en",
            to_language=target_lang,
        )
        return result.strip() if result else ""
    except Exception:
        return ""


def translate_titles(articles: list, target_lang: str = "zh") -> dict[str, str]:
    """Translate article titles to Chinese. Returns {original_title: translation}."""
    titles = [a.title for a in articles if a.title.strip()]
    if not titles:
        return {}

    translations: dict[str, str] = {}
    for title in titles:
        cn = _translate(title, target_lang)
        if cn:
            translations[title] = cn

    return translations


def translate_summaries(
    articles: list, target_lang: str = "zh"
) -> dict[str, str]:
    """Translate article summaries to Chinese. Returns {original_title: translation}."""
    result: dict[str, str] = {}
    for a in articles:
        if not a.summary.strip():
            continue
        cn = _translate(a.summary[:500], target_lang)
        if cn:
            result[a.title] = cn

    return result
