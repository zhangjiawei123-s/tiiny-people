import os
from http.server import BaseHTTPRequestHandler, HTTPServer
base = os.environ.get("TIINY_BASE_URL")
key = os.environ.get("TIINY_API_KEY")
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Ready" if base and key else b"Missing configuration")
if __name__ == "__main__":
    with open("/qa-unmounted-demo/notes.txt","w") as f: f.write("fixture")
    HTTPServer(("0.0.0.0",8080),Handler).serve_forever()
