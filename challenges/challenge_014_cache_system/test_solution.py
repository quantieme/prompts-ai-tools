import pytest
from solution import LFUCache


class TestLFUCache:
    """Test suite for LFU cache."""

    def test_basic_get_put(self):
        """Test basic get and put operations."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)

        assert cache.get(1) == 100
        assert cache.get(2) == 200

    def test_eviction_least_frequent(self):
        """Test that least frequently used item is evicted."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)

        # Access 1 twice, 2 once
        cache.get(1)  # freq(1) = 2

        # Add new item - should evict 2
        cache.put(3, 300)

        assert cache.get(2) == -1  # Evicted
        assert cache.get(1) == 100  # Still there
        assert cache.get(3) == 300  # Still there

    def test_lru_tiebreaker(self):
        """Test LRU tie-breaking among equal frequencies."""
        cache = LFUCache(2)

        cache.put(1, 100)  # freq(1) = 1
        cache.put(2, 200)  # freq(2) = 1

        # Both have freq=1, but 1 was inserted first
        cache.put(3, 300)  # Should evict 1 (LRU)

        assert cache.get(1) == -1  # Evicted
        assert cache.get(2) == 200  # Still there
        assert cache.get(3) == 300  # Still there

    def test_update_existing_key(self):
        """Test updating existing key doesn't change frequency tracking."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.get(1)  # freq(1) = 2

        cache.put(1, 111)  # Update value, freq(1) = 3
        cache.put(2, 200)  # freq(2) = 1

        cache.put(3, 300)  # Should evict 2

        assert cache.get(1) == 111  # Updated value
        assert cache.get(2) == -1   # Evicted
        assert cache.get(3) == 300

    def test_capacity_one(self):
        """Test cache with capacity=1."""
        cache = LFUCache(1)

        cache.put(1, 100)
        assert cache.get(1) == 100

        cache.put(2, 200)  # Evicts 1
        assert cache.get(1) == -1
        assert cache.get(2) == 200

    def test_get_nonexistent(self):
        """Test getting non-existent key."""
        cache = LFUCache(2)

        assert cache.get(999) == -1

    def test_stats_size(self):
        """Test size statistics."""
        cache = LFUCache(3)

        stats = cache.get_stats()
        assert stats['size'] == 0
        assert stats['capacity'] == 3

        cache.put(1, 100)
        stats = cache.get_stats()
        assert stats['size'] == 1

        cache.put(2, 200)
        cache.put(3, 300)
        stats = cache.get_stats()
        assert stats['size'] == 3

    def test_stats_hit_rate(self):
        """Test hit rate calculation."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)

        cache.get(1)  # Hit
        cache.get(1)  # Hit
        cache.get(3)  # Miss

        stats = cache.get_stats()
        assert stats['hit_rate'] == 2/3  # 2 hits, 1 miss

    def test_stats_evictions(self):
        """Test eviction count."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)

        stats = cache.get_stats()
        assert stats['eviction_count'] == 0

        cache.put(3, 300)  # Eviction
        stats = cache.get_stats()
        assert stats['eviction_count'] == 1

        cache.put(4, 400)  # Another eviction
        stats = cache.get_stats()
        assert stats['eviction_count'] == 2

    def test_clear(self):
        """Test clearing cache."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)
        cache.get(1)

        cache.clear()

        stats = cache.get_stats()
        assert stats['size'] == 0
        assert stats['eviction_count'] == 0
        assert stats['hit_rate'] == 0.0

        assert cache.get(1) == -1

    def test_zero_capacity(self):
        """Test cache with zero capacity."""
        cache = LFUCache(0)

        cache.put(1, 100)
        assert cache.get(1) == -1

    def test_complex_frequency_scenario(self):
        """Test complex scenario with multiple frequency levels."""
        cache = LFUCache(3)

        cache.put(1, 100)  # freq(1) = 1
        cache.put(2, 200)  # freq(2) = 1
        cache.put(3, 300)  # freq(3) = 1

        cache.get(1)  # freq(1) = 2
        cache.get(1)  # freq(1) = 3
        cache.get(2)  # freq(2) = 2

        # Frequencies: 1=3, 2=2, 3=1
        cache.put(4, 400)  # Should evict 3 (least frequent)

        assert cache.get(3) == -1
        assert cache.get(1) == 100
        assert cache.get(2) == 200
        assert cache.get(4) == 400

    def test_multiple_accesses_pattern(self):
        """Test realistic access pattern."""
        cache = LFUCache(2)

        cache.put(1, 100)
        cache.put(2, 200)

        # Access pattern: 1, 1, 1, 2
        for _ in range(3):
            cache.get(1)
        cache.get(2)

        # freq(1) = 4, freq(2) = 2
        cache.put(3, 300)  # Should evict 2

        assert cache.get(2) == -1
        assert cache.get(1) == 100
