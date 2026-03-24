"""Given a pattern and a string s, return true if s matches the pattern.

A string s matches a pattern if there is some bijective mapping of single characters to non-empty strings such that if each character in pattern is replaced by the string it maps to, then the resulting string is s. A bijective mapping means that no two characters map to the same string, and no character maps to two different strings.
"""

def wordPatternMatch(pattern: str, s: str) -> bool:
    char_to_str = {}
    used_str = set()

    def backtrack(i, j):
        # Both pattern and string consumed
        if i == len(pattern) and j == len(s):
            return True
        
        # One consumed but not the other
        if i == len(pattern) or j == len(s):
            return False

        ch = pattern[i]

        # Case 1: character already mapped
        if ch in char_to_str:
            mapped = char_to_str[ch]
            if not s.startswith(mapped, j):
                return False
            return backtrack(i + 1, j + len(mapped))

        # Case 2: try new mappings
        for k in range(j + 1, len(s) + 1):
            candidate = s[j:k]
            if candidate in used_str:
                continue

            char_to_str[ch] = candidate
            used_str.add(candidate)

            if backtrack(i + 1, k):
                return True

            # backtrack
            del char_to_str[ch]
            used_str.remove(candidate)

        return False

    return backtrack(0, 0)



pattern = "aaaa"
s = "asdasdasdasd"
print(wordPatternMatch(pattern, s))