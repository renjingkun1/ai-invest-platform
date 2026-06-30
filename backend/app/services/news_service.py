from app.data.mock_news import MOCK_NEWS
from app.models.news import NewsItem


def get_news() -> list[NewsItem]:
    return MOCK_NEWS
