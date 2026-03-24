"""
Given two strings s and t of lengths m and n respectively, return the minimum window

of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".
"""
from collections import Counter

def minWindow(s, t):
    left = 0
    
    need = Counter(t)
    missing = len(t) # total chars still needed
    
    min_len = float('inf')
    res = ''
    
    for right, ch in enumerate(s):
        # If this ch was needed, reduce missing
        if need[ch] > 0:
            missing -= 1
        
        # Use the ch even if it becomes negative
        need[ch] -= 1
        
        while missing == 0: # valid window
            win_len = right - left + 1
            if win_len < min_len:
                min_len = win_len
                res = s[left:right+1]
            
            # Try to shrink
            left_ch = s[left]
            need[left_ch] += 1
            # If we now need this char again, window becomes invalid
            if need[left_ch] > 0:
                missing += 1
            
            
            left += 1
    
    return res

s = "ADOBECODEBANC"
t = "ABC"
print(minWindow(s, t))
# Output: "BANC"
# Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.