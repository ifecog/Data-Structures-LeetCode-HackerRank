"""You are given n balloons, indexed from 0 to n - 1. Each balloon is painted with a number on it represented by an array nums. You are asked to burst all the balloons.

If you burst the ith balloon, you will get nums[i - 1] * nums[i] * nums[i + 1] coins. If i - 1 or i + 1 goes out of bounds of the array, then treat it as if there is a balloon with a 1 painted on it.

Return the maximum coins you can collect by bursting the balloons wisely."""

# dp[i][j] is the max coins we can get from bursting all the baloons in the subarray nums[i:j]
# When we burst a baloon at index k, coins collected would be:
# nums[i - 1] * nums[k] * nums[j + 1]
# total coins = dp[i][k-1] + (nums[i - 1] * nums[k] * nums[j + 1]) + dp[k+1][j]

def maxCoins(nums):
    nums = [1] + nums + [1]
    n = len(nums)
    
    # Step 2: Create DP table
    dp = [[0] * n for _ in range(n)]
    
    # Iterate over sub array lengnths
    for length in range(1, n - 1):
        for i in range(1, n - length): # Start index
            j = i + length - 1 # End index
            
            # Start busting ballons in the range [i, j] last
            for k in range(i, j + 1):
                coins = dp[i][k - 1] + (nums[i - 1] * nums[k] * nums[j + 1]) + dp[k + 1][j]
                dp[i][j] = max(dp[i][j], coins)
                
    return dp[1][n - 2]

# Example usage
nums = [3,1,5,8]
print(maxCoins(nums))
            
            

                