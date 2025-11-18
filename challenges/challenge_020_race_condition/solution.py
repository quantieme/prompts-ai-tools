import threading


class ThreadSafeCounter:
    def __init__(self):
        self.count = 0
        self.lock = threading.Lock()  # FIX: Add lock for thread safety

    def increment(self):
        # FIX: Use lock to ensure atomic operation
        with self.lock:
            self.count += 1

    def decrement(self):
        # FIX: Use lock to ensure atomic operation
        with self.lock:
            self.count -= 1

    def get_count(self):
        # FIX: Reading should also be protected
        with self.lock:
            return self.count

    def reset(self):
        # FIX: Reset should be atomic
        with self.lock:
            self.count = 0

    def add(self, value: int):
        """Add arbitrary value to counter."""
        with self.lock:
            self.count += value

    def get_and_reset(self):
        """Atomically get current count and reset to zero."""
        with self.lock:
            current = self.count
            self.count = 0
            return current
