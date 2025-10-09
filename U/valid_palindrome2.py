"""Given a string s, return true if the s can be palindrome after deleting at most one character from it."""

def validPalindrome(s):
    def is_palindrome_range(i, j):
        while i < j:
            if s[i] != s[j]:
                return False
            
            i += 1
            j -= 1
        
        return True
    
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return is_palindrome_range(left + 1, right) or is_palindrome_range(left, right - 1)
        
        left += 1
        right -= 1
    
    return True

# Example usage
s = "abca"
print(validPalindrome(s))