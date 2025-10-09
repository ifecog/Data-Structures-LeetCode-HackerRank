"""Given a string, determine if a permutation of the string could form a palindrome.
"""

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
print(canFormPalindrome('aba'))