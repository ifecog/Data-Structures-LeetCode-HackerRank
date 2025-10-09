"""Given a string s, find the number of ways to decode it, where each character or pair of characters maps to a letter (1='A', 2='B', ..., 26='Z'). Assume the string contains only digits and is valid (no leading zeros unless the string is "0")."""

# dp[i] is the number of ways to decode the substring s[:i]

def numDecodings(s):
    n = len(s)
    if not s or s[0] == '0':
        return 0
    
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    
    for i in range(2, n + 1):
        if s[i - 1] != '0':
            dp[i] += dp[i - 1]
        
        two_digit = int(s[i-2:i])
        if 10 <= two_digit <= 26:
            dp[i] += dp[i - 2]
    
    return dp[n]


# Example usage
s = "226"
print(numDecodings(s))