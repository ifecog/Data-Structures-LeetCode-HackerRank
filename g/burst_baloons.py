"""You are given n balloons, indexed from 0 to n - 1. Each balloon is painted with a number on it represented by an array nums. You are asked to burst all the balloons.

If you burst the ith balloon, you will get nums[i - 1] * nums[i] * nums[i + 1] coins. If i - 1 or i + 1 goes out of bounds of the array, then treat it as if there is a balloon with a 1 painted on it.

Return the maximum coins you can collect by bursting the balloons wisely.
"""

"""Instead of thinking about the baloon to burst first, let us think about the baloon to burst last. 

Consider a range [l, r], the max_coins collected here would be nums[l-1] * nums[i] * nums[r+1]

so, dp[l][r] is the max coins collected by bursting baloons in the range(l, r)

So, for every last baloon i in the range(l, r)
dp[l][r] = dp[l][i] + (nums[l] * nums[i] * nums[r]) + dp[i][r]

Base case: dp[l][l+1] = 0... no baloons to burst
"""

def maxCoins(nums: list[int]) -> int:
    nums = [1] + nums + [1]
    n = len(nums)
    
    dp = [[0] * n for _ in range(n)]
    
    # Length is the size of the interval [l. r]
    for length in range(2, n):
        for l in range(0, n - length):
            r = l + length
            
            for i in range(l+1, r):
                dp[l][r] = max(
                    dp[l][r],
                    dp[l][i] + (nums[l] * nums[i] * nums[r]) + dp[i][r]
                )

    return dp[0][n-1]



def maxCoinsMemo(nums):   
    nums = [1] + nums + [1]
    n = len(nums)
    memo = {}
    
    def dfs(l, r):
        if l + 1 == r:
            return 0
        if (l, r) in memo:
            return memo[(l, r)]
        
        ans = 0
        
        for i in range(l+1, r):
            coins = dfs(l, i) + (nums[l] * nums[i] * nums[r]) + dfs(i, r)
            ans = max(ans, coins)
        
        memo[(l, r)] = ans
        return ans
    
    return dfs(0, n-1)


nums = [3,1,5,8]
print(maxCoinsMemo(nums))

# What if the balloons have different point values when burst in different orders?