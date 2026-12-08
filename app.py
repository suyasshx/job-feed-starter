"""HTTP API for the fresher job feed.

Run locally:  uvicorn app:app --reload
Then open:    http://127.0.0.1:8000/jobs?city=Pune&q=analyst
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from jobfeed.feed import load, search

JOBS = load()  # read the file once at startup

app = FastAPI(title="Fresher job feed")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])


@app.get("/")
def home():
    return {"try": "/jobs?city=Pune&q=analyst", "docs": "/docs"}


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    """Job posts, newest first. Only fresher posts unless fresher_only=false."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
