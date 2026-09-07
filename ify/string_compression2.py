"""Run-length encoding is a string compression method that works by replacing consecutive identical characters (repeated 2 or more times) with the concatenation of the character and the number marking the count of the characters (length of the run). For example, to compress the string "aabccc" we replace "aa" by "a2" and replace "ccc" by "c3". Thus the compressed string becomes "a2bc3".

Notice that in this problem, we are not adding '1' after single characters.

Given a string s and an integer k. You need to delete at most k characters from s such that the run-length encoded version of s has minimum length.

Find the minimum length of the run-length encoded version of s after deleting at most k characters."""


# Approach: Top down DP -> Recursion + Memoization

# dp(i, k) is the minimum length of compressed string from index i onward with at most k deletions allowed
"""
At each step, we can try 2 options:
1. delete s[i]
- Use 1 deletion
- Recurcively solve dp(i + 1, k - 1)
2. keep s[i]
- Group all similar chars as much as we can (even bby deleting other chars between them)
- For each valid gouping,
a. compute the compression length
b. recurse on the rest of the string

"""

from functools import cache


def getLengthOfOptimalCompression(s, k):
    n = len(s)
    
    def compression_length(c):
        """Calculates how many characters the compressed run will take in the final string."""
        if c == 0:
            return 0
        if c == 1:
            return 1
        return 1 + len(str(c))
        
    # Memoized dp function: i = current index; k = deletions left
    @cache
    def dp(i, k):
        if k < 0:
            return float('inf') # Over-deleted -> invalid path
        if i >= n:
            return 0 # No more characters to process
        
        # Option 1: delete s[i]
        best = dp(i + 1, k - 1)
        
        # Option 2: keep s[i].. build a grouup of similar characters
        count = 0 # How many s[i] we've seen
        deletions = 0 # How many other chars we had to delete in order to group them
        
        for j in range(i, n):
            if s[j] == s[i]:
                count += 1
            else:
                deletions += 1                
            if deletions > k:
                break
            
            # Compression length of this group + remaining string
            compressed = compression_length(count) + dp(j + 1, k - deletions)
            best = min(best, compressed)
        
        return best
            
    return dp(0, k)

# Example usage
s = "aaabcccd"
k = 2
print(getLengthOfOptimalCompression(s, k))