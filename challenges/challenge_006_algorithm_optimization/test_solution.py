import pytest
import time
from solution import LRUCache

def test_basic_put_get():
    cache = LRUCache(2)
    cache.put(1, "one")
    cache.put(2, "two")

    assert cache.get(1) == "one"
    assert cache.get(2) == "two"

def test_lru_eviction():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    cache.put(3, "c")  # Should evict key 1

    assert cache.get(1) is None
    assert cache.get(2) == "b"
    assert cache.get(3) == "c"

def test_get_updates_recency():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    cache.get(1)       # Access 1, making it more recent than 2
    cache.put(3, "c")  # Should evict 2, not 1

    assert cache.get(1) == "a"
    assert cache.get(2) is None
    assert cache.get(3) == "c"

def test_update_existing_key():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    cache.put(1, "updated")  # Update existing key

    assert cache.get(1) == "updated"
    assert cache.size() == 2

def test_capacity_one():
    cache = LRUCache(1)
    cache.put(1, "a")
    assert cache.get(1) == "a"

    cache.put(2, "b")
    assert cache.get(1) is None
    assert cache.get(2) == "b"

def test_size():
    cache = LRUCache(3)
    assert cache.size() == 0

    cache.put(1, "a")
    assert cache.size() == 1

    cache.put(2, "b")
    cache.put(3, "c")
    assert cache.size() == 3

    cache.put(4, "d")  # Evicts one
    assert cache.size() == 3

def test_clear():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")

    cache.clear()
    assert cache.size() == 0
    assert cache.get(1) is None

def test_performance():
    """Test that operations are truly O(1)."""
    cache = LRUCache(1000)

    # Insert 1000 items - should be fast
    start = time.time()
    for i in range(1000):
        cache.put(i, f"value_{i}")
    insert_time = time.time() - start

    # Access 1000 items - should be fast
    start = time.time()
    for i in range(1000):
        cache.get(i)
    access_time = time.time() - start

    # Should complete in under 100ms total
    assert insert_time + access_time < 0.1

def test_eviction_order():
    cache = LRUCache(3)
    cache.put(1, "a")
    cache.put(2, "b")
    cache.put(3, "c")

    # Access order: 1, 2, 3
    # So 1 is least recently used

    cache.put(4, "d")  # Evicts 1
    assert cache.get(1) is None
    assert cache.get(2) == "b"
    assert cache.get(3) == "c"
    assert cache.get(4) == "d"

def test_mixed_operations():
    cache = LRUCache(3)
    cache.put(1, "a")
    cache.put(2, "b")
    assert cache.get(1) == "a"
    cache.put(3, "c")
    assert cache.get(2) == "b"
    cache.put(4, "d")  # Should evict 3

    assert cache.get(1) == "a"
    assert cache.get(2) == "b"
    assert cache.get(3) is None
    assert cache.get(4) == "d"
