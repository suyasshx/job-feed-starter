"""More checks on the fixed functions (tests/test_feed.py is kept as given)."""
from jobfeed.feed import normalize_city, min_years, is_fresher, dedupe, fresher_feed, load

def test_city_aliases_any_case_and_spaces():
    assert normalize_city(" GURGAON ") == "Gurugram"
    assert normalize_city("Navi  Mumbai") == "Mumbai"
    assert normalize_city("delhi") == "New Delhi"
    assert normalize_city("New Delhi") == "New Delhi"

def test_min_years_words_and_ranges():
    assert min_years("Fresher") == 0
    assert min_years("Internship") == 0
    assert min_years("0 to 1 year") == 0
    assert min_years("3-5 years") == 3
    assert min_years("") is None

def test_is_fresher_cutoff_is_one_year():
    assert is_fresher({"experience": "1-3 years"})
    assert not is_fresher({"experience": "2+ years"})

def test_dedupe_keeps_first_and_knows_city_aliases():
    a = {"company": "Kite", "title": "Sales Executive", "city": "Gurgaon", "url": "https://x/1"}
    b = {"company": "kite ", "title": "sales executive", "city": "Gurugram", "url": "https://x/2"}
    assert dedupe([a, b]) == [a]

def test_senior_post_does_not_hide_a_fresher_post():
    senior = {"company": "Orbit Retail", "title": "Backend Engineer", "city": "Delhi", "experience": "5+ years"}
    fresher = {"company": "Orbit Retail", "title": "Backend Engineer", "city": "New Delhi", "experience": "Fresher"}
    assert [j["experience"] for j in fresher_feed([senior, fresher])] == ["Fresher"]

def test_real_feed_is_clean():
    feed = fresher_feed(load())
    assert all(is_fresher(j) for j in feed)
    assert not any("utm_" in j["url"] for j in feed)
    assert {j["city"] for j in feed} <= {"Bengaluru", "Gurugram", "Hyderabad", "Mumbai", "New Delhi", "Pune", "Remote"}
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in feed]
    assert len(keys) == len(set(keys))
