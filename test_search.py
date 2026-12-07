from jobfeed.feed import load, search, fresher_feed
JOBS = load("data/jobs.json")

def test_search_filters_and_sorts():
    r = search(JOBS, city="pune", role_contains="ANALYST")
    assert r and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)

def test_search_defaults_match_fresher_feed():
    assert {j["id"] for j in search(JOBS)} == {j["id"] for j in fresher_feed(JOBS)}
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_api():
    from app import app
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst").get_json()
    assert r == search(JOBS, city="Pune", role_contains="analyst")
