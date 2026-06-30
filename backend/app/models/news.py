from datetime import date
from enum import Enum

from pydantic import BaseModel, HttpUrl


class Sentiment(str, Enum):
    positive = "positive"
    neutral = "neutral"
    negative = "negative"


class NewsItem(BaseModel):
    id: int
    title: str
    summary: str
    source_name: str
    source_url: HttpUrl
    published_at: date
    sentiment: Sentiment
    impact: str
    affected_companies: list[str]
