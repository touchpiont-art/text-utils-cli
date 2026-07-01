# text-utils-cli

A tiny collection of text utility functions, usable as a library or a CLI.

## Functions

- `word_count(text)` — counts whitespace-separated words.
- `reverse_words(text)` — reverses the order of words in a string.
- `is_palindrome(text)` — checks whether a string reads the same forwards and backwards (ignoring case, spaces, and punctuation).

## Usage

As a library:

```python
from textutils import word_count, reverse_words, is_palindrome

word_count("the quick brown fox")       # 4
reverse_words("the quick brown fox")    # "fox brown quick the"
is_palindrome("A man a plan a canal Panama")  # True
```

As a CLI:

```
python textutils.py word_count "the quick brown fox"
python textutils.py reverse_words "the quick brown fox"
python textutils.py is_palindrome "A man a plan a canal Panama"
```

## Tests

Run tests with:

```
pytest tests/
```
