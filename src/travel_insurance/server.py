import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo
from .web import PAGE
PORT = 18180
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1818", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, json.dumps(demo()))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/compare": return self._send(404, json.dumps({"error": "not found"}))
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            self._send(200, json.dumps(analyze(data["policies"], data.get("min_medical", 100000))))
        except Exception as e: self._send(400, json.dumps({"error": str(e)}))
    def log_message(self, *args): pass
def serve():
    print("ARA 1818 at http://127.0.0.1:%d" % PORT)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
