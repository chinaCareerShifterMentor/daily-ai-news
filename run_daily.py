#!/usr/bin/env python
"""Daily AI News Aggregator - fetch, process, and deliver."""

import json
import os
from datetime import datetime

from src.config import Settings
from src.sources import ALL_SOURCES
from src.processors import merge, deduplicate, score, format_digest
from src.processors.translator import translate_titles, translate_summaries
from src.delivery import send_via_serverchan, send_via_wecom


def save_archive(articles, date_str, settings):
    if not settings.ARCHIVE_ENABLED:
        return
    os.makedirs("archive", exist_ok=True)
    path = f"archive/{date_str}.json"
    data = [
        {
            "title": a.title,
            "url": a.url,
            "source": a.source_name,
            "score": a.relevance_score,
        }
        for a in articles
    ]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Archive saved: {path}")


def main():
    settings = Settings()
    today = datetime.now()
    date_str = today.strftime("%Y-%m-%d")

    print(f"=== AI Daily News | {date_str} ===\n")

    all_source_articles = {}

    for source_cls in ALL_SOURCES:
        source = source_cls(settings)
        if not source.enabled:
            print(f"[SKIP] {source.name}: disabled")
            continue
        try:
            articles = source.fetch()
            all_source_articles[source.name] = articles
            print(f"[OK]   {source.name}: {len(articles)} articles")
        except Exception as e:
            print(f"[FAIL] {source.name}: {e}")

    total_fetched = sum(len(v) for v in all_source_articles.values())
    print(f"\nTotal fetched: {total_fetched}")

    if total_fetched == 0:
        print("No articles fetched from any source. Aborting.")
        return

    merged = merge(all_source_articles)
    deduped = deduplicate(merged)
    scored = score(deduped)

    scored.sort(key=lambda a: (a.source_priority, -a.relevance_score))

    # Category-aware slot allocation
    news = [a for a in scored if a.source_priority == 1 and a.source_name not in ("ArXiv", "ArXiv CV", "量子位")]
    video = [a for a in scored if a.source_name == "ArXiv CV"]
    papers = [a for a in scored if a.source_name == "ArXiv"]
    chinese = [a for a in scored if a.source_name == "量子位"]
    hn = [a for a in scored if a.source_name == "Hacker News"]

    # Guarantee minimum slots for special categories, rest split between news and papers
    guaranteed = video[:settings.MAX_VIDEO_PAPERS] + chinese[:settings.MAX_PER_SOURCE] + hn[:3]
    remaining = settings.MAX_TOTAL - len(guaranteed)
    news_slots = remaining * 3 // 5  # ~60% of remaining for news
    paper_slots = remaining - news_slots  # ~40% for papers
    truncated = (
        news[:news_slots]
        + video[:settings.MAX_VIDEO_PAPERS]
        + papers[:paper_slots]
        + chinese[:settings.MAX_PER_SOURCE]
        + hn[:3]
    )[:settings.MAX_TOTAL]
    print(f"After dedup: {len(deduped)}, final: {len(truncated)}")

    save_archive(truncated, date_str, settings)

    print("Translating to Chinese...")
    title_translations = translate_titles(truncated)
    if title_translations:
        print(f"Translated {len(title_translations)} titles")
    summary_translations = translate_summaries(truncated)
    if summary_translations:
        print(f"Translated {len(summary_translations)} summaries")

    digest = format_digest(
        truncated,
        date=today,
        title_translations=title_translations,
        summary_translations=summary_translations,
    )
    title = f"AI 早报 | {date_str}"

    # Save local copy for preview
    os.makedirs("archive", exist_ok=True)
    with open("archive/last_digest.md", "w", encoding="utf-8") as f:
        f.write(digest)

    ok = send_via_serverchan(title, digest, settings.SERVERCHAN_SENDKEY)
    if ok:
        print("Delivery: success")
        return

    if settings.WECOM_WEBHOOK_URL:
        print("Server酱 failed, trying 企业微信...")
        ok = send_via_wecom(title, digest, settings.WECOM_WEBHOOK_URL)
        if ok:
            print("Delivery: success via 企业微信")
            return

    fallback_path = "archive/last_digest.md"
    os.makedirs("archive", exist_ok=True)
    with open(fallback_path, "w", encoding="utf-8") as f:
        f.write(digest)
    print(f"Delivery failed. Digest saved to {fallback_path}")


if __name__ == "__main__":
    main()
