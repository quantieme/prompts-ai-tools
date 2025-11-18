# Challenge 16: In-Memory Message Queue

**Difficulty**: Medium
**Category**: System Design
**Estimated Time**: 25 minutes

## Problem

Implement a publish-subscribe message queue with topics, subscribers, and message persistence.

## Requirements

```python
class MessageQueue:
    def __init__(self):
        """Initialize message queue."""
        pass

    def create_topic(self, topic: str) -> bool:
        """Create a new topic. Return False if exists."""
        pass

    def subscribe(self, topic: str, subscriber_id: str) -> bool:
        """Subscribe to topic. Return False if topic doesn't exist."""
        pass

    def publish(self, topic: str, message: dict) -> int:
        """Publish message to topic. Return message ID, -1 if topic doesn't exist."""
        pass

    def consume(self, subscriber_id: str, topic: str) -> list:
        """Get unread messages for subscriber. Return empty list if none."""
        pass

    def acknowledge(self, subscriber_id: str, message_id: int) -> bool:
        """Mark message as read."""
        pass

    def get_stats(self, topic: str) -> dict:
        """Get stats: total_messages, active_subscribers, pending_messages."""
        pass
```

## Evaluation Criteria
1. Correct pub-sub pattern
2. Message ordering preserved
3. Multiple subscribers per topic
4. Acknowledgment tracking
