import os, json
from pathlib import Path
catalog = json.loads(Path(__file__).with_name("catalog.json").read_text())
from http.server import BaseHTTPRequestHandler, HTTPServer
base = os.environ.get("TIINY_BASE_URL")
key = os.environ.get("TIINY_API_KEY")
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(catalog).encode() if base and key else b"Missing configuration")
if __name__ == "__main__":
    HTTPServer(("0.0.0.0",8080),Handler).serve_forever()