# Challenge 006: Algorithm Optimization - LRU Cache

## Task
Implement an efficient Least Recently Used (LRU) Cache with O(1) operations.

## Requirements
- **get(key)**: O(1) time complexity
- **put(key, value)**: O(1) time complexity
- Fixed capacity with LRU eviction
- Thread-safe operations (bonus)

## Constraints
- Capacity: 1-10000
- Must use efficient data structures (hint: HashMap + Doubly Linked List)
- All operations must be O(1) average case
- No using OrderedDict or built-in LRU

## Expected Behavior
```python
cache = LRUCache(2)
cache.put(1, "a")  # cache: {1: "a"}
cache.put(2, "b")  # cache: {1: "a", 2: "b"}
cache.get(1)       # returns "a", cache: {2: "b", 1: "a"}
cache.put(3, "c")  # evicts key 2, cache: {1: "a", 3: "c"}
cache.get(2)       # returns None (evicted)
```

## Test Requirements
- Basic put/get operations
- LRU eviction behavior
- Update existing keys
- Handle edge cases (capacity=1, etc.)
- Performance validation (1000+ operations)
