from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse, parse_qs

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path == "/hello":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"message": "Hello World"}).encode())
        elif parsed_path.path == "/sum":
            params = parse_qs(parsed_path.query)
            a = int(params.get("a", [0])[0])
            b = int(params.get("b", [0])[0])
            result = a + b
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps({"sum": result}).encode())
        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("localhost", 8000), SimpleHandler)
print("Server running on http://localhost:8000")
server.serve_forever()
