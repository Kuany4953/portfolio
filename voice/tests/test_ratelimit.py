"""No-key tests for the route cap (spec §14): per visitor per minute, and per function instance per day.
Every refusal happens before any billed call."""
from ratelimit import RateLimiter


class Clock:
    def __init__(self):
        self.t = 1_000_000.0

    def __call__(self):
        return self.t


def test_a_visitor_is_capped_per_minute_and_recovers():
    clock = Clock()
    rl = RateLimiter(per_minute={"/api/ask": 3}, per_day=100, now=clock)
    assert [rl.allow("1.2.3.4", "/api/ask") for _ in range(4)] == [True, True, True, False]
    assert rl.allow("5.6.7.8", "/api/ask")                 # another visitor is not affected
    clock.t += 61
    assert rl.allow("1.2.3.4", "/api/ask")


def test_voice_has_its_own_tighter_cap():
    rl = RateLimiter(per_minute={"/api/ask": 10, "/api/voice": 2}, per_day=100, now=Clock())
    assert [rl.allow("ip", "/api/voice") for _ in range(3)] == [True, True, False]
    assert rl.allow("ip", "/api/ask")


def test_the_daily_total_caps_everyone_and_resets_next_day():
    clock = Clock()
    rl = RateLimiter(per_minute={"/api/ask": 100}, per_day=5, now=clock)
    assert sum(rl.allow(f"ip{i}", "/api/ask") for i in range(8)) == 5
    clock.t += 86_400
    assert rl.allow("ip9", "/api/ask")


def test_the_visitor_is_the_first_forwarded_address():
    assert RateLimiter.visitor("203.0.113.7, 10.0.0.1", "10.0.0.2") == "203.0.113.7"
    assert RateLimiter.visitor(None, "127.0.0.1") == "127.0.0.1"
