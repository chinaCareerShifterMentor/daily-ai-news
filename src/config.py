import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    SERVERCHAN_SENDKEY: str = os.getenv("SERVERCHAN_SENDKEY", "")
    WECOM_WEBHOOK_URL: str = os.getenv("WECOM_WEBHOOK_URL", "")

    ENABLE_ARXIV: bool = os.getenv("ENABLE_ARXIV", "true").lower() == "true"
    ENABLE_HACKERNEWS: bool = os.getenv("ENABLE_HACKERNEWS", "true").lower() == "true"
    ENABLE_TECHCRUNCH: bool = os.getenv("ENABLE_TECHCRUNCH", "true").lower() == "true"
    ENABLE_MIT_TECH_REVIEW: bool = os.getenv("ENABLE_MIT_TECH_REVIEW", "true").lower() == "true"
    ENABLE_VENTUREBEAT: bool = os.getenv("ENABLE_VENTUREBEAT", "true").lower() == "true"
    ENABLE_WIRED: bool = os.getenv("ENABLE_WIRED", "true").lower() == "true"
    ENABLE_ARXIV_CV: bool = os.getenv("ENABLE_ARXIV_CV", "true").lower() == "true"
    ENABLE_RSSHUB: bool = os.getenv("ENABLE_RSSHUB", "true").lower() == "true"
    RSSHUB_INSTANCE: str = os.getenv("RSSHUB_INSTANCE", "https://rsshub.rssforever.com")

    MAX_PER_SOURCE: int = int(os.getenv("MAX_PER_SOURCE", "5"))
    MAX_ARXIV_PAPERS: int = int(os.getenv("MAX_ARXIV_PAPERS", "8"))
    MAX_VIDEO_PAPERS: int = int(os.getenv("MAX_VIDEO_PAPERS", "5"))
    MAX_TOTAL: int = int(os.getenv("MAX_TOTAL", "20"))

    ARCHIVE_ENABLED: bool = os.getenv("ARCHIVE_ENABLED", "true").lower() == "true"
