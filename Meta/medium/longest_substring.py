"""Given a string s, find the length of the longest 
    substring without repeating characters.

    Args:
        s (string): a string of characters

    Returns:
        int: length of the longest substring without repeating characters
"""
    
# This is solved using the sliding window approach and a hash set
# Initialize 2 pointers to represent the window. If s[right] is not in the window, add it and update the max length
# if s[right] is in the window, move left to remove s[left] from the window so that no duplicates remain. 

def lengthOfLongestSubstring(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
            
        char_set.add(s[right])
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
    
    
# Example usage
s = "abcabcbb"
print(lengthOfLongestSubstring(s))


def lengthOfLongestSubstringTwoDistinct(s):
    left = 0                 # Left boundary of the window
    freq = {}                # Character → count inside the window
    max_len = 0              # Best answer so far

    # Move the right boundary one character at a time
    for right in range(len(s)):
        
        # Add current character to the window
        freq[s[right]] = freq.get(s[right], 0) + 1

        # If we have MORE than 2 distinct characters,
        # shrink the window from the left
        while len(freq) > 2:
            freq[s[left]] -= 1      # Remove one occurrence
            
            # If count becomes 0, remove character completely
            if freq[s[left]] == 0:
                del freq[s[left]]
            
            left += 1               # Move left boundary right

        # Window is valid here (≤ 2 distinct characters)
        max_len = max(max_len, right - left + 1)

    return max_len
