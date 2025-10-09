def lengthOfLongestSubstring(s):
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


