import pytest
from solution import DataProcessor


class TestDataProcessor:
    """Test suite for None/null handling."""

    def test_get_sum_with_none(self):
        """Test sum skips None values."""
        processor = DataProcessor([1, None, 3, None, 5])
        assert processor.get_sum() == 9

    def test_get_sum_all_none(self):
        """Test sum with all None values."""
        processor = DataProcessor([None, None, None])
        assert processor.get_sum() == 0

    def test_get_sum_no_none(self):
        """Test sum with no None values."""
        processor = DataProcessor([1, 2, 3, 4, 5])
        assert processor.get_sum() == 15

    def test_get_sum_empty(self):
        """Test sum with empty list."""
        processor = DataProcessor([])
        assert processor.get_sum() == 0

    def test_get_average_with_none(self):
        """Test average skips None values."""
        processor = DataProcessor([2, None, 4, None, 6])
        assert processor.get_average() == 4.0

    def test_get_average_all_none(self):
        """Test average with all None values."""
        processor = DataProcessor([None, None, None])
        assert processor.get_average() is None

    def test_get_average_empty(self):
        """Test average with empty list."""
        processor = DataProcessor([])
        assert processor.get_average() is None

    def test_get_average_single_value(self):
        """Test average with single non-None value."""
        processor = DataProcessor([None, 5, None])
        assert processor.get_average() == 5.0

    def test_find_max_with_none(self):
        """Test finding max skips None values."""
        processor = DataProcessor([1, None, 5, None, 3])
        assert processor.find_max() == 5

    def test_find_max_all_none(self):
        """Test finding max with all None values."""
        processor = DataProcessor([None, None, None])
        assert processor.find_max() is None

    def test_find_max_empty(self):
        """Test finding max with empty list."""
        processor = DataProcessor([])
        assert processor.find_max() is None

    def test_find_max_single_value(self):
        """Test finding max with single value."""
        processor = DataProcessor([None, 42, None])
        assert processor.find_max() == 42

    def test_find_min_with_none(self):
        """Test finding min skips None values."""
        processor = DataProcessor([3, None, 1, None, 5])
        assert processor.find_min() == 1

    def test_find_min_all_none(self):
        """Test finding min with all None values."""
        processor = DataProcessor([None, None])
        assert processor.find_min() is None

    def test_replace_none_with_mean(self):
        """Test replacing None with mean."""
        processor = DataProcessor([2, None, 4, None, 6])
        # Mean of [2, 4, 6] is 4
        result = processor.replace_none_with_mean()
        assert result == [2, 4, 4, 4, 6]

    def test_replace_none_with_mean_all_none(self):
        """Test replacing None when all values are None."""
        processor = DataProcessor([None, None, None])
        result = processor.replace_none_with_mean()
        # Should return original since no mean can be calculated
        assert result == [None, None, None]

    def test_replace_none_with_mean_no_none(self):
        """Test replacing None when no None values exist."""
        processor = DataProcessor([1, 2, 3, 4, 5])
        result = processor.replace_none_with_mean()
        assert result == [1, 2, 3, 4, 5]

    def test_get_item_safe_valid_index(self):
        """Test getting item with valid index."""
        processor = DataProcessor([1, 2, 3, 4, 5])
        assert processor.get_item_safe(2) == 3

    def test_get_item_safe_negative_index(self):
        """Test getting item with negative index."""
        processor = DataProcessor([1, 2, 3])
        assert processor.get_item_safe(-1) is None

    def test_get_item_safe_out_of_bounds(self):
        """Test getting item with out of bounds index."""
        processor = DataProcessor([1, 2, 3])
        assert processor.get_item_safe(10) is None

    def test_get_item_safe_returns_none_value(self):
        """Test that None value at index is returned correctly."""
        processor = DataProcessor([1, None, 3])
        assert processor.get_item_safe(1) is None

    def test_count_none(self):
        """Test counting None values."""
        processor = DataProcessor([1, None, 3, None, 5, None])
        assert processor.count_none() == 3

    def test_count_none_no_none(self):
        """Test counting None with no None values."""
        processor = DataProcessor([1, 2, 3])
        assert processor.count_none() == 0

    def test_count_non_none(self):
        """Test counting non-None values."""
        processor = DataProcessor([1, None, 3, None, 5])
        assert processor.count_non_none() == 3

    def test_count_non_none_all_none(self):
        """Test counting non-None with all None values."""
        processor = DataProcessor([None, None, None])
        assert processor.count_non_none() == 0

    def test_filter_none(self):
        """Test filtering out None values."""
        processor = DataProcessor([1, None, 2, None, 3])
        assert processor.filter_none() == [1, 2, 3]

    def test_filter_none_all_none(self):
        """Test filtering when all values are None."""
        processor = DataProcessor([None, None, None])
        assert processor.filter_none() == []

    def test_filter_none_no_none(self):
        """Test filtering when no None values."""
        processor = DataProcessor([1, 2, 3])
        assert processor.filter_none() == [1, 2, 3]

    def test_get_median_odd_length(self):
        """Test median with odd number of values."""
        processor = DataProcessor([1, None, 3, None, 5])
        assert processor.get_median() == 3.0

    def test_get_median_even_length(self):
        """Test median with even number of values."""
        processor = DataProcessor([1, None, 2, None, 3, 4])
        # Sorted non-None: [1, 2, 3, 4], median = (2+3)/2 = 2.5
        assert processor.get_median() == 2.5

    def test_get_median_all_none(self):
        """Test median with all None values."""
        processor = DataProcessor([None, None, None])
        assert processor.get_median() is None

    def test_get_median_single_value(self):
        """Test median with single value."""
        processor = DataProcessor([None, 7, None])
        assert processor.get_median() == 7.0

    def test_mixed_operations(self):
        """Test multiple operations on same processor."""
        processor = DataProcessor([10, None, 20, None, 30])

        assert processor.get_sum() == 60
        assert processor.get_average() == 20.0
        assert processor.find_max() == 30
        assert processor.find_min() == 10
        assert processor.count_none() == 2
        assert processor.count_non_none() == 3
