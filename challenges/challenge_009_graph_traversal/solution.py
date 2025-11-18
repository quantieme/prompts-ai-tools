from typing import List, Tuple, Set, Dict
from collections import defaultdict, deque


class GraphPathFinder:
    def __init__(self, edges: List[Tuple[int, int]]):
        """Initialize graph from edge list."""
        self.graph = defaultdict(list)
        self.nodes = set()

        for from_node, to_node in edges:
            self.graph[from_node].append(to_node)
            self.nodes.add(from_node)
            self.nodes.add(to_node)

    def find_all_paths(self, start: int, end: int) -> List[List[int]]:
        """Find all simple paths from start to end node."""
        if start not in self.nodes or end not in self.nodes:
            return []

        all_paths = []
        current_path = [start]
        visited = {start}

        self._dfs_all_paths(start, end, visited, current_path, all_paths)

        # Sort paths lexicographically
        all_paths.sort()
        return all_paths

    def _dfs_all_paths(
        self,
        current: int,
        end: int,
        visited: Set[int],
        path: List[int],
        all_paths: List[List[int]]
    ):
        """DFS helper to find all paths."""
        if current == end:
            all_paths.append(path.copy())
            return

        for neighbor in self.graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                path.append(neighbor)

                self._dfs_all_paths(neighbor, end, visited, path, all_paths)

                # Backtrack
                path.pop()
                visited.remove(neighbor)

    def shortest_path(self, start: int, end: int) -> List[int]:
        """Find shortest path from start to end (BFS)."""
        if start not in self.nodes or end not in self.nodes:
            return []

        if start == end:
            return [start]

        queue = deque([(start, [start])])
        visited = {start}

        while queue:
            current, path = queue.popleft()

            for neighbor in self.graph[current]:
                if neighbor == end:
                    return path + [neighbor]

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        return []

    def has_cycle(self) -> bool:
        """Check if graph contains any cycles using DFS."""
        visited = set()
        rec_stack = set()

        for node in self.nodes:
            if node not in visited:
                if self._has_cycle_dfs(node, visited, rec_stack):
                    return True

        return False

    def _has_cycle_dfs(self, node: int, visited: Set[int], rec_stack: Set[int]) -> bool:
        """DFS helper for cycle detection."""
        visited.add(node)
        rec_stack.add(node)

        for neighbor in self.graph[node]:
            if neighbor not in visited:
                if self._has_cycle_dfs(neighbor, visited, rec_stack):
                    return True
            elif neighbor in rec_stack:
                return True

        rec_stack.remove(node)
        return False
