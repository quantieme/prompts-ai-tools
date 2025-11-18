# Challenge 14: LFU Cache System

**Difficulty**: Hard
**Category**: System Design
**Estimated Time**: 30 minutes

## Problem

Implement a Least Frequently Used (LFU) cache with O(1) operations.

## Requirements

Implement an `LFUCache` class:

```python
class LFUCache:
    def __init__(self, capacity: int):
        """
        Initialize LFU cache with given capacity.

        Args:
            capacity: Maximum number of items to store
        """
        pass

    def get(self, key: int) -> int:
        """
        Get value for key.

        Updates access frequency.

        Args:
            key: Key to look up

        Returns:
            Value if exists, -1 otherwise
        """
        pass

    def put(self, key: int, value: int) -> None:
        """
        Insert or update key-value pair.

        If at capacity, evict least frequently used item.
        If tie, evict least recently used among them.

        Args:
            key: Key to insert/update
            value: Value to store
        """
        pass

    def get_stats(self) -> dict:
        """
        Get cache statistics.

        Returns:
            Dict with: size, capacity, hit_rate, eviction_count
        """
        pass

    def clear(self) -> None:
        """Clear all items from cache."""
        pass
```

## Example

```python
cache = LFUCache(capacity=2)

cache.put(1, 100)  # Cache: {1=100}
cache.put(2, 200)  # Cache: {1=100, 2=200}

cache.get(1)       # Returns: 100, freq(1)=2, freq(2)=1

cache.put(3, 300)  # Evicts key 2 (least frequent)
                   # Cache: {1=100, 3=300}

cache.get(2)       # Returns: -1 (not found)
cache.get(3)       # Returns: 300
```

## Constraints

- 1 ≤ capacity ≤ 10,000
- 0 ≤ key, value ≤ 100,000
- At most 100,000 operations
- All operations must be O(1)

## Evaluation Criteria

1. **Correctness**: Proper LFU eviction policy
2. **Performance**: All operations O(1) time complexity
3. **Tie-breaking**: Correctly evicts LRU when frequencies tied
4. **Edge Cases**: Handle capacity=1, updates, empty cache
5. **Code Quality**: Clean implementation with proper data structures
