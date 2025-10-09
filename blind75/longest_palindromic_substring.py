"""Given a string s, return the longest palindromic substring in s."""

def longestPalindrome(s):
    if not s:
        return ''

    # Helper function to expand from the middle and return the palindromic boundary
    def expand_from_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        
        return s[left+1:right]
    
    longest = ''
    
    for i in range(len(s)):
        # 1. Odd-length palindrome
        palindrome1 = expand_from_center(i, i)
        
        # 2. Even-length palindrome
        palindrome2 = expand_from_center(i, i + 1)
        
        longer = palindrome1 if len(palindrome1) > len(palindrome2) else palindrome2
        
        if len(longer) > len(longest):
            longest = longer
    
    
    return longest


print(longestPalindrome("babad"))  # "bab" or "aba"
print(longestPalindrome("cbbd"))   # "bb"

    