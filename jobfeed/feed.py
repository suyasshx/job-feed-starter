"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

# Found from this file, so load() works from any folder (tests, server, Vercel).
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def _norm(text):
    """Lowercase and squeeze spaces: ' DATA  Analyst' -> 'data analyst'."""
    return " ".join(text.split()).lower()

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city).

    Ignores case, extra spaces and city aliases. The first listing is kept.
    """
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs):
    """Drop repeated posts and normalize cities (the input dicts are not changed)."""
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    # Filter first, then dedupe. Deduping first let a "5+ years" post hide a
    # fresher post with the same company + title + city.
    return _clean([j for j in jobs if is_fresher(j)])

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Cleaned posts filtered by city and title text, newest first.

    city: compared after normalize_city, so "bangalore" finds Bengaluru posts.
    role_contains: text in the job title, ignoring case ("analyst").
    fresher_only: False searches every post (still deduped and cleaned).
    """
    results = fresher_feed(jobs) if fresher_only else _clean(jobs)
    if city and city.strip():
        wanted = normalize_city(city)
        results = [j for j in results if j["city"] == wanted]
    if role_contains and role_contains.strip():
        text = _norm(role_contains)
        results = [j for j in results if text in _norm(j["title"])]
    return sorted(results, key=lambda j: j.get("posted_on", ""), reverse=True)
