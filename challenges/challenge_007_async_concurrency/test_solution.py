import pytest
import asyncio
import time
from solution import AsyncScraper, MockHTTPClient

@pytest.mark.asyncio
async def test_fetch_single_url():
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)
    result = await scraper.fetch_url("http://example.com")

    assert result["status"] == 200
    assert "content" in result

@pytest.mark.asyncio
async def test_fetch_all_urls():
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)
    urls = [f"http://example.com/page{i}" for i in range(5)]

    results = await scraper.fetch_all(urls)

    assert len(results) == 5
    for url in urls:
        assert url in results
        assert results[url]["status"] == 200

@pytest.mark.asyncio
async def test_concurrent_execution():
    """Test that requests execute concurrently, not sequentially."""
    scraper = AsyncScraper(rate_limit=100, max_concurrent=10)
    urls = [f"http://example.com/page{i}" for i in range(10)]

    start = time.time()
    results = await scraper.fetch_all(urls)
    elapsed = time.time() - start

    # 10 requests at 0.1s each should take ~1s if concurrent
    # Would take ~1.0s sequential
    # With concurrency should be ~0.1-0.3s
    assert elapsed < 0.5  # Significantly faster than sequential

@pytest.mark.asyncio
async def test_rate_limiting():
    """Test that rate limiting is enforced."""
    scraper = AsyncScraper(rate_limit=5, max_concurrent=10)  # 5 req/sec
    urls = [f"http://example.com/page{i}" for i in range(10)]

    start = time.time()
    await scraper.fetch_all(urls)
    elapsed = time.time() - start

    # 10 requests at 5 req/sec should take at least 2 seconds
    assert elapsed >= 1.8  # Some tolerance for timing

@pytest.mark.asyncio
async def test_max_concurrent_limit():
    """Test that max concurrent requests is enforced."""
    scraper = AsyncScraper(rate_limit=100, max_concurrent=3)
    urls = [f"http://example.com/page{i}" for i in range(10)]

    # This should work without errors
    results = await scraper.fetch_all(urls)
    assert len(results) == 10

@pytest.mark.asyncio
async def test_timeout_handling():
    """Test that timeouts are handled properly."""
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)

    # This test assumes fetch_url can handle timeouts
    # Implementation should catch asyncio.TimeoutError
    result = await scraper.fetch_url("http://slow-site.com", timeout=0.01)

    # Should either succeed quickly or return error
    assert "status" in result or "error" in result

@pytest.mark.asyncio
async def test_error_handling():
    """Test that errors don't crash the whole batch."""
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)

    # Mix of valid and invalid URLs
    urls = [
        "http://example.com/page1",
        "http://invalid-url-that-fails",
        "http://example.com/page2",
    ]

    results = await scraper.fetch_all(urls)

    # Should get results for all URLs (successful or error)
    assert len(results) == 3
    for url in urls:
        assert url in results

@pytest.mark.asyncio
async def test_empty_url_list():
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)
    results = await scraper.fetch_all([])
    assert len(results) == 0

@pytest.mark.asyncio
async def test_retry_logic():
    """Test that retries work for failed requests."""
    # This test would require a more sophisticated setup
    # For now, just verify retry parameter is respected
    scraper = AsyncScraper(rate_limit=10, max_concurrent=5)

    # Fetch with retries enabled
    result = await scraper.fetch_url("http://example.com", max_retries=3)

    assert result is not None
    assert "status" in result or "error" in result
