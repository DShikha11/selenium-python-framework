"""Demo system under test. Standard library only, so test runs never depend on an external site."""
import json
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = (Path(__file__).parent / "index.html").read_bytes()


def price_quote(name, age, cover):
    """Return (premium, error). Exactly one of them is None."""
    if not str(name or "").strip():
        return None, "Customer name is required"
    if type(age) is not int or not 18 <= age <= 70:
        return None, "Age must be 18 to 70"
    if type(cover) is not int or not 10_000 <= cover <= 1_000_000:
        return None, "Cover must be 10000 to 1000000"
    base = cover / 1000 * 2
    return round(base * 1.5 if age >= 50 else base), None


class Handler(BaseHTTPRequestHandler):
    sessions = {}  # token -> quotes, so tests never share data

    def log_message(self, *args):
        pass

    def _send(self, status, body, content_type="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("content-type", content_type)
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _quotes(self):
        return self.sessions.get(self.headers.get("authorization", "").removeprefix("Bearer "))

    def do_GET(self):
        if self.path == "/":
            return self._send(200, PAGE, "text/html")
        if self.path != "/api/quotes":
            return self._send(404, {"error": "Not found"})
        quotes = self._quotes()
        if quotes is None:
            return self._send(401, {"error": "Sign in first"})
        self._send(200, quotes)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        if self.path == "/api/login":
            if (body.get("username"), body.get("password")) != ("demo", "demo-pass"):
                return self._send(401, {"error": "Wrong username or password"})
            token = str(uuid.uuid4())
            self.sessions[token] = []
            return self._send(200, {"token": token})
        if self.path != "/api/quotes":
            return self._send(404, {"error": "Not found"})
        quotes = self._quotes()
        if quotes is None:
            return self._send(401, {"error": "Sign in first"})
        fields = {key: body.get(key) for key in ("name", "age", "cover")}
        premium, error = price_quote(**fields)
        if error:
            return self._send(422, {"error": error})
        quote = {"id": str(uuid.uuid4()), **fields, "premium": premium}
        quotes.append(quote)
        self._send(201, quote)


def create_server(port=0):
    """Port 0 asks the OS for a free port."""
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


if __name__ == "__main__":
    server = create_server(4174)
    print("QuoteDesk on http://127.0.0.1:4174")
    server.serve_forever()
