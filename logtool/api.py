"""A tiny mock "project" API — stands in for an internal system like Forma.

Run it:

    python -m logtool.api          # serves on http://127.0.0.1:8765

Then, from another terminal:

    curl http://127.0.0.1:8765/health
    curl http://127.0.0.1:8765/projects

It only uses the Python standard library, and all data is synthetic. It exists
so the workshop can practice connecting Claude to a local tool (e.g. via MCP or
plain Bash/curl) without touching any real system.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8765

# Synthetic project data — not real.
PROJECTS = [
    {"id": "P-101", "name": "Vesturlína 220kV", "status": "active", "open_issues": 4},
    {"id": "P-102", "name": "Tankur 4 endurnýjun", "status": "active", "open_issues": 1},
    {"id": "P-103", "name": "Dælustöð 3 stýring", "status": "on_hold", "open_issues": 7},
    {"id": "P-104", "name": "HMI uppfærsla", "status": "closed", "open_issues": 0},
]


class Handler(BaseHTTPRequestHandler):
    def _send(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send({"status": "ok"})
        elif self.path == "/projects":
            self._send({"projects": PROJECTS})
        else:
            self._send({"error": "not found", "path": self.path}, status=404)

    def log_message(self, *args):
        pass  # keep the console quiet during the workshop


def main():
    server = HTTPServer((HOST, PORT), Handler)
    print(f"mock project API on http://{HOST}:{PORT}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
