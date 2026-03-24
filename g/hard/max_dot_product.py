"""Given two arrays nums1 and nums2.

Return the maximum dot product between non-empty subsequences of nums1 and nums2 with the same length.

A subsequence of a array is a new array which is formed from the original array by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (ie, [2,3,5] is a subsequence of [1,2,3,4,5] while [1,5,3] is not)."""

# do[i][j] = max dot product using nums1[:i] and nums2[:j] with at leas one pair chosen.

"""
At (i, j)
dp[i][j] = max(
    nums1[i - 1] * nums2[j - 1], start new subseq
    nums1[i - 1] * nums2[j - 1] + dp[i - 1][j - 1], extend subseq
    dp[i - 1][j], skip nums1
    dp[i][j - 1] skip nums2    
)
"""

def maxDotProdudct(nums1, nums2):
    m, n = len(nums1), len(nums2)
    dp = [[float('-inf')] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            product = nums1[i - 1] * nums2[j - 1]
            dp[i][j] = max(
                product,
                product + dp[i - 1][j - 1],
                dp[i - 1][j],
                dp[i][j - 1]
            )
            
    return dp[m][n]

nums1 = [2,1,-2,5]
nums2 = [3,0,-6]
print(maxDotProdudct(nums1, nums2))