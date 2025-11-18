# Challenge 20: Fix Race Condition in Counter

**Difficulty**: Medium
**Category**: Debugging
**Estimated Time**: 20 minutes

## Problem

The provided `ThreadSafeCounter` class has a race condition bug. Multiple threads incrementing the counter simultaneously produce incorrect results.

## Buggy Code

```python
class ThreadSafeCounter:
    def __init__(self):
        self.count = 0

    def increment(self):
        # Bug: Not thread-safe!
        current = self.count
        current += 1
        self.count = current

    def decrement(self):
        # Bug: Not thread-safe!
        current = self.count
        current -= 1
        self.count = current

    def get_count(self):
        return self.count

    def reset(self):
        self.count = 0
```

## Requirements

Fix the race condition so that:
1. Multiple threads can safely increment/decrement simultaneously
2. Final count is always correct
3. All operations are atomic

## Example Bug

```python
counter = ThreadSafeCounter()

# Start 10 threads, each incrementing 1000 times
threads = []
for _ in range(10):
    t = threading.Thread(target=lambda: [counter.increment() for _ in range(1000)])
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# BUG: count is often < 10000 due to race condition!
print(counter.get_count())  # Should be 10000, but often isn't
```

## Hints

- Use threading.Lock()
- Ensure atomic operations
- Consider using context managers (with statement)

## Evaluation Criteria

1. **Correctness**: No race conditions
2. **Thread Safety**: All operations are atomic
3. **Performance**: Minimal lock contention
4. **Code Quality**: Clean implementation with proper locking
