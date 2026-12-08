# NOTES

1. **Broke:** `min_years` used the last number ("0-2 yrs" → 2, "1-3 years" → 3), so freshers were dropped. City aliases and `dedupe` were case-sensitive ("Bangalore" stayed as is; "DATA ANALYST" in "pune" looked like a new post).
2. **Also broke:** plain `pytest -q`, as the README says, couldn't import `jobfeed`; `load()` only worked when run from the repo root.
3. **Changed:** take the smallest number; look aliases up in lowercase; dedupe on company + title (any case or spacing) + normalized city, so Delhi = New Delhi; added `pytest.ini`; the data path is relative to the package.
4. **Judgement call:** `fresher_feed` now filters freshers *before* deduping. Deduping first let a "5+ years" post hide a fresher post with the same company + title + city (12 posts, e.g. J110). Feed: 132 → 176 posts (164 if you dedupe first; swap the two steps to get that).
5. **Added:** `search()` and `GET /jobs?city=Pune&q=analyst` (FastAPI, `app.py`): newest first, `bangalore` finds Bengaluru, `fresher_only=false` shows all posts. 17 new tests; the given tests are untouched.
6. **Threw away:** deduping by URL (206 posts, but it treats re-posts of the same company + title + city as new jobs, against the docstring); keeping the newest copy of a duplicate instead of the first; hiding "Senior" titles from the feed (that would be guessing).
7. **Limits:** 56 company + title + city groups have different URLs, dates or experience, so some may be separate openings. 17 "Senior Software Engineer" posts are tagged Fresher/0-2 yrs (even Internship) and stay in the feed, because the rule only reads `experience`. "1-3 years" counts as fresher (the ≤ 1 rule). "intern" would also match "international".
8. **Not deployed:** I chose not to deploy (it was optional). Run it locally: `pip install -r requirements.txt` then `uvicorn app:app`, and open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` (or `/docs` to try it in the browser).
