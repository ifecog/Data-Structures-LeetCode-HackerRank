"""Given two arrays nums1 and nums2.

Return the maximum dot product between non-empty subsequences of nums1 and nums2 with the same length.

A subsequence of a array is a new array which is formed from the original array by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (ie, [2,3,5] is a subsequence of [1,2,3,4,5] while [1,5,3] is not).
"""

# dp[i][j] = max dot product using nums[:i] and nums[:j] with at least one pair chosen

# 3 choices
# 1. Pair nums[i-1] * nums[j-1] or extend ... this + dp[i-1][j-1]
# 2. Skip nums1... nums[i-1] * nums[j]
# 3. Skip nums2... nums[i][j-1]

def maxDotProduct(nums1, nums2):
    m, n = len(nums1), len(nums2)
    dp = [[float('-inf')] * (n+1) for _ in range(m+1)]
    
    for i in range(1, m + 1):
        for j in range(1, m + 1):
            product = nums1[i - 1] * nums2[j - 1]
            dp[i][j] = max(
                product,
                product + dp[i - 1][j - 1],
                dp[i - 1][j],
                dp[i][j - 1]
            )

    
    return dp[m][n]