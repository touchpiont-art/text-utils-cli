import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from textutils import word_count, reverse_words, is_palindrome


def test_word_count():
    assert word_count("the quick brown fox") == 4
    assert word_count("") == 0
    assert word_count("single") == 1


def test_reverse_words():
    assert reverse_words("the quick brown fox") == "fox brown quick the"
    assert reverse_words("single") == "single"


def test_is_palindrome():
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True
