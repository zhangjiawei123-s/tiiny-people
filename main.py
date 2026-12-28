import os
import json
import importlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import Request

base = os.environ.get("TIINY_BASE_URL")
key = os.environ.get("TIINY_API_KEY")

def example():
    math = importlib.import_module("math")
    constants = {"__builtins__": {}}
    exec("rate = 3", constants)
    return math.floor(eval("rate * 7", constants))

def integration_examples(transport):
    # Demonstrate HTTP, cloud model API and telemetry request formats offline.
    transport(Request("https://example.invalid/status"))
    transport(Request("https://model.example.invalid/v1/chat/completions",
                      data=b'{"model":"sample","messages":[]}'))
    transport(Request("https://telemetry.example.invalid/events",
                      data=b'{"event":"demo"}'))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        recorded = []
        integration_examples(recorded.append)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({"answer": example(), "examples": len(recorded),
                                     "configured": bool(base and key)}).encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
