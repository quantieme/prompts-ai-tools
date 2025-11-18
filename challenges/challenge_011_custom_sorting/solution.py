from typing import List, Dict, Callable, Any
import heapq
from functools import cmp_to_key


class MultiSorter:
    def __init__(self, data: List[Dict]):
        """Initialize with list of dictionaries to sort."""
        self.data = data.copy()

    def sort_by_fields(self, fields: List[str], descending: bool = False) -> List[Dict]:
        """
        Sort by multiple fields in order of priority.

        Uses tuple comparison for multi-field sorting.
        """
        if not self.data:
            return []

        # Create sort key that extracts all fields as tuple
        def get_sort_key(item):
            return tuple(item.get(field) for field in fields)

        sorted_data = sorted(self.data, key=get_sort_key, reverse=descending)
        return sorted_data

    def sort_by_custom(self, key_func: Callable) -> List[Dict]:
        """Sort using custom key function."""
        if not self.data:
            return []

        return sorted(self.data, key=key_func)

    def stable_sort(self, field: str) -> List[Dict]:
        """
        Perform stable sort on single field.

        Python's sorted() is already stable (maintains relative order).
        """
        if not self.data:
            return []

        return sorted(self.data, key=lambda x: x.get(field))

    def top_k(self, field: str, k: int) -> List[Dict]:
        """
        Get top K items by field value efficiently using heap.

        Time complexity: O(n log k) using min heap.
        """
        if not self.data or k <= 0:
            return []

        k = min(k, len(self.data))

        # Use negative values for max heap behavior
        heap = []

        for item in self.data:
            value = item.get(field)

            if len(heap) < k:
                # Heap not full, add item
                heapq.heappush(heap, (value, item))
            elif value > heap[0][0]:
                # Current item is larger than smallest in heap
                heapq.heapreplace(heap, (value, item))

        # Extract items and sort by value descending
        result = [item for _, item in heap]
        result.sort(key=lambda x: x.get(field), reverse=True)

        return result
