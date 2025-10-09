"""Given a string s, find the length of the longest substring without duplicate characters.

"""

def lengthOfLongestSubstring(s):
    num_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in num_set:
            num_set.remove(s[left])
            left += 1
        num_set.add(s[right])
        
        max_length = max(max_length, right - left + 1)
    
    return max_length