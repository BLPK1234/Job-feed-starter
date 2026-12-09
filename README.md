# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans and searches `data/jobs.json` (325 fictional posts).

Run the tests with `python3 -m pytest -q`.

Start the API from the project directory with `python3 -m jobfeed.server`. It listens on
`http://127.0.0.1:8000`; for example, request
`http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. Results are fresher-only by default
and sorted newest first. Add `fresher_only=false` to include all experience levels.
