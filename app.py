"""A tiny web page to deploy. Run with: python app.py, then open localhost:8000"""

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from agent.fake_agent import ask
from data.seed import build

TITLE = "CI/CD practice"  # Change this in step 6 to see a deploy happen.


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        active = ask("How many active customers do we have?")
        revenue = ask("What is our total revenue?")
        body = (
            f"<!doctype html><title>{TITLE}</title><h1>{TITLE}</h1>"
            f"<p>Active customers: {active}</p><p>Revenue: ${revenue:,.2f}</p>"
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    build(os.environ.get("DB_PATH", "data/sample.db"))
    port = int(os.environ.get("PORT", "8000"))  # Hosts like Railway set PORT.
    print(f"Listening on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
