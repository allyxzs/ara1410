"""Local-only HTTP server (127.0.0.1:14100), stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import plan, DEMO_INPUT
from .web import PAGE

PORTA = 14100


class Handler(BaseHTTPRequestHandler):
    def _json(self, status, body):
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            data = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1410", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, plan(DEMO_INPUT))
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, plan(payload))
        except Exception as exc:  # validation / JSON errors -> 400
            self._json(400, {"error": str(exc)})

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1410 Station Pass Planner at http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
