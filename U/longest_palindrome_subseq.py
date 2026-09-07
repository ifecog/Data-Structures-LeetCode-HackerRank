"""Given a string s, find the longest palindromic subsequence's length in s. A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements."""

# let dp[i][j] = the length of the longest palindromic subsequence in the substring s[i:j]
# if s[i] == s[j], they can be the endpoint of a palindrome
# so, dp[i][j] = 2 + dp[i+1][j-1]
# Else, we choose the max... dp[i][j] = max(dp[i+1][j], dp[i][j-1])

def longestPalindromicSubseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    # Base case: single leters
    for i in range(n):
        dp[i][i] = 1
        
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = 2 + dp[i+1][j-1] if length > 2 else 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
                
    return dp[0][n-1]


s = "bbbab"
print(longestPalindromicSubseq(s))