from typing import List


class ArrayProcessor:
    def __init__(self, data: List[int]):
        self.data = data

    def get_slice(self, start: int, end: int) -> List[int]:
        """Get slice from start (inclusive) to end (inclusive)."""
        # FIX: Add 1 to end to make it inclusive
        return self.data[start:end + 1]

    def find_index(self, value: int) -> int:
        """Find first index of value, return -1 if not found."""
        # FIX: Start from 0, not 1
        for i in range(0, len(self.data)):
            if self.data[i] == value:
                return i
        return -1

    def get_last_n(self, n: int) -> List[int]:
        """Get last n elements."""
        # FIX: Remove the -1
        if n <= 0:
            return []
        return self.data[len(self.data) - n:]

    def remove_duplicates_in_range(self, start: int, end: int) -> List[int]:
        """Remove duplicates in range [start, end] inclusive."""
        # FIX: Add 1 to end to make it inclusive
        seen = set()
        result = []

        for i in range(start, end + 1):
            if i < len(self.data) and self.data[i] not in seen:
                seen.add(self.data[i])
                result.append(self.data[i])

        return result

    def is_sorted_ascending(self) -> bool:
        """Check if array is sorted in ascending order."""
        # FIX: Stop at len(self.data) - 1 to avoid IndexError
        if len(self.data) <= 1:
            return True

        for i in range(len(self.data) - 1):
            if self.data[i] > self.data[i + 1]:
                return False
        return True

    def count_in_range(self, start: int, end: int, value: int) -> int:
        """Count occurrences of value in range [start, end] inclusive."""
        count = 0
        for i in range(start, end + 1):
            if i < len(self.data) and self.data[i] == value:
                count += 1
        return count

    def swap_adjacent_pairs(self) -> List[int]:
        """Swap adjacent pairs of elements. If odd length, last element stays."""
        result = self.data.copy()

        for i in range(0, len(result) - 1, 2):
            result[i], result[i + 1] = result[i + 1], result[i]

        return result
