"""You are given a string s. You can convert s to a palindrome by adding characters in front of it.

Return the shortest palindrome you can find by performing this transformation."""

def shortestPalindrome(s: str) -> str:
    if not s:
        return ''
   
    if s == s[::-1]:
        return s
    
    n = len(s)
    
    # Find the longest palindrome starting from the first character
    for i in range(n - 1, 0, -1): 
        # Check if s[0:i+1] is palindrome
        if s[:i+1] == s[:i+1][::-1]:
            return s[i+1:][::-1] + s
        
    # Worst case: Add all but firsst character in reverse
    return s[1:][::-1] + s
   
s = "aacecaaa"
print(shortestPalindrome(s))