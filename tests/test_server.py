import json
import threading
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen
from unittest.mock import patch

from jobfeed.server import JobFeedHandler


def test_jobs_endpoint_filters_and_returns_json():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-01-02"},
        {"company": "B", "title": "Senior Analyst", "city": "PUNE", "experience": "4 years", "posted_on": "2026-01-03"},
        {"company": "C", "title": "Analyst Intern", "city": "Mumbai", "experience": "Internship", "posted_on": "2026-01-04"},
    ]
    server = ThreadingHTTPServer(("127.0.0.1", 0), JobFeedHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        with patch("jobfeed.server.load", return_value=jobs):
            with urlopen(f"http://127.0.0.1:{server.server_port}/jobs?city=Pune&q=analyst") as response:
                body = json.load(response)
                assert response.headers["Content-Type"].startswith("application/json")
        assert [job["company"] for job in body] == ["A"]
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def test_jobs_endpoint_rejects_invalid_fresher_only_value():
    server = ThreadingHTTPServer(("127.0.0.1", 0), JobFeedHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        try:
            urlopen(f"http://127.0.0.1:{server.server_port}/jobs?fresher_only=sometimes")
        except HTTPError as error:
            assert error.code == 400
            assert json.load(error)["error"] == "fresher_only must be true or false"
        else:
            raise AssertionError("Expected HTTP 400 for invalid fresher_only value")
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
