"""minimum cuts needed so every substring is a palindrome"""

# dp[i] = min cuts needed for s[:i+1]
# if s[j:i+1] is a palindrome,
# dp[i] = min(
#    dp[i], dp[j - 1] + 1 # cut before j, palindrome j -> i 
# )
def minCut(s):
    n = len(s)
    
    # dp[i] is the min cuts needed for s[:i+1]
    # if s[j:i+1] is a palindrome
    # dp[i] = min(
    #   dp[i], dp[j-1] + 1... cut before j + 1 
    # )
    
    # is_pal[i][j] = True if s[i:j+1] is a palindrome
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n):
        is_pal[i][i] = True
    
    for start in range(n - 1, -1, -1):
        for end in range(start, n):
            if s[start] == s[end]:  # noqa: SIM102
                if end - start <= 2 or is_pal[start+1][end-1]:
                    is_pal[start][end] = True
    
    dp = [float("inf")] * n
    
    for i in range(n):
        if is_pal[0][i]:
            dp[i] = 0
        else:
            for j in range(1, i+1):
                if is_pal[j][i]:
                    dp[i] = min(dp[i], dp[j-1] + 1)
    
    return dp[-1]        

s = "abbab"
print(minCut(s))
