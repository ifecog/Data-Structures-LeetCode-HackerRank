"""Given two strings word1 and word2, return the minimum number of steps required to make word1 and word2 the same.

In one step, you can delete exactly one character in either string."""

def minDistance(word1: str, word2: str) -> int:
    # Ger LCS
    # answer = (len(word1) - LCS) + (len(word2) - LCS)
    m, n = len(word1), len(word2)
    
    # dp[i][j] is the length of LCS between word1[:i] and word2[:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    lcs = dp[m][n]
    return (m - lcs) + (n - lcs)


word1 = "sea"
word2 = "eat"
print(minDistance(word1, word2))