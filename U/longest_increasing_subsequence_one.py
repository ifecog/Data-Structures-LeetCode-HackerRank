"""Given an integer array nums, return the length of the longest strictly increasing subsequence after removing at most one element."""

# dp[i][0] = LIS length ending at index i without removing anything.
# dp[i][1] = LIS length ending at index i after removing one element.

def longestIncreasingSubsequenceWithRemoval(nums):
    n = len(nums)
    if n <= 2:
        return n
    
    # 1. LIS ending from each position (left to right)
    left = [1] * n
    for i in range(1, n):
        if nums[i] > nums[i - 1]:
            left[i] = left[i - 1] + 1
        
    # 2. LIS ending at each position (right to left)
    right = [1] * n
    for i in range(n - 2, -1, -1):
        if nums[i] < nums[i + 1]:
            right[i] = right[i + 1] + 1
            
    # 3. Try removing one element
    ans = max(max(left), max(right)) # no removal
    for i in range(1, n - 1):
        if nums[i - 1] < nums[i + 1]:
            ans = max(ans, left[i - 1] + right[i + 1])
    
    return ans
    

nums = [10,9,2,5,3,7,101,18]
print(longestIncreasingSubsequenceWithRemoval(nums))