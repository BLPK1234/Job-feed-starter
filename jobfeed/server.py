"""HTTP API for searching the job feed."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        request = urlparse(self.path)
        if request.path != "/jobs":
            self._send_json(404, {"error": "Not found"})
            return

        params = parse_qs(request.query)
        fresher_value = params.get("fresher_only", ["true"])[0].strip().casefold()
        if fresher_value not in {"true", "false"}:
            self._send_json(400, {"error": "fresher_only must be true or false"})
            return

        jobs = search(
            load(DATA_PATH),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
            fresher_only=fresher_value == "true",
        )
        self._send_json(200, jobs)


def serve(host="127.0.0.1", port=8000):
    server = ThreadingHTTPServer((host, port), JobFeedHandler)
    print(f"Serving job feed at http://{host}:{port}/jobs")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    serve()
