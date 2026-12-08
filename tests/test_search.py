from jobfeed.feed import load, search

JOBS = [
    {"id": "1", "company": "Acme", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-02", "url": "https://x/1"},
    {"id": "2", "company": "Acme", "title": "DATA ANALYST", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-02", "url": "https://x/1?utm_source=feed"},
    {"id": "3", "company": "Kite", "title": "Business Analyst", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/3"},
    {"id": "4", "company": "Kite", "title": "Senior Data Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-25", "url": "https://x/4"},
    {"id": "5", "company": "Orbit", "title": "Marketing Intern", "city": "Pune", "experience": "Internship", "posted_on": "2026-11-10", "url": "https://x/5"},
]

def ids(results):
    return [j["id"] for j in results]

def test_no_filters_gives_the_fresher_feed_newest_first():
    assert ids(search(JOBS)) == ["3", "5", "1"]  # 2 is a repeat of 1, 4 needs 5+ years

def test_city_ignores_case_and_old_names():
    assert ids(search(JOBS, city="pune")) == ["5", "1"]
    assert ids(search(JOBS, city="BANGALORE")) == ["3"]
    assert search(JOBS, city="Bengaluru")[0]["city"] == "Bengaluru"

def test_role_contains_ignores_case():
    assert ids(search(JOBS, role_contains="ANALYST")) == ["3", "1"]
    assert ids(search(JOBS, city="Pune", role_contains="analyst")) == ["1"]

def test_fresher_only_false_includes_experienced_posts():
    assert ids(search(JOBS, city="Pune", role_contains="analyst", fresher_only=False)) == ["4", "1"]

def test_blank_or_unknown_filters():
    assert ids(search(JOBS, city="", role_contains="  ")) == ids(search(JOBS))
    assert search(JOBS, city="Atlantis") == []

def test_input_is_not_changed():
    before = [dict(j) for j in JOBS]
    search(JOBS, city="bangalore")
    assert JOBS == before

def test_real_data_pune_analyst():
    results = search(load(), city="Pune", role_contains="analyst")
    assert results
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in results)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)
