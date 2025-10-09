"""You are given an integer array prices where prices[i] is the price of a given stock on the ith day, and an integer k.

Find the maximum profit you can achieve. You may complete at most k transactions: i.e. you may buy at most k times and sell at most k times.

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
"""

def maxProfit(prices, k):
    # Edge case: no prices or no transactions allowed
    if not prices or k == 0:
        return 0

    n = len(prices)

    # If k is large enough, it's like infinite transactions
    # In that case, just buy low and sell high greedily
    if k >= n // 2:
        return sum(max(prices[i + 1] - prices[i], 0) for i in range(n - 1))

    # Initialize DP table
    # dp[i][j] = max profit at day j with at most i transactions
    dp = [[0] * n for _ in range(k + 1)]

    # Fill the DP table
    for i in range(1, k + 1):  # i = number of transactions used
        max_diff = -prices[0]  # max of (dp[i-1][t] - prices[t]) so far
        
        for j in range(1, n):  # j = current day
            # Two choices:
            # 1. Don't sell today → keep previous max: dp[i][j-1]
            # 2. Sell today → prices[j] + best balance so far (max_diff)
            dp[i][j] = max(dp[i][j - 1], prices[j] + max_diff)

            # Update max_diff for the next day
            # It's the max profit we could have had before today - today's price
            max_diff = max(max_diff, dp[i - 1][j] - prices[j])

    # Return the max profit after at most k transactions by last day
    return dp[k][n - 1]


# Example usage
prices = [3, 2, 6, 5, 0, 3]
k = 2
print(maxProfit(prices, k))  # Output: 7
