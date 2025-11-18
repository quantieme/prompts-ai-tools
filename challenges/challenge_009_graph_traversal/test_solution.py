import pytest
from solution import GraphPathFinder


class TestGraphPathFinder:
    """Test suite for graph traversal."""

    def test_basic_path(self):
        """Test finding path in simple graph."""
        edges = [(1, 2), (2, 3), (3, 4)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 4)
        assert paths == [[1, 2, 3, 4]]

    def test_multiple_paths(self):
        """Test finding multiple paths."""
        edges = [(1, 2), (1, 3), (2, 4), (3, 4)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 4)
        assert len(paths) == 2
        assert [1, 2, 4] in paths
        assert [1, 3, 4] in paths

    def test_no_path(self):
        """Test when no path exists."""
        edges = [(1, 2), (3, 4)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 4)
        assert paths == []

    def test_single_node_path(self):
        """Test path from node to itself."""
        edges = [(1, 2)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 1)
        assert paths == [[1]]

    def test_complex_graph(self):
        """Test complex graph with many paths."""
        edges = [
            (1, 2), (1, 3), (1, 4),
            (2, 5), (3, 5), (4, 5),
            (5, 6)
        ]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 6)
        assert len(paths) == 3
        assert [1, 2, 5, 6] in paths
        assert [1, 3, 5, 6] in paths
        assert [1, 4, 5, 6] in paths

    def test_shortest_path_basic(self):
        """Test shortest path in simple graph."""
        edges = [(1, 2), (2, 3), (1, 3)]
        graph = GraphPathFinder(edges)

        shortest = graph.shortest_path(1, 3)
        assert len(shortest) == 2
        assert shortest == [1, 3]

    def test_shortest_path_no_path(self):
        """Test shortest path when no path exists."""
        edges = [(1, 2), (3, 4)]
        graph = GraphPathFinder(edges)

        shortest = graph.shortest_path(1, 4)
        assert shortest == []

    def test_has_cycle_true(self):
        """Test cycle detection when cycle exists."""
        edges = [(1, 2), (2, 3), (3, 1)]
        graph = GraphPathFinder(edges)

        assert graph.has_cycle() is True

    def test_has_cycle_false(self):
        """Test cycle detection when no cycle."""
        edges = [(1, 2), (2, 3), (3, 4)]
        graph = GraphPathFinder(edges)

        assert graph.has_cycle() is False

    def test_self_cycle(self):
        """Test detection of self-referencing cycle."""
        edges = [(1, 2), (2, 2)]  # 2 points to itself
        graph = GraphPathFinder(edges)

        assert graph.has_cycle() is True

    def test_disconnected_graph(self):
        """Test handling disconnected graph components."""
        edges = [(1, 2), (2, 3), (4, 5), (5, 6)]
        graph = GraphPathFinder(edges)

        paths_1_3 = graph.find_all_paths(1, 3)
        assert paths_1_3 == [[1, 2, 3]]

        paths_1_6 = graph.find_all_paths(1, 6)
        assert paths_1_6 == []

    def test_nonexistent_nodes(self):
        """Test querying paths with nonexistent nodes."""
        edges = [(1, 2), (2, 3)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 99)
        assert paths == []

        shortest = graph.shortest_path(99, 1)
        assert shortest == []

    def test_lexicographic_sorting(self):
        """Test that paths are sorted lexicographically."""
        edges = [(1, 2), (1, 3), (2, 4), (3, 4)]
        graph = GraphPathFinder(edges)

        paths = graph.find_all_paths(1, 4)
        assert paths == [[1, 2, 4], [1, 3, 4]]  # Sorted order
