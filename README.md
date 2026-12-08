# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed,
`search()` filters it, and `app.py` serves it over HTTP. Backend track. What broke and what changed: [NOTES.md](NOTES.md).

## Run it (Python 3.10+)

```bash
pip install -r requirements.txt pytest httpx
pytest -q                    # 20 tests; tests/test_feed.py is unchanged
uvicorn app:app --reload     # then open http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

## API

`GET /jobs` returns a JSON list of posts, newest first. Interactive docs at `/docs`.

| Param | Meaning |
|---|---|
| `city` | Any case; old names work (`bangalore` → Bengaluru, `gurgaon` → Gurugram) |
| `q` | Text in the job title, any case (`analyst`) |
| `fresher_only` | `true` by default; `false` searches every post |

In Python: `search(load(), city="Pune", role_contains="analyst")`.
