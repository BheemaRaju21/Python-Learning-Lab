"""Local web frontend for the Python Learning Lab (standard library only).

Run:
    python server.py            # then open http://localhost:8000
    python server.py 9000       # use another port

Read lessons, edit and run the labs, and view the solutions in your browser.
The server only listens on your own computer (127.0.0.1).
"""
import json
import os
import subprocess
import sys
import tempfile
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).parent.resolve()
INDEX = ROOT / "web" / "index.html"
MAX_BODY = 200_000

KIND_PATHS = {
    "lesson": lambda t: ROOT / "lessons" / f"{t}.md",
    "lab": lambda t: ROOT / "labs" / f"lab_{t}.py",
    "solution": lambda t: ROOT / "solutions" / f"solution_{t}.py",
}


def list_topics():
    topics = []
    for lesson in sorted((ROOT / "lessons").glob("*.md")):
        first_line = lesson.read_text(encoding="utf-8").splitlines()[0]
        topics.append({"id": lesson.stem, "title": first_line.lstrip("# ").strip()})
    return topics


def run_code(code):
    """Run a script in a temporary folder and return its combined output."""
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "script.py"
        script.write_text(code, encoding="utf-8")
        try:
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=tmp,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
        except subprocess.TimeoutExpired:
            return "Stopped: the program ran for more than 10 seconds (infinite loop?)."
        return result.stdout + result.stderr


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _host_ok(self):
        host = self.headers.get("Host", "").split(":")[0]
        return host in ("localhost", "127.0.0.1")

    def _send(self, body, content_type, status=200):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self, obj, status=200):
        self._send(json.dumps(obj), "application/json; charset=utf-8", status)

    def _topic_file(self, kind, topic_id):
        valid = {t["id"] for t in list_topics()}
        if kind not in KIND_PATHS or topic_id not in valid:
            return None
        return KIND_PATHS[kind](topic_id)

    def do_GET(self):
        if not self._host_ok():
            return self._json({"error": "forbidden"}, 403)
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            return self._send(INDEX.read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if url.path == "/api/topics":
            return self._json(list_topics())
        if url.path == "/api/file":
            q = parse_qs(url.query)
            path = self._topic_file(q.get("kind", [""])[0], q.get("id", [""])[0])
            if path is None or not path.exists():
                return self._json({"error": "not found"}, 404)
            return self._json({"text": path.read_text(encoding="utf-8")})
        self._json({"error": "not found"}, 404)

    def do_POST(self):
        if not self._host_ok() or self.headers.get("X-Requested-With") != "learning-lab":
            return self._json({"error": "forbidden"}, 403)
        length = int(self.headers.get("Content-Length", 0))
        if length > MAX_BODY:
            return self._json({"error": "too large"}, 413)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return self._json({"error": "bad json"}, 400)

        url = urlparse(self.path)
        if url.path == "/api/run":
            code = body.get("code", "")
            if not isinstance(code, str):
                return self._json({"error": "bad code"}, 400)
            return self._json({"output": run_code(code)})
        if url.path == "/api/save":
            path = self._topic_file("lab", body.get("id", ""))
            code = body.get("code")
            if path is None or not isinstance(code, str):
                return self._json({"error": "bad request"}, 400)
            path.write_text(code, encoding="utf-8")
            return self._json({"ok": True})
        self._json({"error": "not found"}, 404)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://localhost:{port}"
    print(f"Python Learning Lab is running at {url}  (press Ctrl+C to stop)")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
