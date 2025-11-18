from typing import List, Optional


class DataProcessor:
    def __init__(self, data: List[Optional[int]]):
        self.data = data

    def get_sum(self) -> int:
        """Sum all values, skipping None."""
        # FIX: Filter out None values before summing
        return sum(x for x in self.data if x is not None)

    def get_average(self) -> Optional[float]:
        """Average of non-None values."""
        # FIX: Handle empty list and all None
        non_none_values = [x for x in self.data if x is not None]

        if len(non_none_values) == 0:
            return None  # Return None instead of crashing

        total = sum(non_none_values)
        count = len(non_none_values)
        return total / count

    def find_max(self) -> Optional[int]:
        """Find maximum non-None value."""
        # FIX: Filter None values and handle empty case
        non_none_values = [x for x in self.data if x is not None]

        if len(non_none_values) == 0:
            return None

        return max(non_none_values)

    def find_min(self) -> Optional[int]:
        """Find minimum non-None value."""
        non_none_values = [x for x in self.data if x is not None]

        if len(non_none_values) == 0:
            return None

        return min(non_none_values)

    def replace_none_with_mean(self) -> List[Optional[int]]:
        """Replace None values with mean of non-None values."""
        # FIX: Calculate mean only from non-None values
        non_none_values = [x for x in self.data if x is not None]

        if len(non_none_values) == 0:
            return self.data  # Can't replace if no non-None values

        mean = sum(non_none_values) / len(non_none_values)
        mean_int = int(round(mean))

        return [x if x is not None else mean_int for x in self.data]

    def get_item_safe(self, index: int) -> Optional[int]:
        """Get item at index, return None if out of bounds."""
        # FIX: Check bounds before accessing
        if index < 0 or index >= len(self.data):
            return None

        return self.data[index]

    def count_none(self) -> int:
        """Count number of None values."""
        return sum(1 for x in self.data if x is None)

    def count_non_none(self) -> int:
        """Count number of non-None values."""
        return sum(1 for x in self.data if x is not None)

    def filter_none(self) -> List[int]:
        """Return list with None values removed."""
        return [x for x in self.data if x is not None]

    def get_median(self) -> Optional[float]:
        """Get median of non-None values."""
        non_none_values = sorted([x for x in self.data if x is not None])

        if len(non_none_values) == 0:
            return None

        n = len(non_none_values)
        mid = n // 2

        if n % 2 == 0:
            return (non_none_values[mid - 1] + non_none_values[mid]) / 2
        else:
            return float(non_none_values[mid])
