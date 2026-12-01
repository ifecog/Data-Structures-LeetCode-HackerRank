"""
An array is considered special if every pair of its adjacent elements contains two numbers with different parity.Computer Science

You are given an array of integer nums and a 2D integer matrix queries, where for queries[i] = [fromi, toi] your task is to check that subarray nums[fromi..toi] is special or not.

Return an array of booleans answer such that answer[i] is true if nums[fromi..toi] is special.
"""

def isArraySpecial(nums: list[int], queries: list[list[int]]) -> list[bool]:
    n = len(nums)
    
    # bad[i] is 1 if nums[i] and nums[i-1] have the same parity
    bad = [0] * n    
    for i in range(1, n):
        if nums[i] % 2 == nums[i - 1] % 2:
            bad[i] = 1
    
    # Prefix sum
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + bad[i]
        
    print(prefix)
    
    ans = []
    
    for l, r in queries:
        # Any bad edge inside range?
        bad_count = prefix[r + 1] - prefix[l+1]
        ans.append(bad_count == 0)
    
    return ans


nums = [4,3,1,6]
queries = [[0,2],[2,3]]
print(isArraySpecial(nums, queries))