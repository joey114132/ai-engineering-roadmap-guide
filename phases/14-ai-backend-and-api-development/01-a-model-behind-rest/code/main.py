# 레슨 14/01: 장난감 감성 모델을 REST 자원으로 감싸고 경로·메서드·본문마다 상태 코드를 돌려주는 API 를 표준 라이브러리로 만든다
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

POS, NEG = {"good", "great", "love", "fast"}, {"bad", "slow", "hate", "broken"}
DEMO = [("GET", "/health", b""), ("POST", "/predictions", b'{"text": "fast and great"}'), ("POST", "/predictions", b'{"text": "slow and broken"}'),
        ("GET", "/predictions/1", b""), ("POST", "/predictions", b"{}"), ("POST", "/predictions", b"not json"),
        ("GET", "/predictions/9", b""), ("DELETE", "/health", b""), ("GET", "/models", b"")]


def predict(text: str) -> dict:
    """The 'model': positive words minus negative words, per word."""
    words = re.findall(r"[a-z]+", text.lower())
    s = (sum(w in POS for w in words) - sum(w in NEG for w in words)) / max(len(words), 1)
    return {"label": "positive" if s > 0 else "negative" if s < 0 else "neutral", "score": round(s, 3)}


class Api:
    """handle(method, path, body) -> (status, json body). A pure function of its input and the stored items, so tests need no network."""

    def __init__(self):
        self.items = {}

    def handle(self, method: str, path: str, body: bytes = b"") -> tuple[int, dict]:
        parts = path.strip("/").split("/")
        if parts == ["health"]:
            return self._only(method, "GET", lambda: (200, {"status": "ok"}))
        if parts == ["predictions"]:
            return self._only(method, "POST", lambda: self._create(body))
        if len(parts) == 2 and parts[0] == "predictions":
            return self._only(method, "GET", lambda: self._read(parts[1]))
        return 404, {"error": "no such path"}

    @staticmethod
    def _only(method, allowed, run):
        return run() if method == allowed else (405, {"error": "method not allowed", "allow": allowed})

    def _create(self, body):
        try:
            data = json.loads(body)
        except ValueError:
            return 400, {"error": "body is not valid JSON"}
        text = data.get("text") if isinstance(data, dict) else None
        if not isinstance(text, str) or not text.strip():
            return 422, {"error": "text must be a non-empty string", "field": "text"}
        pid = str(len(self.items) + 1)
        self.items[pid] = predict(text)
        return 201, {"id": pid, "location": f"/predictions/{pid}", **self.items[pid]}

    def _read(self, pid):
        return (200, {"id": pid, **self.items[pid]}) if pid in self.items else (404, {"error": "no such prediction"})


def make_server(port: int = 8000) -> HTTPServer:
    """The same Api behind a real socket. Port 0 picks a free one."""
    api = Api()

    class H(BaseHTTPRequestHandler):
        def respond(self):
            n = int(self.headers.get("Content-Length") or 0)
            status, body = api.handle(self.command, self.path, self.rfile.read(n))
            out = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)
        do_GET = do_POST = do_DELETE = respond

        def log_message(self, *a):
            pass

    return HTTPServer(("127.0.0.1", port), H)


if __name__ == "__main__":
    api = Api()
    for method, path, body in DEMO:
        print(method, path, "->", *api.handle(method, path, body))
