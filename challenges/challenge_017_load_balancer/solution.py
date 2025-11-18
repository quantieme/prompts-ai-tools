from collections import defaultdict
from typing import List


class LoadBalancer:
    def __init__(self, servers: List[str]):
        self.servers = servers.copy()
        self.weights = {s: 1 for s in servers}
        self.connections = defaultdict(int)
        self.round_robin_index = 0

    def add_server(self, server: str, weight: int = 1) -> None:
        if server not in self.servers:
            self.servers.append(server)
            self.weights[server] = weight

    def remove_server(self, server: str) -> bool:
        if server in self.servers:
            self.servers.remove(server)
            del self.weights[server]
            return True
        return False

    def get_server(self, algorithm: str = "round_robin") -> str:
        if not self.servers:
            return None

        if algorithm == "round_robin":
            server = self.servers[self.round_robin_index]
            self.round_robin_index = (self.round_robin_index + 1) % len(self.servers)
            return server

        elif algorithm == "least_connections":
            return min(self.servers, key=lambda s: self.connections[s])

        elif algorithm == "weighted":
            # Weighted round robin
            total_weight = sum(self.weights[s] for s in self.servers)
            import random
            rand = random.randint(1, total_weight)
            cumulative = 0
            for server in self.servers:
                cumulative += self.weights[server]
                if rand <= cumulative:
                    return server

        return self.servers[0]

    def mark_request_start(self, server: str) -> None:
        self.connections[server] += 1

    def mark_request_end(self, server: str) -> None:
        self.connections[server] = max(0, self.connections[server] - 1)
