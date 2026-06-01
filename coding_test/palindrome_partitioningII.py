"""minimum cuts needed so every substring is a palindrome"""

# dp[i] = min cuts needed for s[:i+1]
# if s[j:i+1] is a palindrome,
# dp[i] = min(
#    dp[i], dp[j - 1] + 1 # cut before j, palindrome j -> i 
# )
def minCut(s: str) -> int:
    n = len(s)
    
    # is_pal[i][j] = True if s[i:j+1] is a palindrome
    is_pal = [[False] * n for _ in range(n)]
    
    # Build Palindrome Table
    for end in range(n):
        for start in range(end + 1):
            if s[start] == s[end]:
                # length <= 2 or is_pal[start + 1][end - 1]
                if end - start <= 2 or is_pal[start + 1][end - 1]:
                    is_pal[start][end] = True
                    
    # dp[i] = min cuts for s[0:i+1]
    dp = [float("inf")] * n
    
    for i in range(n):
        # Entire prefix palindrome
        if is_pal[0][i]:
            dp[i] = 0
            
        else:
            for j in range(1, i + 1):
                if is_pal[j][i]:
                    dp[i] = min(dp[i], dp[j - 1] + 1)
    
    return dp[-1]


s = "aab"
print(minCut(s))