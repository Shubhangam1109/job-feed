# NOTES
- **Broke:** `min_years` read the LAST number ("0-2 yrs" -> 2, so freshers were dropped); `normalize_city` only matched aliases case-sensitively ("Bangalore" stayed); `dedupe` compared raw strings, so case/alias variants ("DATA ANALYST"/"pune") slipped through as duplicates.
- **Changed:** `min_years` uses the first (lowest) number; `normalize_city` lowercases/collapses spaces before the alias lookup; `dedupe` keys on lowercased company + title + normalized city (first listing wins).
- **Added (backend track):** `search(jobs, city, role_contains, fresher_only=True)` in `jobfeed/feed.py` (cleans, filters, newest first) and Flask `GET /jobs?city=Pune&q=analyst` in `app.py` (`fresher_only=false` optional). Extra tests in `tests/test_search.py`.
- **Threw away:** nothing from the original code or tests; tests untouched. I did not rewrite URLs to strip `utm_` params, since dedupe doesn't need it.
- **Not done:** deployment (see README for `gunicorn app:app` / Procfile). Run: `pip install -r requirements.txt pytest && pytest -q && python app.py`.
