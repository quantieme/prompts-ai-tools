# Challenge 18: Fix Memory Leak

**Difficulty**: Medium
**Category**: Debugging

## Problem
The provided EventLogger class has a memory leak. Find and fix it.

## Buggy Code
```python
class EventLogger:
    _instances = []

    def __init__(self, name: str):
        self.name = name
        self.events = []
        EventLogger._instances.append(self)

    def log_event(self, event: str):
        self.events.append(event)

    def get_events(self):
        return self.events
```

## Requirements
Fix the memory leak so instances can be garbage collected when no longer referenced.

## Hints
- The _instances list keeps growing
- Objects are never removed from _instances
- Use weak references or implement cleanup
