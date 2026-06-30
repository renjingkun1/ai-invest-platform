from fastapi import FastAPI

from app.routers.news import router as news_router

app = FastAPI(
    title="AI Investment Research Platform",
    version="0.1.0"
)

app.include_router(news_router)


@app.get("/")
def root():
    return {
        "status": "running",
        "project": "AI Investment Research Platform"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
