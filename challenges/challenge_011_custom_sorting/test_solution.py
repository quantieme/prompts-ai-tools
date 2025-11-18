import pytest
from solution import MultiSorter


class TestMultiSorter:
    """Test suite for multi-criteria sorting."""

    def test_sort_by_single_field(self):
        """Test sorting by single field."""
        data = [
            {"name": "Charlie", "age": 30},
            {"name": "Alice", "age": 25},
            {"name": "Bob", "age": 35}
        ]
        sorter = MultiSorter(data)

        result = sorter.sort_by_fields(["age"])
        assert result[0]["name"] == "Alice"
        assert result[1]["name"] == "Charlie"
        assert result[2]["name"] == "Bob"

    def test_sort_by_multiple_fields(self):
        """Test sorting by multiple fields."""
        data = [
            {"name": "Alice", "age": 30, "score": 95},
            {"name": "Bob", "age": 25, "score": 95},
            {"name": "Charlie", "age": 30, "score": 87},
        ]
        sorter = MultiSorter(data)

        # Sort by score, then by name
        result = sorter.sort_by_fields(["score", "name"])
        assert result[0]["name"] == "Charlie"  # score 87
        assert result[1]["name"] == "Alice"   # score 95, name Alice
        assert result[2]["name"] == "Bob"     # score 95, name Bob

    def test_sort_descending(self):
        """Test sorting in descending order."""
        data = [
            {"name": "Alice", "score": 85},
            {"name": "Bob", "score": 95},
            {"name": "Charlie", "score": 75}
        ]
        sorter = MultiSorter(data)

        result = sorter.sort_by_fields(["score"], descending=True)
        assert result[0]["score"] == 95
        assert result[1]["score"] == 85
        assert result[2]["score"] == 75

    def test_sort_by_custom_function(self):
        """Test sorting with custom key function."""
        data = [
            {"name": "Alice", "age": 30, "score": 95},
            {"name": "Bob", "age": 25, "score": 90},
            {"name": "Charlie", "age": 30, "score": 100}
        ]
        sorter = MultiSorter(data)

        # Sort by age ascending, then score descending
        result = sorter.sort_by_custom(lambda x: (x['age'], -x['score']))
        assert result[0]["name"] == "Bob"      # age 25
        assert result[1]["name"] == "Charlie"  # age 30, score 100
        assert result[2]["name"] == "Alice"    # age 30, score 95

    def test_stable_sort_maintains_order(self):
        """Test that stable sort maintains relative order."""
        data = [
            {"name": "Alice", "group": "A", "id": 1},
            {"name": "Bob", "group": "B", "id": 2},
            {"name": "Charlie", "group": "A", "id": 3},
            {"name": "David", "group": "B", "id": 4}
        ]
        sorter = MultiSorter(data)

        # Stable sort by group should maintain order of equal elements
        result = sorter.stable_sort("group")

        # Check groups are sorted
        assert result[0]["group"] == "A"
        assert result[1]["group"] == "A"
        assert result[2]["group"] == "B"
        assert result[3]["group"] == "B"

        # Check original order maintained within each group
        assert result[0]["id"] == 1  # Alice before Charlie
        assert result[1]["id"] == 3
        assert result[2]["id"] == 2  # Bob before David
        assert result[3]["id"] == 4

    def test_top_k_basic(self):
        """Test getting top K items."""
        data = [
            {"name": "Alice", "score": 95},
            {"name": "Bob", "score": 85},
            {"name": "Charlie", "score": 90},
            {"name": "David", "score": 100}
        ]
        sorter = MultiSorter(data)

        top_2 = sorter.top_k("score", 2)
        assert len(top_2) == 2
        assert top_2[0]["score"] == 100
        assert top_2[1]["score"] == 95

    def test_top_k_all_items(self):
        """Test top K when K equals data length."""
        data = [
            {"name": "Alice", "score": 95},
            {"name": "Bob", "score": 85}
        ]
        sorter = MultiSorter(data)

        top_all = sorter.top_k("score", 5)  # K > len(data)
        assert len(top_all) == 2

    def test_top_k_single_item(self):
        """Test getting single top item."""
        data = [
            {"name": "Alice", "score": 95},
            {"name": "Bob", "score": 85},
            {"name": "Charlie", "score": 90}
        ]
        sorter = MultiSorter(data)

        top_1 = sorter.top_k("score", 1)
        assert len(top_1) == 1
        assert top_1[0]["name"] == "Alice"

    def test_empty_data(self):
        """Test handling empty data."""
        sorter = MultiSorter([])

        assert sorter.sort_by_fields(["name"]) == []
        assert sorter.sort_by_custom(lambda x: x) == []
        assert sorter.stable_sort("name") == []
        assert sorter.top_k("score", 5) == []

    def test_single_item(self):
        """Test sorting single item."""
        data = [{"name": "Alice", "score": 95}]
        sorter = MultiSorter(data)

        result = sorter.sort_by_fields(["score"])
        assert len(result) == 1
        assert result[0]["name"] == "Alice"

    def test_sorting_preserves_original(self):
        """Test that sorting doesn't modify original data."""
        original_data = [
            {"name": "Charlie", "score": 75},
            {"name": "Alice", "score": 95},
            {"name": "Bob", "score": 85}
        ]
        sorter = MultiSorter(original_data)

        sorted_result = sorter.sort_by_fields(["score"])

        # Original should be unchanged
        assert original_data[0]["name"] == "Charlie"

        # Sorted should be different
        assert sorted_result[0]["name"] == "Charlie"
        assert sorted_result[1]["name"] == "Bob"
        assert sorted_result[2]["name"] == "Alice"

    def test_mixed_data_types(self):
        """Test sorting with mixed numeric types."""
        data = [
            {"name": "Alice", "value": 3.14},
            {"name": "Bob", "value": 2},
            {"name": "Charlie", "value": 5.5}
        ]
        sorter = MultiSorter(data)

        result = sorter.sort_by_fields(["value"])
        assert result[0]["name"] == "Bob"
        assert result[1]["name"] == "Alice"
        assert result[2]["name"] == "Charlie"

    def test_string_sorting(self):
        """Test alphabetical sorting of strings."""
        data = [
            {"fruit": "banana"},
            {"fruit": "apple"},
            {"fruit": "cherry"}
        ]
        sorter = MultiSorter(data)

        result = sorter.sort_by_fields(["fruit"])
        assert result[0]["fruit"] == "apple"
        assert result[1]["fruit"] == "banana"
        assert result[2]["fruit"] == "cherry"
