"""Given an integer array arr and an integer difference, return the length of the longest subsequence in arr which is an arithmetic sequence such that the difference between adjacent elements in the subsequence equals difference.

A subsequence is a sequence that can be derived from arr by deleting some or no elements without changing the order of the remaining elements.

best[x] = length of the longest valid subsequence ending with value x
DP Transition
For each number x in arr (left to right):

Copy code
best[x] = best[x - difference] + 1
If x - difference doesn’t exist yet, treat its value as 0.
"""

from collections import defaultdict

def longestSubsequence(arr: list[int], difference: int) -> int:
    dp = defaultdict(int)
    ans = 0
    
    for x in arr:
        dp[x] = dp[x - difference] + 1
        ans = max(ans, dp[x])
        
    return ans


arr = [1, 5, 7, 8, 5, 3, 4, 2, 1]
difference = -2
print(longestSubsequence(arr, difference))