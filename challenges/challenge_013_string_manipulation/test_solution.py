import pytest
from solution import StringProcessor


class TestStringProcessor:
    """Test suite for string manipulation."""

    def test_longest_palindrome_basic(self):
        """Test finding longest palindrome."""
        processor = StringProcessor()

        result = processor.longest_palindrome("babad")
        assert result in ["bab", "aba"]

        result = processor.longest_palindrome("cbbd")
        assert result == "bb"

    def test_longest_palindrome_single_char(self):
        """Test single character is palindrome."""
        processor = StringProcessor()
        assert processor.longest_palindrome("a") == "a"

    def test_longest_palindrome_no_palindrome(self):
        """Test string with no multi-char palindrome."""
        processor = StringProcessor()
        result = processor.longest_palindrome("abc")
        assert len(result) == 1

    def test_is_anagram_true(self):
        """Test anagram detection."""
        processor = StringProcessor()

        assert processor.is_anagram("Listen", "Silent") is True
        assert processor.is_anagram("anagram", "nagaram") is True

    def test_is_anagram_false(self):
        """Test non-anagrams."""
        processor = StringProcessor()

        assert processor.is_anagram("rat", "car") is False
        assert processor.is_anagram("hello", "world") is False

    def test_is_anagram_case_insensitive(self):
        """Test anagram is case-insensitive."""
        processor = StringProcessor()
        assert processor.is_anagram("ABC", "cab") is True

    def test_group_anagrams(self):
        """Test grouping anagrams."""
        processor = StringProcessor()

        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        groups = processor.group_anagrams(words)

        assert len(groups) == 3

        # Find group containing "eat"
        eat_group = [g for g in groups if "eat" in g][0]
        assert set(eat_group) == {"eat", "tea", "ate"}

    def test_group_anagrams_empty(self):
        """Test grouping empty list."""
        processor = StringProcessor()
        assert processor.group_anagrams([]) == []

    def test_compress_basic(self):
        """Test string compression."""
        processor = StringProcessor()

        assert processor.compress("aaabbc") == "a3b2c1"
        assert processor.compress("aaa") == "a3"

    def test_compress_no_benefit(self):
        """Test compression returns original if not shorter."""
        processor = StringProcessor()

        result = processor.compress("abc")
        assert result == "abc"  # "a1b1c1" is longer

    def test_compress_empty(self):
        """Test compressing empty string."""
        processor = StringProcessor()
        assert processor.compress("") == ""

    def test_expand_compressed(self):
        """Test expanding compressed string."""
        processor = StringProcessor()

        assert processor.expand_compressed("a3b2c1") == "aaabbc"
        assert processor.expand_compressed("a5") == "aaaaa"

    def test_expand_empty(self):
        """Test expanding empty string."""
        processor = StringProcessor()
        assert processor.expand_compressed("") == ""

    def test_compress_expand_roundtrip(self):
        """Test compress and expand are inverse operations."""
        processor = StringProcessor()

        original = "aaabbbbccccc"
        compressed = processor.compress(original)
        expanded = processor.expand_compressed(compressed)

        assert expanded == original

    def test_word_pattern_match_true(self):
        """Test pattern matching success."""
        processor = StringProcessor()

        assert processor.word_pattern_match("a b a", "dog cat dog") is True
        assert processor.word_pattern_match("a a", "dog dog") is True

    def test_word_pattern_match_false(self):
        """Test pattern matching failure."""
        processor = StringProcessor()

        assert processor.word_pattern_match("a b a", "dog cat cat") is False
        assert processor.word_pattern_match("a b", "dog cat fish") is False

    def test_word_pattern_bijection(self):
        """Test pattern matching enforces bijection."""
        processor = StringProcessor()

        # Two patterns can't map to same word
        assert processor.word_pattern_match("a b", "dog dog") is False

    def test_longest_common_substring(self):
        """Test finding longest common substring."""
        processor = StringProcessor()

        result = processor.longest_common_substring("abcdef", "xbcdy")
        assert result == "bcd"

        result = processor.longest_common_substring("hello", "ello")
        assert result == "ello"

    def test_longest_common_substring_no_common(self):
        """Test when no common substring exists."""
        processor = StringProcessor()

        result = processor.longest_common_substring("abc", "xyz")
        assert result == ""

    def test_longest_common_substring_empty(self):
        """Test with empty string."""
        processor = StringProcessor()

        assert processor.longest_common_substring("", "abc") == ""
        assert processor.longest_common_substring("abc", "") == ""

    def test_is_rotation_true(self):
        """Test rotation detection."""
        processor = StringProcessor()

        assert processor.is_rotation("waterbottle", "erbottlewat") is True
        assert processor.is_rotation("hello", "llohe") is True

    def test_is_rotation_false(self):
        """Test non-rotations."""
        processor = StringProcessor()

        assert processor.is_rotation("hello", "world") is False
        assert processor.is_rotation("abc", "acb") is False

    def test_is_rotation_same_string(self):
        """Test string is rotation of itself."""
        processor = StringProcessor()
        assert processor.is_rotation("hello", "hello") is True

    def test_is_rotation_different_length(self):
        """Test strings of different length can't be rotations."""
        processor = StringProcessor()
        assert processor.is_rotation("hello", "world123") is False
