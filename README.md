# AI Invest Platform

FastAPI backend with a frontend and data directory.

## Project structure

```
backend/          # FastAPI application
frontend/         # Frontend application
data/             # Data files
```

## Backend setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```
