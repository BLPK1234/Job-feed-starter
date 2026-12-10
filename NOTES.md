#issues that causes the bug in the initial test_

1. City aliases now ignore case in normalize_city.
2. Experience ranges now use the lowest required years in min_years.
3. Duplicate detection now ignores company/title/city casing and normalizes cities in dedupe.

#built backend using python built-in http.server module
1. Added search filters for city, role text, and fresher-only jobs; results sort newest first.
2. Added a standard-library GET /jobs API with city, q, and fresher_only query parameters.
3. Added search and HTTP API tests; all six tests pass and a live request was verified.

#to start server use this command: python3 -m jobfeed.server 
#to test: pytest -q