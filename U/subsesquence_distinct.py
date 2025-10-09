"""Given two strings s and t, return the number of distinct subsequences of s which equals t.

The test cases are generated so that the answer fits on a 32-bit signed integer."""

# dp[i][j] is the number of distinct subsequences of s[:i] that form t[:j]
# if s[i - 1] == t[j - 1], we can either
# 1. use this character: dp[i - 1][j - 1]
# 2. Skip this character: dp[i - 1][j]
# Base cases:
# dp[i][0] = 1 -> for all i empty t can be formed by deleting characters of s
# dp[0][j] = 0 -> if s is empty, for all non empty t (j > 0), t cannot be formed

def numDistinct(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base case: empty t can always be formed
    for i in range(m + 1):
        dp[i][0] = 1
        
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j]
    
    return dp[m][n]


s = "rabbbit"
t = "rabbit"
print(numDistinct(s, t))                