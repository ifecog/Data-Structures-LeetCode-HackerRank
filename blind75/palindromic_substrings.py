"""Given a string s, return the number of palindromic substrings in it.

A string is a palindrome when it reads the same backward as forward.

A substring is a contiguous sequence of characters within the string."""

def countSubstrings(s):
    if not s:
        return 0
    
    def expand_from_center(left, right):
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        
        return count
    
    total_count = 0
    
    for i in range(len(s)):
        # Add odd length palindromes and even length palindromes
        total_count += expand_from_center(i, i)
        total_count += expand_from_center(i, i + 1)
        
    return total_count


# Example usage
s = "aaa"
print(countSubstrings(s))