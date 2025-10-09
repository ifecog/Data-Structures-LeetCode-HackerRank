"""Given an input string (s) and a pattern (p), implement wildcard pattern matching with support for '?' and '*' where:

    '?' Matches any single character.
    '*' Matches any sequence of characters (including the empty sequence).

The matching should cover the entire input string (not partial)."""

# If p[j-1] == s[i-1] or p[j-1] == '?'
# → dp[i][j] = dp[i-1][j-1]

# If p[j-1] == '*'
# → two cases:
# dp[i][j-1] → * matches empty sequence
# dp[i-1][j] → * matches one or more characters
# So we take OR

def isMatch(s: str, p: str) -> bool:
    m, n = len(s), len(p)
    
    # dp[i][j] = True if s[:i] matches p[:j]
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True  # empty string matches empty pattern

    # Handle patterns like "*", "**", "***" matching empty string
    for j in range(1, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 1]

    # Build the table bottom-up
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if p[j - 1] == s[i - 1] or p[j - 1] == '?':
                # Current characters match, inherit from top-left diagonal
                dp[i][j] = dp[i - 1][j - 1]

            elif p[j - 1] == '*':
                # '*' can match:
                # - empty sequence → dp[i][j - 1]
                # - one or more chars → dp[i - 1][j]
                dp[i][j] = dp[i][j - 1] or dp[i - 1][j]
    
    return dp[m][n]

# Example usage
s = "aa"
p = "*"
print(isMatch(s, p))