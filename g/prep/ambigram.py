"""Return all words that remain unchanged after a 180-degree rotation.

Example:
    words = ["pod", "swims", "xyt"]
    mapping = {
        "p": "d", "d": "p",
        "m": "w", "w": "m",
        "o": "o", "i": "i", "s": "s", "x": "x",
    }
    result = ["pod", "swims"]
"""


def is_ambigram(word: str, mapping: dict[str, str]) -> bool:
    """Return True if rotating ``word`` 180 degrees yields the same word."""
    left, right = 0, len(word) - 1

    while left <= right:
        left_char = word[left]
        right_char = word[right]

        if left_char not in mapping or mapping[left_char] != right_char:
            return False

        left += 1
        right -= 1

    return True


def find_ambigrams(words: list[str], mapping: dict[str, str]) -> list[str]:
    """Filter ``words`` and return only the ambigrams."""
    return [word for word in words if is_ambigram(word, mapping)]


if __name__ == "__main__":
    words = ["pod", "swims", "xyt", "", "sis"]
    mapping = {
        "p": "d", "d": "p",
        "b": "q", "q": "b",
        "m": "w", "w": "m",
        "n": "u", "u": "n",
        "o": "o",
        "x": "x",
        "i": "i",
        "s": "s",
    }

    expected = ["pod", "swims", "", "sis"]
    actual = find_ambigrams(words, mapping)

    assert actual == expected, f"expected {expected}, got {actual}"
    print(actual)
