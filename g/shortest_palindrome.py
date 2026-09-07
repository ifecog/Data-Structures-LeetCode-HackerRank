"""You are given a string s. You can convert s to a palindrome by adding characters in front of it.

Return the shortest palindrome you can find by performing this transformation.


Knauth Morris Fratt is a searching algo that finds a pattern in O(n+m) instead of O(n*m)
"""


def shortestPalindromeOptimized(s: str) -> str:
    if not s:
        return ""
    
    t = s + "#" + s[::-1]
    
    # KMP failure function
    fail = [0] * len(t)
    
    j = 0
    for i in range(1, len(t)):
        while j > 0 and t[i] != t[j]: # if it is not a match, instead of resetting j to 0, we move back to the next best prefix
            j = fail[j - 1]
        if t[i] == t[j]:
            j += 1
        fail[i] = j
        
    longest_palindrome_prefix_len = fail[-1]
    suffix = s[longest_palindrome_prefix_len:]
    print(suffix)
    return suffix[::-1] + s
    

def shortestPalindrome(s: str) -> str:
    if not s:
        return ''
    
    # Find longest palindromic prefix
    for i in range(len(s), 0, -1):
        print(i)
        if s[:i] == s[:i][::-1]:
            return s[i:][::-1] + s
    
    return s[1:][::-1] + s  # fallback (single char case)
   
s = "aacecaaa"
print(shortestPalindrome(s))