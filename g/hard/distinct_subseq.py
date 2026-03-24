"""Given two strings s and t, return the number of distinct subsequences of s which equals t.

The test cases are generated so that the answer fits on a 32-bit signed integer."""

# dp[i][j] is the number of distinct subsequences of s[:i] that equals t[:j]
# i is how many characters of s we considered
# j is how many characters of t we want to match

# dp[i][0] = 1 (1 way to form empty t)
# dp[0][i] = 0 (t cannot be formed from empty s)

# Transition:
# if the charaacters match: s[i - 1] == t[j - 1]:
# dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
# else: dp[i][j] = dp[i][j - 1]


def numDistinct(s, t):
    n = len(t)
    dp = [0] * (n + 1)
    dp[0] = 1
    
    for ch in s:
        for j in range(n, 0, -1):
            if ch == t[j - 1]:
                dp[j] += dp[j - 1]
    
    return dp[n]


def numDistinct1(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Empty t can be formed in just 1 way
    for i in range(m + 1):
        dp[i][0] = 1
        
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if t[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j]
    
    return dp[m][n]


s = "rabbbit"
t = "rabbit"
print(numDistinct(s, t))