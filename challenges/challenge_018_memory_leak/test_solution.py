import pytest
import gc
import sys
from solution import EventLogger


class TestEventLogger:
    """Test suite for memory leak fix."""

    def setup_method(self):
        """Clear instances before each test."""
        EventLogger.clear_instances()
        gc.collect()

    def test_basic_functionality(self):
        """Test basic event logging works."""
        logger = EventLogger("test")
        logger.log_event("event1")
        assert logger.get_events() == ["event1"]

    def test_multiple_events(self):
        """Test logging multiple events."""
        logger = EventLogger("test")
        logger.log_event("event1")
        logger.log_event("event2")
        logger.log_event("event3")

        assert len(logger.get_events()) == 3
        assert logger.get_events() == ["event1", "event2", "event3"]

    def test_no_memory_leak(self):
        """Test that instances can be garbage collected."""
        # Create and delete instances
        for i in range(10):
            logger = EventLogger(f"logger_{i}")
            logger.log_event("test")
            del logger

        gc.collect()  # Force garbage collection

        # Check that instances were garbage collected
        active = EventLogger.get_active_instances()
        assert len(active) == 0, "Memory leak: instances not garbage collected"

    def test_active_instances_tracked(self):
        """Test that active instances are properly tracked."""
        logger1 = EventLogger("logger1")
        logger2 = EventLogger("logger2")
        logger3 = EventLogger("logger3")

        active = EventLogger.get_active_instances()
        assert len(active) == 3

        names = [logger.name for logger in active]
        assert "logger1" in names
        assert "logger2" in names
        assert "logger3" in names

    def test_cleanup_after_deletion(self):
        """Test that deleted instances are removed from tracking."""
        logger = EventLogger("test")
        assert len(EventLogger.get_active_instances()) == 1

        del logger
        gc.collect()

        assert len(EventLogger.get_active_instances()) == 0

    def test_partial_deletion(self):
        """Test that some instances can be deleted while others remain."""
        logger1 = EventLogger("logger1")
        logger2 = EventLogger("logger2")
        logger3 = EventLogger("logger3")

        assert len(EventLogger.get_active_instances()) == 3

        del logger2
        gc.collect()

        active = EventLogger.get_active_instances()
        assert len(active) == 2

        names = [logger.name for logger in active]
        assert "logger1" in names
        assert "logger3" in names
        assert "logger2" not in names

    def test_events_preserved_while_alive(self):
        """Test that events are preserved while instance is alive."""
        logger = EventLogger("test")
        logger.log_event("event1")
        logger.log_event("event2")

        # Even after getting active instances, events should be preserved
        active = EventLogger.get_active_instances()
        assert len(active) == 1
        assert active[0].get_events() == ["event1", "event2"]

    def test_reference_count_behavior(self):
        """Test that weak references don't prevent garbage collection."""
        logger = EventLogger("test")
        initial_refcount = sys.getrefcount(logger)

        # Getting active instances shouldn't increase refcount significantly
        EventLogger.get_active_instances()

        # Refcount should be similar (allowing for some Python internals)
        assert sys.getrefcount(logger) <= initial_refcount + 2

    def test_clear_instances(self):
        """Test that clear_instances removes all references."""
        logger1 = EventLogger("logger1")
        logger2 = EventLogger("logger2")

        assert len(EventLogger.get_active_instances()) == 2

        EventLogger.clear_instances()

        assert len(EventLogger.get_active_instances()) == 0

    def test_large_scale_creation(self):
        """Test memory behavior with many instances."""
        # Create many instances without keeping references
        for i in range(1000):
            logger = EventLogger(f"logger_{i}")
            logger.log_event(f"event_{i}")

        gc.collect()

        # All should be garbage collected
        active = EventLogger.get_active_instances()
        assert len(active) == 0

    def test_mixed_lifecycle(self):
        """Test complex lifecycle scenarios."""
        # Keep some references, delete others
        kept_loggers = []

        for i in range(5):
            logger = EventLogger(f"kept_{i}")
            kept_loggers.append(logger)

        for i in range(5):
            logger = EventLogger(f"temp_{i}")
            logger.log_event("temp")
            # Don't keep reference - should be GC'd

        gc.collect()

        active = EventLogger.get_active_instances()
        assert len(active) == 5  # Only kept loggers remain

        names = [logger.name for logger in active]
        for i in range(5):
            assert f"kept_{i}" in names
