"""Small collection of text utility functions."""


def word_count(text):
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def reverse_words(text):
    """Return text with the order of its words reversed."""
    return " ".join(reversed(text.split()))


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards, ignoring
    case, spaces, and punctuation."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("Usage: python textutils.py <command> <text>")
        sys.exit(1)

    command, text = sys.argv[1], " ".join(sys.argv[2:])

    if command == "word_count":
        print(word_count(text))
    elif command == "reverse_words":
        print(reverse_words(text))
    elif command == "is_palindrome":
        print(is_palindrome(text))
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
