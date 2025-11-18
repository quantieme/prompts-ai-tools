# Challenge 17: Load Balancer

**Difficulty**: Medium
**Category**: System Design

## Problem
Implement a load balancer with round-robin, least-connections, and weighted algorithms.

## Requirements
```python
class LoadBalancer:
    def __init__(self, servers: List[str]):
        """Initialize with server list."""
        pass

    def add_server(self, server: str, weight: int = 1) -> None:
        """Add server with optional weight."""
        pass

    def remove_server(self, server: str) -> bool:
        """Remove server."""
        pass

    def get_server(self, algorithm: str = "round_robin") -> str:
        """Get next server using algorithm: round_robin, least_connections, weighted."""
        pass

    def mark_request_start(self, server: str) -> None:
        """Track active connection."""
        pass

    def mark_request_end(self, server: str) -> None:
        """Release connection."""
        pass
```
