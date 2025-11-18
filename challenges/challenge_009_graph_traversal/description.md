# Challenge 9: Graph Traversal - Find All Paths

**Difficulty**: Medium
**Category**: Algorithms
**Estimated Time**: 20 minutes

## Problem

Implement a graph traversal algorithm that finds all simple paths between two nodes in a directed graph.

## Requirements

Implement a `GraphPathFinder` class with the following methods:

```python
class GraphPathFinder:
    def __init__(self, edges: List[Tuple[int, int]]):
        """
        Initialize graph from edge list.

        Args:
            edges: List of (from_node, to_node) tuples
        """
        pass

    def find_all_paths(self, start: int, end: int) -> List[List[int]]:
        """
        Find all simple paths from start to end node.

        A simple path visits each node at most once.

        Args:
            start: Starting node
            end: Ending node

        Returns:
            List of paths, where each path is a list of node IDs
            Paths should be sorted lexicographically
        """
        pass

    def shortest_path(self, start: int, end: int) -> List[int]:
        """
        Find shortest path from start to end (by number of edges).

        Returns:
            Shortest path, or empty list if no path exists
        """
        pass

    def has_cycle(self) -> bool:
        """
        Check if graph contains any cycles.

        Returns:
            True if graph has at least one cycle
        """
        pass
```

## Example

```python
edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
graph = GraphPathFinder(edges)

# Find all paths from 1 to 5
paths = graph.find_all_paths(1, 5)
# Returns: [[1, 2, 4, 5], [1, 3, 4, 5]]

# Find shortest path
shortest = graph.shortest_path(1, 5)
# Returns: [1, 2, 4, 5] or [1, 3, 4, 5] (both length 4)

# Check for cycles
edges_with_cycle = [(1, 2), (2, 3), (3, 1)]
graph2 = GraphPathFinder(edges_with_cycle)
print(graph2.has_cycle())  # True
```

## Constraints

- Nodes are represented as integers
- Graph can have up to 100 nodes
- No self-loops or duplicate edges
- Graph may be disconnected

## Evaluation Criteria

1. **Correctness**: Finds all valid paths
2. **Edge Cases**: Handles no path, single node, disconnected graph
3. **Efficiency**: Reasonable performance for small graphs
4. **Code Quality**: Clean implementation with proper data structures
