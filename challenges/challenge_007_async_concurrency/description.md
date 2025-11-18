# Challenge 007: Async Web Scraper with Rate Limiting

## Task
Build an async web scraper that fetches multiple URLs concurrently with rate limiting and error handling.

## Requirements
- Use asyncio for concurrent fetching
- Implement rate limiting (max N requests per second)
- Handle timeouts and retries
- Aggregate results efficiently
- Proper error handling and logging

## Features
1. Fetch multiple URLs concurrently
2. Rate limit to avoid overwhelming servers
3. Retry failed requests (with exponential backoff)
4. Timeout handling
5. Collect and aggregate results

## Constraints
- Max concurrent requests: configurable
- Rate limit: configurable (requests/second)
- Timeout: 5 seconds per request
- Max retries: 3
- Must use asyncio (no threading)

## API to Implement
```python
scraper = AsyncScraper(rate_limit=10, max_concurrent=5)
results = await scraper.fetch_all(urls)
# Returns: {url: {"status": int, "content": str, "error": str}}
```
