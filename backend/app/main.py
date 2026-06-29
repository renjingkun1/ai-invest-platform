from fastapi import FastAPI

app = FastAPI(
    title="AI Investment Research Platform",
    version="0.1.0"
)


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


MOCK_NEWS = [
    {
        "title": "NVIDIA Surges on Strong AI Chip Demand",
        "summary": "NVIDIA shares rose after reporting record data center revenue driven by enterprise AI adoption.",
        "source": "Reuters",
        "sentiment": "positive",
        "impact": "high",
    },
    {
        "title": "OpenAI Raises $6.6B in Latest Funding Round",
        "summary": "OpenAI closed a major funding round, valuing the company above $150B as AI competition intensifies.",
        "source": "Bloomberg",
        "sentiment": "positive",
        "impact": "high",
    },
    {
        "title": "EU Proposes New AI Regulation Framework",
        "summary": "European regulators outlined stricter compliance rules for foundation model providers operating in the bloc.",
        "source": "Financial Times",
        "sentiment": "neutral",
        "impact": "medium",
    },
    {
        "title": "Microsoft Expands Copilot Integration Across Office Suite",
        "summary": "Microsoft announced deeper AI assistant features across Word, Excel, and Teams to boost productivity tools.",
        "source": "TechCrunch",
        "sentiment": "positive",
        "impact": "medium",
    },
    {
        "title": "AI Startup Layoffs Signal Sector Consolidation",
        "summary": "Several mid-stage AI startups cut staff amid tighter venture funding and rising compute costs.",
        "source": "The Information",
        "sentiment": "negative",
        "impact": "low",
    },
]


@app.get("/news")
def get_news():
    return MOCK_NEWS
