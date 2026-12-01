"""Given a non-empty string, encode the string such that its encoded length is the shortest.

The encoding rule is: k[encoded_string], where the encoded_string inside the square brackets is being repeated exactly k times.Learn to Code

Note:

k will be a positive integer and encoded string will not be empty or have extra space.
You may assume that the input string contains only lowercase English letters. The string's length is at most 160.
If an encoding process does not make the string shorter, then do not encode it. If there are several solutions, return any of them is fine.
"""
from functools import cache


def encode(s: str) -> str:
    @cache
    def dp(i, j):
        # s[i:j] is our substring
        substring = s[i:j]
        n = j - i

        # Don't encode it
        best = substring

        # --------------------------------
        # 1. Split into two substrings
        # --------------------------------
        for k in range(i + 1, j):
            left = dp(i, k)
            right = dp(k, j)

            candidate = left + right

            if len(candidate) < len(best):
                best = candidate

        # --------------------------------
        # 2. Encode repeated substring
        # --------------------------------
        for length in range(1, n):
            if n % length != 0:
                continue

            pattern = substring[:length]
            count = n // length

            if pattern * count == substring:
                encoded = f"{count}[{dp(i, i + length)}]"

                if len(encoded) < len(best):
                    best = encoded

        return best

    return dp(0, len(s))

str = "aaaaa"
print(encode(str))