# Challenge 22: Fix Null/None Handling Errors

**Difficulty**: Medium
**Category**: Debugging
**Estimated Time**: 20 minutes

## Problem

The provided `DataProcessor` class doesn't handle `None` values properly, causing crashes. Fix all None-handling bugs.

## Buggy Code

```python
class DataProcessor:
    def __init__(self, data: List[Optional[int]]):
        self.data = data

    def get_sum(self) -> int:
        """Sum all values, skipping None."""
        # BUG: Crashes on None values
        return sum(self.data)

    def get_average(self) -> float:
        """Average of non-None values."""
        # BUG: Division by zero if all None
        total = sum([x for x in self.data if x is not None])
        count = len([x for x in self.data if x is not None])
        return total / count

    def find_max(self) -> Optional[int]:
        """Find maximum non-None value."""
        # BUG: Crashes on empty list or all None
        return max(self.data)

    def replace_none_with_mean(self) -> List[int]:
        """Replace None values with mean of non-None values."""
        # BUG: Multiple issues with None handling
        mean = sum(self.data) / len(self.data)
        return [x if x is not None else mean for x in self.data]

    def get_item_safe(self, index: int) -> Optional[int]:
        """Get item at index, return None if out of bounds."""
        # BUG: Doesn't handle out of bounds
        return self.data[index]
```

## Requirements

Fix all bugs so that:
1. Methods handle `None` values gracefully without crashing
2. Methods handle empty lists
3. Methods handle lists with all `None` values
4. Division by zero is avoided
5. Index out of bounds is handled

## Example Bugs

```python
processor = DataProcessor([1, None, 3, None, 5])

# BUG: Crashes with TypeError
print(processor.get_sum())

# BUG: Returns wrong result
print(processor.get_average())

processor2 = DataProcessor([None, None, None])

# BUG: Crashes
print(processor2.get_average())

# BUG: Crashes
print(processor2.find_max())
```

## Evaluation Criteria

1. **Robustness**: No crashes on None values
2. **Edge Cases**: Handle empty lists, all None, single element
3. **Correctness**: Proper calculations with None values
4. **Error Handling**: Return appropriate defaults (None, 0, etc.)
5. **Code Quality**: Clean, defensive programming
