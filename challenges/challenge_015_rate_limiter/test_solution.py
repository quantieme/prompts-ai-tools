import pytest
import time
from solution import RateLimiter


class TestRateLimiter:
    def test_basic_allow(self):
        limiter = RateLimiter(capacity=10, refill_rate=1.0)
        assert limiter.allow_request() is True
        assert limiter.get_available_tokens() == 9

    def test_exceed_capacity(self):
        limiter = RateLimiter(capacity=5, refill_rate=1.0)
        assert limiter.allow_request(6) is False
        assert limiter.get_available_tokens() == 5

    def test_multiple_requests(self):
        limiter = RateLimiter(capacity=10, refill_rate=1.0)
        for _ in range(5):
            assert limiter.allow_request() is True
        assert limiter.get_available_tokens() == 5

    def test_refill_over_time(self):
        limiter = RateLimiter(capacity=10, refill_rate=10.0)  # 10 tokens/sec
        limiter.allow_request(10)  # Use all
        time.sleep(0.5)  # Wait 0.5 sec = 5 tokens
        assert limiter.get_available_tokens() >= 4  # Allow some timing variance

    def test_reset(self):
        limiter = RateLimiter(capacity=10, refill_rate=1.0)
        limiter.allow_request(10)
        assert limiter.get_available_tokens() == 0
        limiter.reset()
        assert limiter.get_available_tokens() == 10

    def test_capacity_limit(self):
        limiter = RateLimiter(capacity=5, refill_rate=10.0)
        time.sleep(1)  # Wait to refill
        assert limiter.get_available_tokens() == 5  # Capped at capacity
