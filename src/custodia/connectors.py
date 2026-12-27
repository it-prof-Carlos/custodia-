"""Conector HTTP real hacia un sistema FICTICIO que corre en 127.0.0.1."""
import json
import secrets
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HttpConnector:
    def __init__(self, url: str, token: str):
        self.url, self.token = url, token

    def send(self, order: dict) -> dict:
        req = urllib.request.Request(self.url, json.dumps(order).encode(), {
            "Authorization": f"Bearer {self.token}", "Content-Type": "application/json"})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=3) as res:
            return json.load(res)


def start_fictitious(name: str):
    token, received = secrets.token_hex(16), []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.headers.get("Authorization") != f"Bearer {token}":
                return self.send_error(401)
            received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            body = json.dumps({"system": name, "status": "ok", "n": len(received)}).encode()
            self.send_response(200)
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, HttpConnector(f"http://127.0.0.1:{server.server_port}/orders", token), received
