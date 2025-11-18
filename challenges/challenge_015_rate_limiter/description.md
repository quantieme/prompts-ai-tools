# Challenge 15: Token Bucket Rate Limiter

**Difficulty**: Medium
**Category**: System Design
**Estimated Time**: 25 minutes

## Problem

Implement a token bucket rate limiter for API throttling.

## Requirements

```python
class RateLimiter:
    def __init__(self, capacity: int, refill_rate: float):
        """
        Args:
            capacity: Maximum tokens in bucket
            refill_rate: Tokens added per second
        """
        pass

    def allow_request(self, tokens: int = 1) -> bool:
        """Check if request is allowed, consuming tokens if yes."""
        pass

    def get_available_tokens(self) -> int:
        """Get current token count."""
        pass

    def reset(self) -> None:
        """Reset limiter to full capacity."""
        pass
```

## Example

```python
limiter = RateLimiter(capacity=10, refill_rate=1.0)  # 1 token/sec

limiter.allow_request()  # True, 9 tokens left
limiter.allow_request(5)  # True, 4 tokens left
limiter.allow_request(10) # False, not enough tokens
```

## Evaluation Criteria

1. Correct token bucket algorithm
2. Time-based refilling
3. Concurrency safety
4. Edge case handling
