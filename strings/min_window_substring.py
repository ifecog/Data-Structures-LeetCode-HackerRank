"""
    Given 2 strings s and t of lengths m and n respectively, return the minimum window substring of s such that 
    every character in t (including duplicates) is included in the window. If there is no such substring, return an empty string ''.

    Args:
        s (str): a string of characters
        t (str): a string of characters
"""

from collections import Counter

def minWindow(s, t):
    # Freqency of charaters needed from t
    target_freq = Counter(t)
    required_count = len(t)
    
    left, right = 0, 0
    
    min_len = len(s) + 1
    min_window_substr = ''
    
    while right < len(s):
        char = s[right]
        
        # If char is relevant (exists in t), reduce requirement
        if char in target_freq:
            target_freq[char] -= 1
            
            # If the count is non-negative, it means we are still in need of this character
            if target_freq[char] >= 0:
                required_count -= 1
            
        # When all the required chars are included, try to shrink from the left 
        while required_count == 0:
            window_len = right - left + 1
            if window_len < min_len:
                min_len = window_len
                min_window_substr = s[left:right+1]
                
            left_char = s[left]
            if left_char in target_freq:
                target_freq[left_char] += 1
                
                # If the count becomes positive, we are missing this character again
                if target_freq[left_char] > 0: 
                    required_count += 1
            
            left += 1
            
        right += 1
    
    return min_window_substr
                

# Example usage:
s = "ADOBECODEBANC"
t = "ABC"
result = minWindow(s, t)
print(result)  # Expected output: "BANC"
