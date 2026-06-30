from datetime import date

from app.models.news import NewsItem


MOCK_NEWS: list[NewsItem] = [
    NewsItem(
        id=1,
        title="NVIDIA Surges on Strong AI Chip Demand",
        summary="NVIDIA shares rose after reporting record data center revenue driven by enterprise AI adoption.",
        source_name="Reuters",
        source_url="https://www.reuters.com/technology/",
        published_at=date(2026, 6, 30),
        sentiment="positive",
        impact="high",
        affected_companies=["NVIDIA", "TSMC", "Micron"],
    ),
    NewsItem(
        id=2,
        title="OpenAI Raises $6.6B in Latest Funding Round",
        summary="OpenAI closed a major funding round, valuing the company above $150B as AI competition intensifies.",
        source_name="Bloomberg",
        source_url="https://www.bloomberg.com/",
        published_at=date(2026, 6, 30),
        sentiment="positive",
        impact="high",
        affected_companies=["OpenAI", "Microsoft", "NVIDIA"],
    ),
    NewsItem(
        id=3,
        title="EU Proposes New AI Regulation Framework",
        summary="European regulators outlined stricter compliance rules for foundation model providers operating in the bloc.",
        source_name="Financial Times",
        source_url="https://www.ft.com/",
        published_at=date(2026, 6, 30),
        sentiment="neutral",
        impact="medium",
        affected_companies=["OpenAI", "Anthropic", "Google"],
    ),
    NewsItem(
        id=4,
        title="Microsoft Expands Copilot Integration Across Office Suite",
        summary="Microsoft announced deeper AI assistant features across Word, Excel, and Teams to boost productivity tools.",
        source_name="TechCrunch",
        source_url="https://techcrunch.com/",
        published_at=date(2026, 6, 30),
        sentiment="positive",
        impact="medium",
        affected_companies=["Microsoft", "OpenAI", "Adobe"],
    ),
    NewsItem(
        id=5,
        title="AI Startup Layoffs Signal Sector Consolidation",
        summary="Several mid-stage AI startups cut staff amid tighter venture funding and rising compute costs.",
        source_name="The Information",
        source_url="https://www.theinformation.com/",
        published_at=date(2026, 6, 30),
        sentiment="negative",
        impact="low",
        affected_companies=["Cohere", "Mistral", "Anthropic"],
    ),
]
