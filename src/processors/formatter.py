from datetime import datetime

from ..sources.base import Article

MAX_BODY_LENGTH = 60000  # Server酱 64KB limit, leave room

CHINESE_SOURCES = {"机器之心", "量子位"}
VIDEO_SOURCE = "ArXiv CV"
ARXIV_SOURCE = "ArXiv"


def format_digest(
    articles: list[Article],
    date: datetime | None = None,
    title_translations: dict[str, str] | None = None,
    summary_translations: dict[str, str] | None = None,
) -> str:
    if date is None:
        date = datetime.now()
    date_str = date.strftime("%Y-%m-%d")
    title_translations = title_translations or {}
    summary_translations = summary_translations or {}

    lines = [f"## AI 早报 | {date_str}\n---\n"]

    news = [a for a in articles if a.source_name not in (ARXIV_SOURCE, VIDEO_SOURCE) and a.source_name not in CHINESE_SOURCES]
    video_papers = [a for a in articles if a.source_name == VIDEO_SOURCE]
    arxiv_papers = [a for a in articles if a.source_name == ARXIV_SOURCE]
    chinese = [a for a in articles if a.source_name in CHINESE_SOURCES]

    if news:
        lines.append("### 📰 要闻")
        for i, a in enumerate(news, 1):
            lines.append(f"{i}. [{a.title}]({a.url})")
            cn_title = title_translations.get(a.title)
            if cn_title:
                lines.append(f"   🇨🇳 {cn_title}")
            cn_summary = summary_translations.get(a.title)
            if cn_summary:
                lines.append(f"   {cn_summary[:500]}")
            else:
                summary = a.summary.replace("\n", " ").strip()
                if summary:
                    lines.append(f"   {summary[:500]}")
            lines.append(f"   *({a.source_name})*")
        lines.append("")

    if video_papers:
        lines.append("### 🎬 AI 视频")
        for i, a in enumerate(video_papers, 1):
            lines.append(f"{i}. [{a.title}]({a.url})")
            cn_title = title_translations.get(a.title)
            if cn_title:
                lines.append(f"   🇨🇳 {cn_title}")
            cn_summary = summary_translations.get(a.title)
            if cn_summary:
                lines.append(f"   {cn_summary[:500]}")
            else:
                summary = a.summary.replace("\n", " ").strip()
                if summary:
                    lines.append(f"   {summary[:500]}")
            lines.append("")
        lines.append("")

    if arxiv_papers:
        lines.append("### 📄 最新论文")
        for i, a in enumerate(arxiv_papers, 1):
            lines.append(f"{i}. [{a.title}]({a.url})")
            cn_title = title_translations.get(a.title)
            if cn_title:
                lines.append(f"   🇨🇳 {cn_title}")
            cn_summary = summary_translations.get(a.title)
            if cn_summary:
                lines.append(f"   {cn_summary[:500]}")
            else:
                summary = a.summary.replace("\n", " ").strip()
                if summary:
                    lines.append(f"   {summary[:500]}")
            lines.append("")
        lines.append("")

    if chinese:
        lines.append("### 🇨🇳 中文资讯")
        for i, a in enumerate(chinese, 1):
            lines.append(f"{i}. [{a.title}]({a.url})")
            summary = a.summary.replace("\n", " ").strip()
            if summary:
                lines.append(f"   {summary[:500]}")
            lines.append(f"   *({a.source_name})*")
        lines.append("")

    lines.append("---")
    lines.append(f"🤖 Daily AI News · {date_str}")

    body = "\n".join(lines)
    if len(body) > MAX_BODY_LENGTH:
        body = body[:MAX_BODY_LENGTH] + "\n\n...(truncated)"

    return body
