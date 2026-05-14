from .arxiv import ArxivSource
from .hackernews import HackerNewsSource
from .techcrunch import TechCrunchSource
from .mit_tech_review import MITTechReviewSource
from .venturebeat import VentureBeatSource
from .wired import WiredSource
from .arxiv_cv import ArxivCVSource
from .chinese_media import QbitAISource

ALL_SOURCES = [
    ArxivSource,
    HackerNewsSource,
    TechCrunchSource,
    MITTechReviewSource,
    VentureBeatSource,
    WiredSource,
    ArxivCVSource,
    QbitAISource,
]
