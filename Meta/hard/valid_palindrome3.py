"""
Given a string s and an integer k, find out if the given string is a K-Palindrome or not.

A string is K-Palindrome if it can be transformed into a palindrome by removing at most k characters from it."""
from functools import cache


def isValidPalindrome(s, k):
    
    @cache
    def dp(left, right, k):
        if k < 0:
            return False # too many deletions
        
        # Move pointers inward while characters match
        while left < right and s[left] == s[right]:
            left += 1
            right -= 1
            
        # If fully processed -> palindrome
        if left >= right:
            return True
        
        # Try deleting left or deleting right 
        return dp(left + 1, right, k - 1) or dp(left, right - 1, k - 1)
    
    return dp(0, len(s) - 1, k)


s = "abcdeca"
k = 2
print(isValidPalindrome(s, k))