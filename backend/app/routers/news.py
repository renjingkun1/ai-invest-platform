from fastapi import APIRouter

from app.models.news import NewsItem
from app.services.news_service import get_news

router = APIRouter()


@router.get("/news", response_model=list[NewsItem])
def read_news():
    return get_news()
