import pytest
from solution import LoadBalancer


class TestLoadBalancer:
    def test_round_robin(self):
        lb = LoadBalancer(["server1", "server2", "server3"])
        assert lb.get_server("round_robin") == "server1"
        assert lb.get_server("round_robin") == "server2"
        assert lb.get_server("round_robin") == "server3"
        assert lb.get_server("round_robin") == "server1"  # Wraps around

    def test_least_connections(self):
        lb = LoadBalancer(["server1", "server2"])
        lb.mark_request_start("server1")
        lb.mark_request_start("server1")
        lb.mark_request_start("server2")

        # server2 has fewer connections
        assert lb.get_server("least_connections") == "server2"

    def test_add_remove_server(self):
        lb = LoadBalancer(["server1"])
        lb.add_server("server2")
        assert "server2" in lb.servers

        assert lb.remove_server("server2") is True
        assert "server2" not in lb.servers

    def test_connection_tracking(self):
        lb = LoadBalancer(["server1"])
        lb.mark_request_start("server1")
        assert lb.connections["server1"] == 1

        lb.mark_request_end("server1")
        assert lb.connections["server1"] == 0

    def test_weighted_distribution(self):
        lb = LoadBalancer(["server1", "server2"])
        lb.weights = {"server1": 3, "server2": 1}

        # Run multiple times to test distribution
        results = [lb.get_server("weighted") for _ in range(100)]
        server1_count = results.count("server1")

        # server1 should get ~75% (3/4) of requests
        assert server1_count > 60  # Allow some variance
