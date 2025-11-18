from collections import defaultdict, deque
from typing import Dict, List, Set
import threading


class MessageQueue:
    def __init__(self):
        self.topics = {}  # topic -> list of messages
        self.subscribers = defaultdict(set)  # topic -> set of subscriber_ids
        self.subscriber_offsets = defaultdict(lambda: defaultdict(int))  # subscriber -> topic -> offset
        self.message_counter = 0
        self.lock = threading.Lock()

    def create_topic(self, topic: str) -> bool:
        with self.lock:
            if topic in self.topics:
                return False
            self.topics[topic] = []
            return True

    def subscribe(self, topic: str, subscriber_id: str) -> bool:
        with self.lock:
            if topic not in self.topics:
                return False
            self.subscribers[topic].add(subscriber_id)
            return True

    def publish(self, topic: str, message: dict) -> int:
        with self.lock:
            if topic not in self.topics:
                return -1

            self.message_counter += 1
            message_id = self.message_counter

            self.topics[topic].append({
                'id': message_id,
                'data': message,
                'timestamp': self.message_counter
            })

            return message_id

    def consume(self, subscriber_id: str, topic: str) -> list:
        with self.lock:
            if topic not in self.topics:
                return []

            offset = self.subscriber_offsets[subscriber_id][topic]
            messages = self.topics[topic][offset:]

            return [msg['data'] for msg in messages]

    def acknowledge(self, subscriber_id: str, message_id: int) -> bool:
        with self.lock:
            # Find topic and message
            for topic, messages in self.topics.items():
                for idx, msg in enumerate(messages):
                    if msg['id'] == message_id:
                        # Update offset to next message
                        if idx + 1 > self.subscriber_offsets[subscriber_id][topic]:
                            self.subscriber_offsets[subscriber_id][topic] = idx + 1
                        return True
            return False

    def get_stats(self, topic: str) -> dict:
        with self.lock:
            if topic not in self.topics:
                return {'total_messages': 0, 'active_subscribers': 0, 'pending_messages': 0}

            total = len(self.topics[topic])
            active = len(self.subscribers[topic])

            # Calculate pending (unread) messages across all subscribers
            pending = 0
            for sub_id in self.subscribers[topic]:
                offset = self.subscriber_offsets[sub_id][topic]
                pending += max(0, total - offset)

            return {
                'total_messages': total,
                'active_subscribers': active,
                'pending_messages': pending
            }
