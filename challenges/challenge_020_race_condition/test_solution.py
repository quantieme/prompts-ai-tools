import pytest
import threading
import time
from solution import ThreadSafeCounter


class TestThreadSafeCounter:
    """Test suite for thread-safe counter."""

    def test_basic_increment(self):
        """Test basic increment operation."""
        counter = ThreadSafeCounter()
        counter.increment()
        assert counter.get_count() == 1

    def test_basic_decrement(self):
        """Test basic decrement operation."""
        counter = ThreadSafeCounter()
        counter.increment()
        counter.increment()
        counter.decrement()
        assert counter.get_count() == 1

    def test_reset(self):
        """Test reset operation."""
        counter = ThreadSafeCounter()
        counter.increment()
        counter.increment()
        counter.reset()
        assert counter.get_count() == 0

    def test_concurrent_increments(self):
        """Test that concurrent increments produce correct result."""
        counter = ThreadSafeCounter()
        num_threads = 10
        increments_per_thread = 1000

        def increment_many():
            for _ in range(increments_per_thread):
                counter.increment()

        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=increment_many)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # Must be exactly correct - no race condition
        expected = num_threads * increments_per_thread
        assert counter.get_count() == expected, f"Expected {expected}, got {counter.get_count()}"

    def test_concurrent_decrements(self):
        """Test that concurrent decrements produce correct result."""
        counter = ThreadSafeCounter()
        num_threads = 10
        decrements_per_thread = 1000

        def decrement_many():
            for _ in range(decrements_per_thread):
                counter.decrement()

        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=decrement_many)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        expected = -(num_threads * decrements_per_thread)
        assert counter.get_count() == expected

    def test_concurrent_mixed_operations(self):
        """Test concurrent mix of increments and decrements."""
        counter = ThreadSafeCounter()
        num_threads = 20
        operations_per_thread = 500

        def increment_many():
            for _ in range(operations_per_thread):
                counter.increment()

        def decrement_many():
            for _ in range(operations_per_thread):
                counter.decrement()

        threads = []

        # Half increment, half decrement
        for i in range(num_threads):
            if i % 2 == 0:
                t = threading.Thread(target=increment_many)
            else:
                t = threading.Thread(target=decrement_many)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # Should cancel out to zero
        assert counter.get_count() == 0

    def test_concurrent_reads(self):
        """Test that concurrent reads don't cause issues."""
        counter = ThreadSafeCounter()
        counter.add(100)

        results = []

        def read_many():
            for _ in range(1000):
                value = counter.get_count()
                results.append(value)

        threads = []
        for _ in range(5):
            t = threading.Thread(target=read_many)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # All reads should return consistent value
        assert all(v == 100 for v in results)

    def test_concurrent_read_write(self):
        """Test concurrent reads and writes."""
        counter = ThreadSafeCounter()
        num_writers = 5
        num_readers = 5
        operations = 500

        def writer():
            for _ in range(operations):
                counter.increment()

        def reader():
            for _ in range(operations):
                counter.get_count()

        threads = []

        for _ in range(num_writers):
            threads.append(threading.Thread(target=writer))

        for _ in range(num_readers):
            threads.append(threading.Thread(target=reader))

        for t in threads:
            t.start()

        for t in threads:
            t.join()

        # Writers should have incremented correctly
        assert counter.get_count() == num_writers * operations

    def test_add_method(self):
        """Test adding arbitrary values."""
        counter = ThreadSafeCounter()
        counter.add(10)
        counter.add(5)
        assert counter.get_count() == 15

    def test_concurrent_add(self):
        """Test concurrent add operations."""
        counter = ThreadSafeCounter()
        num_threads = 10

        def add_value():
            for i in range(100):
                counter.add(i)

        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=add_value)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # Sum of 0..99 is 4950, times 10 threads
        expected = 4950 * num_threads
        assert counter.get_count() == expected

    def test_get_and_reset(self):
        """Test atomic get and reset."""
        counter = ThreadSafeCounter()
        counter.add(42)

        value = counter.get_and_reset()
        assert value == 42
        assert counter.get_count() == 0

    def test_concurrent_get_and_reset(self):
        """Test that get_and_reset is atomic."""
        counter = ThreadSafeCounter()
        num_threads = 10
        increments_per_round = 100

        total_collected = []
        lock = threading.Lock()

        def increment_and_collect():
            for _ in range(10):  # 10 rounds
                # Increment
                for _ in range(increments_per_round):
                    counter.increment()

                time.sleep(0.001)  # Small delay

                # One thread collects
                value = counter.get_and_reset()
                if value > 0:
                    with lock:
                        total_collected.append(value)

        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=increment_and_collect)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # All increments should be accounted for
        total = sum(total_collected) + counter.get_count()
        expected = num_threads * 10 * increments_per_round

        assert total == expected, f"Lost some increments: {total} != {expected}"

    def test_stress_test(self):
        """Stress test with many concurrent operations."""
        counter = ThreadSafeCounter()
        num_threads = 50
        operations = 200

        def mixed_operations():
            for i in range(operations):
                if i % 3 == 0:
                    counter.increment()
                elif i % 3 == 1:
                    counter.decrement()
                else:
                    counter.get_count()

        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=mixed_operations)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        # Net effect: +1 for every 3 operations
        # operations=200: 67 increments, 66 decrements, 67 reads
        # But pattern starts at i=0, so: 67 increments (0,3,6...), 67 decrements (1,4,7...)
        # Actually: i%3==0 gives 67 times, i%3==1 gives 67 times, i%3==2 gives 66 times
        increments = 67
        decrements = 67
        expected = num_threads * (increments - decrements)

        assert counter.get_count() == expected
