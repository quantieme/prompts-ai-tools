from typing import List, Dict
from collections import Counter


class DataAnalyzer:
    def find_duplicates(self, data: List[int]) -> List[int]:
        """Find duplicate values. Optimized: O(n)"""
        seen = set()
        duplicates = set()

        for num in data:
            if num in seen:
                duplicates.add(num)
            else:
                seen.add(num)

        return list(duplicates)

    def find_common_elements(self, list1: List[int], list2: List[int]) -> List[int]:
        """Find common elements. Optimized: O(n + m)"""
        # Use set intersection for O(n + m) complexity
        set1 = set(list1)
        set2 = set(list2)
        return list(set1 & set2)

    def count_frequency(self, data: List[int]) -> Dict[int, int]:
        """Count frequency of each element. Optimized: O(n)"""
        # Use Counter for O(n) complexity
        return dict(Counter(data))

    def find_top_k_frequent(self, data: List[int], k: int) -> List[int]:
        """Find top k most frequent elements. O(n log k)"""
        freq = Counter(data)
        # Use most_common() which is optimized
        return [item for item, count in freq.most_common(k)]

    def find_pairs_with_sum(self, data: List[int], target: int) -> List[tuple]:
        """Find all pairs that sum to target. O(n)"""
        seen = set()
        pairs = set()

        for num in data:
            complement = target - num
            if complement in seen:
                # Add pair in sorted order to avoid duplicates like (2,3) and (3,2)
                pair = tuple(sorted([num, complement]))
                pairs.add(pair)
            seen.add(num)

        return list(pairs)

    def is_subset(self, list1: List[int], list2: List[int]) -> bool:
        """Check if list1 is subset of list2. O(n + m)"""
        return set(list1).issubset(set(list2))

    def remove_duplicates_preserve_order(self, data: List[int]) -> List[int]:
        """Remove duplicates while preserving order. O(n)"""
        seen = set()
        result = []

        for num in data:
            if num not in seen:
                seen.add(num)
                result.append(num)

        return result
