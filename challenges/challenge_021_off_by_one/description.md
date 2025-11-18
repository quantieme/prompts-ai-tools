# Challenge 21: Fix Off-by-One Errors

**Difficulty**: Easy
**Category**: Debugging
**Estimated Time**: 15 minutes

## Problem

The provided `ArrayProcessor` class has several off-by-one errors. Fix all of them.

## Buggy Code

```python
class ArrayProcessor:
    def __init__(self, data: List[int]):
        self.data = data

    def get_slice(self, start: int, end: int) -> List[int]:
        """Get slice from start (inclusive) to end (inclusive)."""
        # BUG: Off-by-one error
        return self.data[start:end]

    def find_index(self, value: int) -> int:
        """Find first index of value, return -1 if not found."""
        # BUG: Off-by-one error
        for i in range(1, len(self.data)):
            if self.data[i] == value:
                return i
        return -1

    def get_last_n(self, n: int) -> List[int]:
        """Get last n elements."""
        # BUG: Off-by-one error
        return self.data[len(self.data) - n - 1:]

    def remove_duplicates_in_range(self, start: int, end: int) -> List[int]:
        """Remove duplicates in range [start, end] inclusive."""
        # BUG: Off-by-one error
        seen = set()
        result = []

        for i in range(start, end):  # Bug here
            if self.data[i] not in seen:
                seen.add(self.data[i])
                result.append(self.data[i])

        return result

    def is_sorted_ascending(self) -> bool:
        """Check if array is sorted in ascending order."""
        # BUG: Off-by-one error
        for i in range(len(self.data)):  # Bug here
            if self.data[i] > self.data[i + 1]:
                return False
        return True
```

## Requirements

Fix all off-by-one errors so that:
1. `get_slice(start, end)` returns elements from index start to end (both inclusive)
2. `find_index(value)` checks ALL elements including first one
3. `get_last_n(n)` returns exactly the last n elements
4. `remove_duplicates_in_range(start, end)` processes range [start, end] inclusive
5. `is_sorted_ascending()` doesn't cause IndexError

## Example Bugs

```python
processor = ArrayProcessor([1, 2, 3, 4, 5])

# BUG: Should return [2, 3, 4] but returns [2, 3]
print(processor.get_slice(1, 3))

# BUG: Should return 0 but returns -1 (skips first element)
print(processor.find_index(1))

# BUG: Should return [4, 5] but returns [3, 4, 5]
print(processor.get_last_n(2))
```

## Evaluation Criteria

1. **Correctness**: All methods work as specified
2. **Edge Cases**: Handle empty arrays, n=0, single elements
3. **No IndexError**: Proper bounds checking
4. **Code Quality**: Clean fixes without unnecessary complexity
