import time
import threading


class RateLimiter:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = float(capacity)
        self.last_refill = time.time()
        self.lock = threading.Lock()

    def allow_request(self, tokens: int = 1) -> bool:
        with self.lock:
            self._refill()

            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False

    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.last_refill = now

    def get_available_tokens(self) -> int:
        with self.lock:
            self._refill()
            return int(self.tokens)

    def reset(self) -> None:
        with self.lock:
            self.tokens = float(self.capacity)
            self.last_refill = time.time()
