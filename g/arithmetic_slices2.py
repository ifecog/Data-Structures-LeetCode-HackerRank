"""Given an integer array nums, return the number of all the arithmetic subsequences of nums.

A sequence of numbers is called arithmetic if it consists of at least three elements and if the difference between any two consecutive elements is the same.

For example, [1, 3, 5, 7, 9], [7, 7, 7, 7], and [3, -1, -5, -9] are arithmetic sequences.
For example, [1, 1, 2, 5, 7] is not an arithmetic sequence.
A subsequence of an array is a sequence that can be formed by removing some elements (possibly none) of the array.

For example, [2,5,10] is a subsequence of [1,2,1,2,4,1,5,10].
The test cases are generated so that the answer fits in 32-bit integer."""


# dp[i][diff] is the count of arithmetic subsequences ending at index i with common difference diff
# For each pair of indices (i, j) where j < i, we can extend subsequences ending at j or create a new 2-element subsequence
# Then a subsequence becomes valid (length >= 3) when we extend an existing subsequence

def numberOfArithmeticSlices(nums):
    n = len(nums)
    if n < 3:
        return 0
    
    # dp[i] is an hash map (dict) where dp[i][diff] is the number of arithmetic subsequences ending at index i with common difference diff
    dp = [{} for _ in range(n)]
    print(dp)
    res = 0
    
    for i in range(n):
        for j in range(i):
            diff = nums[i] - nums[j]
            
            # Count of subsequences ending at j with this diff
            count_at_j = dp[j].get(diff, 0)
            
            # Add count_at_j to res
            res += count_at_j
            
            # Update dp[i][diff] but extending dp[j][diff]
            dp[i][diff] = dp[i].get(diff, 0) + count_at_j + 1
            
    print(dp)
    
    return res


nums = [2, 4, 6, 8, 10]
print(numberOfArithmeticSlices(nums))
