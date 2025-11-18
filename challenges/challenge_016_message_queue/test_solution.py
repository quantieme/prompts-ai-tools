import pytest
from solution import MessageQueue


class TestMessageQueue:
    def test_create_topic(self):
        mq = MessageQueue()
        assert mq.create_topic("news") is True
        assert mq.create_topic("news") is False  # Already exists

    def test_subscribe(self):
        mq = MessageQueue()
        assert mq.subscribe("news", "user1") is False  # Topic doesn't exist
        mq.create_topic("news")
        assert mq.subscribe("news", "user1") is True

    def test_publish_consume(self):
        mq = MessageQueue()
        mq.create_topic("news")
        mq.subscribe("news", "user1")

        msg_id = mq.publish("news", {"title": "Breaking News"})
        assert msg_id > 0

        messages = mq.consume("user1", "news")
        assert len(messages) == 1
        assert messages[0]["title"] == "Breaking News"

    def test_multiple_subscribers(self):
        mq = MessageQueue()
        mq.create_topic("news")
        mq.subscribe("news", "user1")
        mq.subscribe("news", "user2")

        mq.publish("news", {"title": "News 1"})

        # Both should receive
        assert len(mq.consume("user1", "news")) == 1
        assert len(mq.consume("user2", "news")) == 1

    def test_acknowledge(self):
        mq = MessageQueue()
        mq.create_topic("news")
        mq.subscribe("news", "user1")

        msg_id = mq.publish("news", {"title": "News 1"})
        mq.consume("user1", "news")

        assert mq.acknowledge("user1", msg_id) is True

        # After ack, consume should return empty
        assert len(mq.consume("user1", "news")) == 0

    def test_get_stats(self):
        mq = MessageQueue()
        mq.create_topic("news")
        mq.subscribe("news", "user1")
        mq.subscribe("news", "user2")

        mq.publish("news", {"title": "News 1"})
        mq.publish("news", {"title": "News 2"})

        stats = mq.get_stats("news")
        assert stats['total_messages'] == 2
        assert stats['active_subscribers'] == 2
        assert stats['pending_messages'] == 4  # 2 messages × 2 subscribers

    def test_message_ordering(self):
        mq = MessageQueue()
        mq.create_topic("news")
        mq.subscribe("news", "user1")

        mq.publish("news", {"id": 1})
        mq.publish("news", {"id": 2})
        mq.publish("news", {"id": 3})

        messages = mq.consume("user1", "news")
        assert [m['id'] for m in messages] == [1, 2, 3]
