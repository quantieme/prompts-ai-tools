import pytest
from solution import ArrayProcessor


class TestArrayProcessor:
    """Test suite for off-by-one error fixes."""

    def test_get_slice_basic(self):
        """Test inclusive slice."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_slice(1, 3) == [2, 3, 4]

    def test_get_slice_single_element(self):
        """Test slice of single element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_slice(2, 2) == [3]

    def test_get_slice_full_array(self):
        """Test slice of entire array."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_slice(0, 4) == [1, 2, 3, 4, 5]

    def test_get_slice_first_two(self):
        """Test slice of first two elements."""
        processor = ArrayProcessor([10, 20, 30, 40])
        assert processor.get_slice(0, 1) == [10, 20]

    def test_find_index_first_element(self):
        """Test finding first element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.find_index(1) == 0

    def test_find_index_middle_element(self):
        """Test finding middle element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.find_index(3) == 2

    def test_find_index_last_element(self):
        """Test finding last element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.find_index(5) == 4

    def test_find_index_not_found(self):
        """Test finding non-existent element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.find_index(10) == -1

    def test_find_index_empty_array(self):
        """Test finding in empty array."""
        processor = ArrayProcessor([])
        assert processor.find_index(1) == -1

    def test_get_last_n_basic(self):
        """Test getting last n elements."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_last_n(2) == [4, 5]

    def test_get_last_n_one(self):
        """Test getting last one element."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_last_n(1) == [5]

    def test_get_last_n_all(self):
        """Test getting all elements."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_last_n(5) == [1, 2, 3, 4, 5]

    def test_get_last_n_zero(self):
        """Test getting zero elements."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.get_last_n(0) == []

    def test_get_last_n_exceeds_length(self):
        """Test n greater than array length."""
        processor = ArrayProcessor([1, 2, 3])
        result = processor.get_last_n(5)
        # Should return all available elements
        assert result == [1, 2, 3]

    def test_remove_duplicates_in_range_basic(self):
        """Test removing duplicates in range."""
        processor = ArrayProcessor([1, 2, 2, 3, 3, 3, 4])
        result = processor.remove_duplicates_in_range(1, 5)
        assert result == [2, 3]

    def test_remove_duplicates_in_range_inclusive(self):
        """Test that end index is inclusive."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        result = processor.remove_duplicates_in_range(0, 2)
        assert result == [1, 2, 3]  # Includes index 2

    def test_remove_duplicates_full_range(self):
        """Test removing duplicates from entire array."""
        processor = ArrayProcessor([1, 1, 2, 2, 3, 3])
        result = processor.remove_duplicates_in_range(0, 5)
        assert result == [1, 2, 3]

    def test_remove_duplicates_single_element_range(self):
        """Test single element range."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        result = processor.remove_duplicates_in_range(2, 2)
        assert result == [3]

    def test_is_sorted_ascending_true(self):
        """Test sorted array."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        assert processor.is_sorted_ascending() is True

    def test_is_sorted_ascending_false(self):
        """Test unsorted array."""
        processor = ArrayProcessor([1, 3, 2, 4, 5])
        assert processor.is_sorted_ascending() is False

    def test_is_sorted_single_element(self):
        """Test single element array."""
        processor = ArrayProcessor([5])
        assert processor.is_sorted_ascending() is True

    def test_is_sorted_empty(self):
        """Test empty array."""
        processor = ArrayProcessor([])
        assert processor.is_sorted_ascending() is True

    def test_is_sorted_two_elements_sorted(self):
        """Test two element sorted array."""
        processor = ArrayProcessor([1, 2])
        assert processor.is_sorted_ascending() is True

    def test_is_sorted_two_elements_unsorted(self):
        """Test two element unsorted array."""
        processor = ArrayProcessor([2, 1])
        assert processor.is_sorted_ascending() is False

    def test_is_sorted_duplicates(self):
        """Test sorted array with duplicates."""
        processor = ArrayProcessor([1, 2, 2, 3, 3, 4])
        assert processor.is_sorted_ascending() is True

    def test_count_in_range(self):
        """Test counting value in range."""
        processor = ArrayProcessor([1, 2, 2, 3, 2, 4, 2])
        count = processor.count_in_range(1, 4, 2)
        assert count == 3  # Indices 1, 2, 4

    def test_count_in_range_inclusive(self):
        """Test that range is inclusive on both ends."""
        processor = ArrayProcessor([5, 1, 2, 3, 5])
        count = processor.count_in_range(0, 4, 5)
        assert count == 2  # Includes both index 0 and 4

    def test_swap_adjacent_pairs_even_length(self):
        """Test swapping pairs in even-length array."""
        processor = ArrayProcessor([1, 2, 3, 4, 5, 6])
        result = processor.swap_adjacent_pairs()
        assert result == [2, 1, 4, 3, 6, 5]

    def test_swap_adjacent_pairs_odd_length(self):
        """Test swapping pairs in odd-length array."""
        processor = ArrayProcessor([1, 2, 3, 4, 5])
        result = processor.swap_adjacent_pairs()
        assert result == [2, 1, 4, 3, 5]  # Last element stays

    def test_swap_adjacent_pairs_single(self):
        """Test swapping with single element."""
        processor = ArrayProcessor([1])
        result = processor.swap_adjacent_pairs()
        assert result == [1]

    def test_swap_adjacent_pairs_two_elements(self):
        """Test swapping with two elements."""
        processor = ArrayProcessor([1, 2])
        result = processor.swap_adjacent_pairs()
        assert result == [2, 1]
