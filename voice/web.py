"""HTTP handler for /api/voice and /api/ask (spec.md §12.4 behaviors 8, 9, 10).

The same class serves both locally (voice/server.py) and on Vercel (api/voice.py,
api/ask.py). The key is read from the server's environment on each request and
never appears in a reply.
"""
import json
import os
import tempfile
from http.server import BaseHTTPRequestHandler
from pathlib import Path

from answer import answer_turn
from loop import MAX_BODY, Refused, check_request, voice_turn
from ratelimit import RateLimiter
from speak import speak
from transcribe import transcribe

PAGE = Path(__file__).resolve().parent.parent / "index.html"
PROFILE = Path(__file__).resolve().parent.parent / "profile.json"     # Vercel serves it as a static file; this is for localhost
MAX_QUESTION = 500                  # a visitor's question; longer input only buys more tokens
LIMITER = RateLimiter()


def client():
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise Refused(500, "the server has no API key configured")
    from openrouter import OpenRouter
    return OpenRouter(api_key=key)


def ask_payload(c, question: str) -> dict:
    """The typed path's reply: the answer plus the trace, pending requests and claim check (spec §13.3 9)."""
    turn = answer_turn(c, question)
    cost = turn["cost"]
    return {"transcript": question, "answer": turn["answer"], "audio": None,
            "costs": {"transcribe": 0, "answer": cost, "speak": 0, "total": cost or 0},
            "trace": turn["trace"], "pending": turn["pending"], "check": turn["check"]}


def run_voice(c, audio: bytes, fmt: str) -> dict:
    turns = []

    def answer_fn(question):
        turns.append(answer_turn(c, question, spoken=True))
        return turns[-1]["answer"], turns[-1]["cost"]

    def speak_fn(text):
        with tempfile.TemporaryDirectory() as d:     # Vercel can write only under /tmp
            out = Path(d) / "answer.mp3"
            info = speak(c, text, out)
            return out.read_bytes(), info["cost"]
    result = voice_turn(audio, fmt, lambda a, f: transcribe(c, a, f), answer_fn, speak_fn)
    turn = turns[-1] if turns else {"trace": [], "pending": [], "check": None}
    result.update(trace=turn["trace"], pending=turn["pending"], check=turn["check"])
    return result


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            return self.send_json(405, {"error": "POST only"})
        is_profile = self.path.split("?")[0] == "/profile.json"
        body = (PROFILE if is_profile else PAGE).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "application/json" if is_profile else "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            if self.path in ("/api/ask", "/api/voice"):
                who = RateLimiter.visitor(self.headers.get("X-Forwarded-For"), self.client_address[0])
                if not LIMITER.allow(who, self.path):
                    raise Refused(429, "too many questions; please wait a minute and try again")
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:                       # refuse before reading it
                raise Refused(413, f"recording over {MAX_BODY // (1024 * 1024)} MB")
            body = self.rfile.read(length)
            if self.path == "/api/voice":
                fmt = check_request(self.headers.get("Content-Type"), body)
                return self.send_json(200, run_voice(client(), body, fmt))
            if self.path == "/api/ask":
                question = body.decode("utf-8", "replace").strip()[:MAX_QUESTION]
                if not question:
                    raise Refused(400, "empty question")
                return self.send_json(200, ask_payload(client(), question))
            self.send_json(404, {"error": "not found"})
        except Refused as e:
            self.send_json(e.status, {"error": str(e)})
        except Exception as e:  # noqa: BLE001 - the provider's message goes back, never the key
            self.log_error("voice: %s", e)
            self.send_json(502, {"error": str(e)[:300]})

    def send_json(self, status: int, data: dict):
        payload = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
