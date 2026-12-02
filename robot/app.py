"""HTTP endpoint for a simulated autonomous mobile robot."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = os.getenv("APP_VERSION", "v1")


def status():
    return {"status": "ok", "system": "autonomous-robot", "version": VERSION}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body, code = status(), 200
        elif self.path == "/":
            body, code = {"message": "Robot control system", **status()}, 200
        else:
            body, code = {"error": "not found"}, 404
        encoded = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)


if __name__ == "__main__":
    print(f"Robot API running on 8000, version={VERSION}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
