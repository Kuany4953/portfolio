"""The route cap (spec §14). In memory, per function instance: a sliding one-minute window per visitor
and route, and a total per UTC day. Serverless instances do not share memory, so this slows one visitor
and bounds a burst; the OpenRouter key's own credit limit is the ceiling no traffic can pass."""
import time
from collections import defaultdict, deque

PER_MINUTE = {"/api/ask": 6, "/api/voice": 2}
PER_DAY = 300


class RateLimiter:
    def __init__(self, per_minute=None, per_day=PER_DAY, now=time.time):
        self.per_minute, self.per_day, self.now = per_minute or PER_MINUTE, per_day, now
        self.hits = defaultdict(deque)
        self.day, self.today = None, 0

    @staticmethod
    def visitor(forwarded_for: str | None, peer: str) -> str:
        return (forwarded_for or "").split(",")[0].strip() or peer

    def allow(self, visitor: str, route: str) -> bool:
        t = self.now()
        day = int(t // 86_400)
        if day != self.day:
            self.day, self.today = day, 0
        window = self.hits[(visitor, route)]
        while window and t - window[0] >= 60:
            window.popleft()
        if len(self.hits) > 10_000:                       # a warm instance must not grow without bound
            for k in [k for k, w in self.hits.items() if not w or t - w[-1] >= 60]:
                del self.hits[k]
            window = self.hits[(visitor, route)]
        if len(window) >= self.per_minute.get(route, 6) or self.today >= self.per_day:
            return False
        window.append(t)
        self.today += 1
        return True
