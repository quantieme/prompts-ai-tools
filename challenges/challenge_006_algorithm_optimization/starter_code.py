from typing import Optional, Any

class LRUCache:
    """
    LRU Cache with O(1) get and put operations.

    Implement using HashMap + Doubly Linked List for optimal performance.
    """

    def __init__(self, capacity: int):
        """
        Initialize LRU cache with given capacity.

        Args:
            capacity: Maximum number of items to store
        """
        # TODO: Initialize data structures
        pass

    def get(self, key: int) -> Optional[Any]:
        """
        Get value for key, mark as recently used.

        Returns:
            Value if exists, None if not found

        Time Complexity: O(1)
        """
        # TODO: Implement
        pass

    def put(self, key: int, value: Any) -> None:
        """
        Put key-value pair, evict LRU if at capacity.

        If key exists, update value and mark as recently used.
        If at capacity and key is new, evict least recently used.

        Time Complexity: O(1)
        """
        # TODO: Implement
        pass

    def size(self) -> int:
        """Return current number of items in cache."""
        # TODO: Implement
        pass

    def clear(self) -> None:
        """Remove all items from cache."""
        # TODO: Implement
        pass
