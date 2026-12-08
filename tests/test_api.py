import pytest

# Skip (instead of failing the whole run) where the API packages aren't installed.
pytest.importorskip("fastapi")
pytest.importorskip("httpx")

from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import load, search

client = TestClient(app)


def test_jobs_filters_by_city_and_q_newest_first():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    jobs = r.json()
    assert jobs
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in jobs)
    dates = [j["posted_on"] for j in jobs]
    assert dates == sorted(dates, reverse=True)


def test_jobs_returns_what_search_returns():
    assert client.get("/jobs?city=bangalore&q=DEVELOPER").json() == search(load(), city="bangalore", role_contains="DEVELOPER")


def test_fresher_only_false_returns_more_posts():
    assert len(client.get("/jobs?fresher_only=false").json()) > len(client.get("/jobs").json())


def test_unknown_city_is_an_empty_list():
    r = client.get("/jobs?city=Atlantis")
    assert r.status_code == 200 and r.json() == []
