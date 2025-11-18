import weakref


class EventLogger:
    _instances = []

    def __init__(self, name: str):
        self.name = name
        self.events = []
        # FIX: Use weak reference instead of strong reference
        EventLogger._instances.append(weakref.ref(self))

    def log_event(self, event: str):
        self.events.append(event)

    def get_events(self):
        return self.events

    @classmethod
    def get_active_instances(cls):
        """Get currently alive instances."""
        # Clean up dead references
        cls._instances = [ref for ref in cls._instances if ref() is not None]
        return [ref() for ref in cls._instances]

    @classmethod
    def clear_instances(cls):
        """Clear all instance references."""
        cls._instances.clear()
