"""Given an input string s and a pattern p, implement regular expression matching with support for '.' and '*' where:

    '.' Matches any single character.​​​​
    '*' Matches zero or more of the preceding element.

The matching should cover the entire input string (not partial)."""

# dp[i][j] = True if s[:i] matches p[:j] else False
# dp[0][0] = True (empty string and empty pattern match)
# Patterns lile a*, a*b*, a*b*c* can match an empty string so,
# if p[j-1] == '*':
#   dp[0][j] = dp[0][j-2]

# Transition
# 1. does not have '*'
# dp[i][j] = dp[i-1][j-1] if s[i-1] == p[j-1] or p[j-1] == '.'
# 2. has '*'
# dp[i][j] = dp[i][j-2] (zero occurrence)
# If preceding character matches one or more of that character,
# dp[i][j] = dp[i][j] or dp[i-1][j]

def isMatch(s: str, p: str) -> bool:
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True  # empty string matches empty pattern

    # Handle patterns like a*, a*b*, a*b*c*
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            elif p[j - 1] == '*':
                # Case 1: '*' means 0 of the previous element
                dp[i][j] = dp[i][j - 2]
                # Case 2: '*' means 1 or more of the previous element
                if p[j - 2] == s[i - 1] or p[j - 2] == '.':
                    dp[i][j] |= dp[i - 1][j]

    return dp[m][n]
                
# Example usage
s = "aa"
p = "a*"
print(isMatch(s, p))