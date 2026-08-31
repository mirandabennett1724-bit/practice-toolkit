"""Small collection of text utility functions."""

import re


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards.

    Ignores case, spaces, and punctuation.
    """
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]


def reverse_words(text):
    """Reverse the order of words in a sentence."""
    return " ".join(text.split()[::-1])


def count_vowels(text):
    """Count the number of vowels (a, e, i, o, u) in a string, case-insensitive."""
    return sum(1 for char in text.lower() if char in "aeiou")
