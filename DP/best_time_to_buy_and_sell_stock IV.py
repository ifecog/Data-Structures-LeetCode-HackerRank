"""You are given an integer array prices where prices[i] is the price of a given stock on the ith day, and an integer k.

Find the maximum profit you can achieve. You may complete at most k transactions: i.e. you may buy at most k times and sell at most k times.

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
"""
from functools import cache


def maxProfit2(k, prices):
    # No prices or no transactions allowed
    if not prices or k == 0:
        return 0
    
    n = len(prices)
    if k >= n // 2:
        return sum(max(prices[i+1] - prices[i], 0) for i in range(n-1))
    
    # State machine approach. Each day, I'm either holding a stock or not  
    # dp(day, transaction, holding) is the state machine
    
    @cache
    def dp(i, transactions_left, holding):
        if i == n:
            return 0
        if transactions_left == 0:
            return 0 if not holding else float("-inf")
        
        if not holding: # Two choices: skip today, or buy today (pay the price, flip to holding).
            return max(
                dp(i+1, transactions_left, 0),
                -prices[i] + dp(i+1, transactions_left, 1)
            )        
        
        # Holding: skip today, or sell today (collect the price, close
        # the position, and spend one transaction).
        return max(
            dp(i+1, transactions_left, 1),
            prices[i] + dp(i+1, transactions_left-1, 0)
        )
    
    return dp(0, k, 0)


prices = [3, 2, 6, 5, 0, 3]
k = 2
print(maxProfit2(k, prices)) 


# def maxProfit(k, prices):
#     # Edge case: no prices or no transactions allowed
#     if not prices or k == 0:
#         return 0

#     n = len(prices)

#     # If k is large enough, we can make infinite transactions
#     if k >= n // 2:
#         return sum(max(prices[i] - prices[i-1], 0) for i in range(1, n))
    
#     buy = [float("-inf")] * (k + 1) # maximum profit after buying the jth stock
#     sell = [0] * (k + 1) # maximum profit after selling the jth stock 
    
#     for price in prices:
#         for t in range(1, k + 1):
#             buy[t] = max(buy[t], -price + sell[t - 1])
#             sell[t] = max(sell[t], price + buy[t])
    
#     return sell[k]

# # Example usage
# prices = [3, 2, 6, 5, 0, 3]
# k = 2
# print(maxProfit(k, prices))  # Output: 7