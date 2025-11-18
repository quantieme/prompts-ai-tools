from collections import defaultdict, OrderedDict


class LFUCache:
    def __init__(self, capacity: int):
        """Initialize LFU cache with given capacity."""
        self.capacity = capacity
        self.min_freq = 0

        # key -> (value, frequency)
        self.key_value_freq = {}

        # frequency -> OrderedDict of keys (for LRU within same frequency)
        self.freq_keys = defaultdict(OrderedDict)

        # Statistics
        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def get(self, key: int) -> int:
        """Get value for key, updating frequency."""
        if key not in self.key_value_freq:
            self.misses += 1
            return -1

        # Update frequency
        value, freq = self.key_value_freq[key]
        self._update_freq(key, value, freq)

        self.hits += 1
        return value

    def put(self, key: int, value: int) -> None:
        """Insert or update key-value pair."""
        if self.capacity <= 0:
            return

        # Update existing key
        if key in self.key_value_freq:
            _, freq = self.key_value_freq[key]
            self._update_freq(key, value, freq)
            return

        # Check capacity
        if len(self.key_value_freq) >= self.capacity:
            self._evict()

        # Insert new key
        self.key_value_freq[key] = (value, 1)
        self.freq_keys[1][key] = None
        self.min_freq = 1

    def _update_freq(self, key: int, value: int, old_freq: int) -> None:
        """Update frequency of a key."""
        new_freq = old_freq + 1

        # Remove from old frequency list
        del self.freq_keys[old_freq][key]

        # Clean up empty frequency
        if len(self.freq_keys[old_freq]) == 0:
            del self.freq_keys[old_freq]

            # Update min_freq if needed
            if old_freq == self.min_freq:
                self.min_freq = new_freq

        # Add to new frequency list
        self.freq_keys[new_freq][key] = None
        self.key_value_freq[key] = (value, new_freq)

    def _evict(self) -> None:
        """Evict least frequently used (and least recently used among them)."""
        # Get least frequent keys
        lfu_keys = self.freq_keys[self.min_freq]

        # Evict first (least recently used)
        evict_key, _ = lfu_keys.popitem(last=False)

        # Remove from main dict
        del self.key_value_freq[evict_key]

        self.evictions += 1

    def get_stats(self) -> dict:
        """Get cache statistics."""
        total_requests = self.hits + self.misses
        hit_rate = self.hits / total_requests if total_requests > 0 else 0.0

        return {
            'size': len(self.key_value_freq),
            'capacity': self.capacity,
            'hit_rate': hit_rate,
            'eviction_count': self.evictions
        }

    def clear(self) -> None:
        """Clear all items from cache."""
        self.key_value_freq.clear()
        self.freq_keys.clear()
        self.min_freq = 0
        self.hits = 0
        self.misses = 0
        self.evictions = 0
