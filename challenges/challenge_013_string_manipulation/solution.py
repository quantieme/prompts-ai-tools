from typing import List
from collections import defaultdict


class StringProcessor:
    def longest_palindrome(self, s: str) -> str:
        """Find the longest palindromic substring using expand around center."""
        if not s:
            return ""

        def expand_around_center(left: int, right: int) -> str:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1:right]

        longest = ""
        for i in range(len(s)):
            # Odd length palindromes
            palindrome1 = expand_around_center(i, i)
            # Even length palindromes
            palindrome2 = expand_around_center(i, i + 1)

            longest = max([longest, palindrome1, palindrome2], key=len)

        return longest

    def is_anagram(self, s1: str, s2: str) -> bool:
        """Check if two strings are anagrams (case-insensitive)."""
        return sorted(s1.lower()) == sorted(s2.lower())

    def group_anagrams(self, words: List[str]) -> List[List[str]]:
        """Group words that are anagrams of each other."""
        groups = defaultdict(list)

        for word in words:
            # Use sorted letters as key
            key = ''.join(sorted(word.lower()))
            groups[key].append(word)

        return list(groups.values())

    def compress(self, s: str) -> str:
        """Compress string using run-length encoding."""
        if not s:
            return s

        compressed = []
        count = 1

        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                count += 1
            else:
                compressed.append(s[i - 1] + str(count))
                count = 1

        # Add last group
        compressed.append(s[-1] + str(count))

        result = ''.join(compressed)

        # Return original if not shorter
        return result if len(result) < len(s) else s

    def expand_compressed(self, s: str) -> str:
        """Expand run-length encoded string."""
        if not s:
            return s

        result = []
        i = 0

        while i < len(s):
            char = s[i]
            i += 1

            # Read count
            count_str = ''
            while i < len(s) and s[i].isdigit():
                count_str += s[i]
                i += 1

            count = int(count_str) if count_str else 1
            result.append(char * count)

        return ''.join(result)

    def word_pattern_match(self, pattern: str, text: str) -> bool:
        """Check if text matches pattern."""
        pattern_words = pattern.split()
        text_words = text.split()

        if len(pattern_words) != len(text_words):
            return False

        pattern_to_word = {}
        word_to_pattern = {}

        for p, w in zip(pattern_words, text_words):
            if p in pattern_to_word:
                if pattern_to_word[p] != w:
                    return False
            else:
                pattern_to_word[p] = w

            if w in word_to_pattern:
                if word_to_pattern[w] != p:
                    return False
            else:
                word_to_pattern[w] = p

        return True

    def longest_common_substring(self, s1: str, s2: str) -> str:
        """Find longest common substring using DP."""
        if not s1 or not s2:
            return ""

        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        max_length = 0
        end_pos = 0

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s1[i - 1] == s2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1

                    if dp[i][j] > max_length:
                        max_length = dp[i][j]
                        end_pos = i

        return s1[end_pos - max_length:end_pos]

    def is_rotation(self, s1: str, s2: str) -> bool:
        """Check if s2 is a rotation of s1."""
        if len(s1) != len(s2):
            return False

        # s2 is rotation of s1 if s2 is substring of s1+s1
        return s2 in (s1 + s1)
