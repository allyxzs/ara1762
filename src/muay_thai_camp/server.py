"""Local HTTP server on 127.0.0.1:17620 only (stdlib http.server)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import DEMO_INPUT, InputError, analyze
from .web import PAGE

PORT = 17620


def handle(method, path, body=b""):
    """Pure request handler, unit-testable without sockets."""
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode("utf-8")
    if method == "GET" and path == "/api/health":
        payload = {"ok": True, "agente": "ara1762", "porta": 17620}
        return 200, "application/json", json.dumps(payload).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(analyze(DEMO_INPUT)).encode()
    if method == "POST" and path == "/api/plan":
        try:
            result = analyze(json.loads(body.decode("utf-8") or "{}"))
        except (ValueError, InputError) as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
        return 200, "application/json", json.dumps(result).encode()
    return 404, "application/json", b'{"error":"not found"}'


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(min(length, 262144)) if length else b""
        status, ctype, payload = handle(method, self.path.split("?")[0], body)
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve(port=PORT):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 1762 Muay Thai Camp Planner at http://127.0.0.1:{port}/", flush=True)
    server.serve_forever()
