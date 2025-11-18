# Challenge 13: Advanced String Manipulation

**Difficulty**: Medium
**Category**: Algorithms
**Estimated Time**: 25 minutes

## Problem

Implement advanced string manipulation and pattern matching operations.

## Requirements

Implement a `StringProcessor` class with the following methods:

```python
class StringProcessor:
    def longest_palindrome(self, s: str) -> str:
        """
        Find the longest palindromic substring.

        Args:
            s: Input string

        Returns:
            Longest palindrome substring (if tie, return first occurrence)
        """
        pass

    def is_anagram(self, s1: str, s2: str) -> bool:
        """
        Check if two strings are anagrams.

        Args:
            s1, s2: Strings to compare

        Returns:
            True if strings are anagrams (case-insensitive)
        """
        pass

    def group_anagrams(self, words: List[str]) -> List[List[str]]:
        """
        Group words that are anagrams of each other.

        Args:
            words: List of words

        Returns:
            List of groups (each group contains anagram words)
        """
        pass

    def compress(self, s: str) -> str:
        """
        Compress string using run-length encoding.

        Args:
            s: String to compress

        Returns:
            Compressed string (e.g., "aaabbc" -> "a3b2c1")
            Return original if compressed is not shorter
        """
        pass

    def expand_compressed(self, s: str) -> str:
        """
        Expand run-length encoded string.

        Args:
            s: Compressed string (e.g., "a3b2c1")

        Returns:
            Expanded string (e.g., "aaabbc")
        """
        pass

    def word_pattern_match(self, pattern: str, text: str) -> bool:
        """
        Check if text matches pattern.

        Pattern uses: a-z (match single word), * (match any sequence)

        Args:
            pattern: Pattern string
            text: Text to match

        Returns:
            True if text matches pattern

        Example:
            pattern="a b a", text="dog cat dog" -> True
            pattern="a b a", text="dog cat cat" -> False
        """
        pass

    def longest_common_substring(self, s1: str, s2: str) -> str:
        """
        Find longest common substring of two strings.

        Args:
            s1, s2: Input strings

        Returns:
            Longest common substring
        """
        pass

    def is_rotation(self, s1: str, s2: str) -> bool:
        """
        Check if s2 is a rotation of s1.

        Args:
            s1, s2: Strings to compare

        Returns:
            True if s2 is rotation of s1

        Example:
            "waterbottle" is rotation of "erbottlewat"
        """
        pass
```

## Example

```python
processor = StringProcessor()

# Longest palindrome
processor.longest_palindrome("babad")  # "bab" or "aba"

# Anagram check
processor.is_anagram("Listen", "Silent")  # True

# Group anagrams
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
processor.group_anagrams(words)
# [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

# Compress
processor.compress("aaabbc")  # "a3b2c1"

# Pattern match
processor.word_pattern_match("a b a", "dog cat dog")  # True
```

## Constraints

- 1 ≤ string length ≤ 1,000
- Strings contain printable ASCII characters
- Case-insensitive comparisons where specified

## Evaluation Criteria

1. **Correctness**: All methods work correctly
2. **Efficiency**: Use optimal algorithms (DP, hashing, two pointers)
3. **Edge Cases**: Handle empty strings, single characters, no matches
4. **Code Quality**: Clean implementation with good algorithm choices
