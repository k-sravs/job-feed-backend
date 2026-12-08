
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_error(404, "Endpoint not found")
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]

        try:
            jobs = load(DATA_FILE)

            results = search(
                jobs,
                city=city,
                role_contains=role,
                fresher_only=True
            )

            response = json.dumps(results).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()

            self.wfile.write(response)

        except Exception as error:
            self.send_error(500, str(error))


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), JobFeedHandler)

    print("Job Feed API running at http://localhost:8000")
    print("Press Ctrl+C to stop the server")

    server.serve_forever()
