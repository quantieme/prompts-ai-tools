# Challenge 11: Custom Sorting - Multi-Criteria Sort

**Difficulty**: Medium
**Category**: Algorithms
**Estimated Time**: 20 minutes

## Problem

Implement a flexible sorting system that can sort objects based on multiple criteria with custom comparison logic.

## Requirements

Implement a `MultiSorter` class with the following methods:

```python
class MultiSorter:
    def __init__(self, data: List[Dict]):
        """
        Initialize with list of dictionaries to sort.

        Args:
            data: List of dictionaries with various fields
        """
        pass

    def sort_by_fields(self, fields: List[str], descending: bool = False) -> List[Dict]:
        """
        Sort by multiple fields in order of priority.

        Args:
            fields: List of field names to sort by (in priority order)
            descending: If True, sort in descending order

        Returns:
            Sorted list of dictionaries
        """
        pass

    def sort_by_custom(self, key_func) -> List[Dict]:
        """
        Sort using custom key function.

        Args:
            key_func: Function that takes a dict and returns comparable value

        Returns:
            Sorted list of dictionaries
        """
        pass

    def stable_sort(self, field: str) -> List[Dict]:
        """
        Perform stable sort on single field.

        Stable sort maintains relative order of equal elements.

        Args:
            field: Field name to sort by

        Returns:
            Sorted list preserving original order for equal values
        """
        pass

    def top_k(self, field: str, k: int) -> List[Dict]:
        """
        Get top K items by field value efficiently.

        Args:
            field: Field to compare by
            k: Number of top items to return

        Returns:
            List of top K dictionaries by field value
        """
        pass
```

## Example

```python
data = [
    {"name": "Alice", "age": 30, "score": 95},
    {"name": "Bob", "age": 25, "score": 95},
    {"name": "Charlie", "age": 30, "score": 87},
    {"name": "David", "age": 25, "score": 92}
]

sorter = MultiSorter(data)

# Sort by score (descending), then by name
sorted_data = sorter.sort_by_fields(["score", "name"], descending=True)
# Result: Bob(95), Alice(95), David(92), Charlie(87)

# Sort by custom criteria
sorted_data = sorter.sort_by_custom(lambda x: (x['age'], -x['score']))
# Result: Sort by age ascending, then score descending

# Get top 2 by score
top_2 = sorter.top_k("score", 2)
# Result: Alice(95), Bob(95)
```

## Constraints

- 1 ≤ len(data) ≤ 10,000
- Dictionary fields can be: int, float, str, bool
- Field names are valid Python identifiers
- All dictionaries have same fields
- For top_k: 1 ≤ k ≤ len(data)

## Evaluation Criteria

1. **Correctness**: Proper sorting with multiple criteria
2. **Stability**: Stable sort maintains order correctly
3. **Efficiency**: top_k should be O(n log k), not O(n log n)
4. **Edge Cases**: Handle empty data, single item, tie-breaking
5. **Code Quality**: Clean implementation using appropriate algorithms
