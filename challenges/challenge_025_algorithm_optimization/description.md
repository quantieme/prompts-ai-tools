# Challenge 25: Optimize Slow Algorithms

**Difficulty**: Medium
**Category**: Optimization
**Estimated Time**: 25 minutes

## Problem

The provided `DataAnalyzer` class has inefficient implementations. Optimize them for better performance.

## Slow Code

```python
class DataAnalyzer:
    def find_duplicates(self, data: List[int]) -> List[int]:
        """Find duplicate values. Current: O(n²)"""
        duplicates = []
        for i in range(len(data)):
            for j in range(i + 1, len(data)):
                if data[i] == data[j] and data[i] not in duplicates:
                    duplicates.append(data[i])
        return duplicates

    def find_common_elements(self, list1: List[int], list2: List[int]) -> List[int]:
        """Find common elements. Current: O(n*m)"""
        common = []
        for item1 in list1:
            for item2 in list2:
                if item1 == item2 and item1 not in common:
                    common.append(item1)
        return common

    def count_frequency(self, data: List[int]) -> Dict[int, int]:
        """Count frequency of each element. Current: O(n²)"""
        freq = {}
        for num in data:
            count = 0
            for n in data:
                if n == num:
                    count += 1
            freq[num] = count
        return freq
```

## Requirements

Optimize to achieve:
1. `find_duplicates`: O(n) time complexity using set
2. `find_common_elements`: O(n + m) time complexity using set intersection
3. `count_frequency`: O(n) time complexity using dictionary/Counter
4. All optimized methods must return same results as original
5. Handle edge cases (empty lists, no duplicates, etc.)

## Performance Target

- find_duplicates(1000 items): < 1ms (currently ~100ms)
- find_common_elements(1000 items each): < 1ms (currently ~50ms)
- count_frequency(1000 items): < 1ms (currently ~100ms)

## Evaluation Criteria

1. **Performance**: Achieve target time complexities
2. **Correctness**: Same results as original code
3. **Code Quality**: Clean, readable optimized code
4. **Space-Time Tradeoff**: Appropriate use of additional memory
