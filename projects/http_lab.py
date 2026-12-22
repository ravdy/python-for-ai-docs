from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
import json
from api import request
import requests


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        size = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(size)) if size else None
        code, result = request(self.command, self.path, data)
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())

    do_POST = do_GET


with HTTPServer(("127.0.0.1", 0), Handler) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with requests.Session() as client:
            client.trust_env = False
            for response in [client.get(base + "/servers", timeout=3),
                             client.post(base + "/analyze", json={"prompt": "Status?"}, timeout=3),
                             client.get(base + "/missing", timeout=3)]:
                print(response.status_code, response.json())
    finally:
        server.shutdown()
