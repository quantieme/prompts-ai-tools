import pytest
import time
from solution import DataAnalyzer


class TestDataAnalyzer:
    """Test suite for algorithm optimization."""

    def test_find_duplicates_basic(self):
        """Test finding duplicates."""
        analyzer = DataAnalyzer()

        assert set(analyzer.find_duplicates([1, 2, 3, 2, 4, 3, 5])) == {2, 3}
        assert set(analyzer.find_duplicates([1, 1, 1, 2, 2, 3])) == {1, 2}

    def test_find_duplicates_no_duplicates(self):
        """Test with no duplicates."""
        analyzer = DataAnalyzer()

        assert analyzer.find_duplicates([1, 2, 3, 4, 5]) == []

    def test_find_duplicates_empty(self):
        """Test with empty list."""
        analyzer = DataAnalyzer()

        assert analyzer.find_duplicates([]) == []

    def test_find_duplicates_performance(self):
        """Test performance improvement."""
        analyzer = DataAnalyzer()
        large_data = list(range(500)) * 2  # 1000 elements with duplicates

        start = time.time()
        result = analyzer.find_duplicates(large_data)
        duration = time.time() - start

        assert len(result) == 500
        assert duration < 0.01  # Should be < 10ms

    def test_find_common_elements_basic(self):
        """Test finding common elements."""
        analyzer = DataAnalyzer()

        result = analyzer.find_common_elements([1, 2, 3, 4], [3, 4, 5, 6])
        assert set(result) == {3, 4}

    def test_find_common_elements_no_common(self):
        """Test with no common elements."""
        analyzer = DataAnalyzer()

        assert analyzer.find_common_elements([1, 2, 3], [4, 5, 6]) == []

    def test_find_common_elements_performance(self):
        """Test performance improvement."""
        analyzer = DataAnalyzer()
        list1 = list(range(1000))
        list2 = list(range(500, 1500))

        start = time.time()
        result = analyzer.find_common_elements(list1, list2)
        duration = time.time() - start

        assert len(result) == 500
        assert duration < 0.01  # Should be < 10ms

    def test_count_frequency_basic(self):
        """Test counting frequency."""
        analyzer = DataAnalyzer()

        result = analyzer.count_frequency([1, 2, 2, 3, 3, 3])
        assert result == {1: 1, 2: 2, 3: 3}

    def test_count_frequency_single_element(self):
        """Test with single unique element."""
        analyzer = DataAnalyzer()

        result = analyzer.count_frequency([5, 5, 5, 5])
        assert result == {5: 4}

    def test_count_frequency_performance(self):
        """Test performance improvement."""
        analyzer = DataAnalyzer()
        large_data = [i % 100 for i in range(1000)]

        start = time.time()
        result = analyzer.count_frequency(large_data)
        duration = time.time() - start

        assert len(result) == 100
        assert duration < 0.01  # Should be < 10ms

    def test_find_top_k_frequent(self):
        """Test finding top k frequent elements."""
        analyzer = DataAnalyzer()

        data = [1, 1, 1, 2, 2, 3]
        result = analyzer.find_top_k_frequent(data, 2)

        assert 1 in result
        assert 2 in result
        assert len(result) == 2

    def test_find_pairs_with_sum(self):
        """Test finding pairs that sum to target."""
        analyzer = DataAnalyzer()

        result = analyzer.find_pairs_with_sum([1, 2, 3, 4, 5], 6)
        pairs = set(result)

        assert (1, 5) in pairs
        assert (2, 4) in pairs
        assert len(pairs) == 2

    def test_is_subset(self):
        """Test subset checking."""
        analyzer = DataAnalyzer()

        assert analyzer.is_subset([1, 2], [1, 2, 3, 4]) is True
        assert analyzer.is_subset([1, 5], [1, 2, 3, 4]) is False

    def test_remove_duplicates_preserve_order(self):
        """Test removing duplicates while preserving order."""
        analyzer = DataAnalyzer()

        result = analyzer.remove_duplicates_preserve_order([1, 2, 2, 3, 1, 4])
        assert result == [1, 2, 3, 4]
