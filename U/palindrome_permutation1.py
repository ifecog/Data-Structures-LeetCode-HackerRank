"""Given a string, determine if a permutation of the string could form a palindrome.
"""
from collections import Counter

def canFormPalin(s):
    freq = Counter(s)
    
    odd_count = sum(1 for count in freq.values() if count % 2 != 0)
    
    return odd_count <= 1


def canFormPalindrome(s):
    odd_chars = set()
    
    for ch in s:
        if ch in odd_chars:
            odd_chars.remove(ch)
        else:
            odd_chars.add(ch)
    
    # A string can form a palindrome if at most one character has an odd count
    return len(odd_chars) <= 1

# Example usage 
print(canFormPalindrome('abac'))