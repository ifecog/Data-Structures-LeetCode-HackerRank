"""You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money.

Return the fewest number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin."""

# dp[i] = minimum amount of coins needed to make the amount i
# Think About the Last Coin You Use
# To make amount i, consider using a coin of value coin.

# If you use this coin as the last coin:

# Before adding this coin, you had amount i - coin

# You needed dp[i - coin] coins to make i - coin

# Then you add 1 more coin → dp[i - coin] + 1

def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1


coins = [1, 2, 5]
amount = 11
print(coinChange(coins, amount)) 

# def longestCommonSubsequence(text1, text2):
#     m, n = len(text1), len(text2)
    
#     # Initialize a 2d table to store the length of common subsequence
#     dp = [[0] * (n + 1) for _ in range(m + 1)]
    
#     for i in range(1, m + 1):
#         for j in range(1, n + 1):
#             if text1[i - 1] == text2[j - 1]:
#                 dp[i][j] = dp[i - 1][j - 1] + 1
#             else:
#                 dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                               
#     return dp[m][n]

# # Example usage:
# text1 = "abcde"
# text2 = "ace"
# result = longestCommonSubsequence(text1, text2)
# print(result)