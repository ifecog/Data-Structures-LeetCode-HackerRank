"""Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack."""

def strStr(haystack, needle):
    # Edge case: empty needle should return 0
    if not needle:
        return 0
    
    # Get lengths of both strings
    len_h = len(haystack)
    len_n = len(needle)
    
    for i in range(len_h - len_n + 1):
        if haystack[i:i+len_n] == needle:
            return i
        
    return -1

# Example usage
print(strStr("leetcode", "leet"))     # Output: 0
print(strStr("hello", "ll"))          # Output: 2
print(strStr("aaaaa", "bba"))         # Output: -1
print(strStr("abc", ""))              # Output: 0
